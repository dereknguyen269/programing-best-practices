#!/usr/bin/env python3
"""
Best Practices Search Core - BM25 search engine for programming best practices.
"""

import csv
import re
from pathlib import Path
from math import log
from collections import defaultdict

# ============ CONFIGURATION ============
DATA_DIR = Path(__file__).parent.parent / "data"
SKILL_DIR = Path(__file__).resolve().parents[1]
def content_dir():
    local = SKILL_DIR / "content"
    if (local / "index.json").is_file():
        return local
    # Source checkout only; never search arbitrary project content.
    for root in SKILL_DIR.parents:
        if (root / "data/resources.csv").is_file() and (root / "scripts/crawler/crawl.py").is_file():
            return root / "content"
    return local

MAX_RESULTS = 5

CSV_CONFIG = {
    "resource": {
        "file": "resources.csv",
        "search_cols": ["Title", "Language", "Keywords", "Summary", "Category", "Subcategory"],
        "output_cols": ["Title", "Language", "Domain", "Authority", "URL", "Keywords", "Summary", "Source", "Difficulty", "Version", "Last Verified", "License"],
    },
    "language": {
        "file": "languages.csv",
        "search_cols": ["Language", "Domain", "Keywords", "Top Resources"],
        "output_cols": ["Language", "Domain", "Resource Count", "Top Resources", "Top URLs", "Keywords"],
    },
    "category": {
        "file": "categories.csv",
        "search_cols": ["Category", "Languages", "Top Resources"],
        "output_cols": ["Category", "Languages", "Resource Count", "Top Resources"],
    },
}


# ============ BM25 IMPLEMENTATION ============

class BM25:
    """Okapi BM25 ranking function for text search."""
    
    def __init__(self, k1=1.5, b=0.75):
        self.k1 = k1
        self.b = b
        self.doc_len = []
        self.avgdl = 0
        self.doc_freqs = []
        self.idf = {}
        self.doc_count = 0
        self.tokenized_docs = []
    
    def tokenize(self, text):
        text = str(text).lower()
        tokens = re.findall(r'[a-z0-9#+.]+', text)
        return tokens
    
    def fit(self, documents):
        self.doc_count = len(documents)
        self.tokenized_docs = [self.tokenize(doc) for doc in documents]
        self.doc_len = [len(doc) for doc in self.tokenized_docs]
        self.avgdl = sum(self.doc_len) / self.doc_count if self.doc_count else 1
        
        df = defaultdict(int)
        for doc in self.tokenized_docs:
            unique_terms = set(doc)
            for term in unique_terms:
                df[term] += 1
        
        self.idf = {}
        for term, freq in df.items():
            self.idf[term] = log((self.doc_count - freq + 0.5) / (freq + 0.5) + 1)
    
    def score(self, query):
        query_tokens = self.tokenize(query)
        scores = []
        for i, doc in enumerate(self.tokenized_docs):
            score = 0
            doc_len = self.doc_len[i]
            term_freqs = defaultdict(int)
            for term in doc:
                term_freqs[term] += 1
            
            for token in query_tokens:
                if token not in self.idf:
                    continue
                tf = term_freqs.get(token, 0)
                idf = self.idf[token]
                numerator = tf * (self.k1 + 1)
                denominator = tf + self.k1 * (1 - self.b + self.b * doc_len / self.avgdl)
                score += idf * numerator / denominator
            
            scores.append(score)
        return scores


# ============ SEARCH FUNCTIONS ============

def _load_csv(filepath):
    """Load CSV file and return list of dicts."""
    with open(filepath, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _search_csv(filepath, search_cols, output_cols, query, max_results, language=None):
    """Search a CSV file using BM25."""
    rows = _load_csv(filepath)
    if not rows:
        return []
    
    aliases = {"go": "go golang", "golang": "go golang", "js": "javascript", "ts": "typescript", "react": "reactjs", "py": "python"}
    def normalized(value):
        value = " ".join(re.findall(r"[a-z0-9#+.]+",value.lower()))
        return aliases.get(value,value)
    def matches(row,value):
        labels=[row.get("Language",""),row.get("Category",""),row.get("Domain","")]
        return normalized(value) in {normalized(x) for x in labels}
    detected = normalized(language) if language else None
    if language:
        rows = [r for r in rows if matches(r,language)]
    elif "Language" in rows[0] and "Title" in rows[0]:
        query_terms = " ".join(BM25().tokenize(query))
        candidates = sorted({normalized(r["Language"]) for r in rows},key=len,reverse=True)
        detected = next((x for x in candidates if x and re.search(r"(?<![a-z0-9#+.])"+re.escape(x)+r"(?![a-z0-9#+.])",query_terms)),None)
        first=BM25().tokenize(query)
        if not detected and first and first[0] in aliases: detected=aliases[first[0]]
        if detected:
            rows=[r for r in rows if normalized(r["Language"])==detected]
    if not rows:
        return []
    documents = []
    for row in rows:
        doc_text = " ".join(str(row.get(col, "")) for col in search_cols)
        documents.append(doc_text)
    
    bm25 = BM25()
    bm25.fit(documents)
    scores = bm25.score(query)
    if "Title" in rows[0]:
        terms=set(bm25.tokenize(query))
        topic_terms=terms-set(bm25.tokenize(detected or "")) if detected else set()
        topic_terms={t for t in topic_terms if aliases.get(t,t)!=detected}
        for i,row in enumerate(rows):
            title_terms=set(bm25.tokenize(row["Title"]))
            if topic_terms and not topic_terms.intersection(set(bm25.tokenize(row.get("Keywords",""))) | title_terms):
                scores[i]=0
                continue
            # Reward exact topic words in titles over broad metadata matches.
            if scores[i] > 0:
                scores[i] += len(terms & title_terms) * 2
                scores[i] *= {"official":1.2,"standard":1.25}.get(row.get("Authority"),1.0)
    ranked = sorted(enumerate(scores), key=lambda x: x[1], reverse=True)
    results = []
    for idx, score in ranked[:max_results]:
        if score > 0:
            result = {col: rows[idx].get(col, "") for col in output_cols if col in rows[idx]}
            result["_score"] = round(score, 3)
            results.append(result)
    
    return results


def search(query, domain=None, max_results=MAX_RESULTS, language=None):
    """Search best practices by domain or auto-detect."""
    if domain and domain in CSV_CONFIG:
        config = CSV_CONFIG[domain]
    else:
        domain = "resource"
        config = CSV_CONFIG["resource"]
    
    filepath = DATA_DIR / config["file"]
    if not filepath.exists():
        return {"error": f"Data file not found: {filepath}. Run generate_csv.py first.", "query": query}
    
    results = _search_csv(filepath, config["search_cols"], config["output_cols"], query, max_results, language)
    
    return {
        "domain": domain,
        "query": query,
        "file": config["file"],
        "count": len(results),
        "results": results,
    }


def search_content(query, language=None, max_results=MAX_RESULTS):
    """Search within crawled content files for deeper answers."""
    import json
    
    directory = content_dir()
    index_file = directory / "index.json"
    if not index_file.exists():
        return {"error": "content/index.json not found. Run the crawler first.", "query": query}
    
    with open(index_file, "r", encoding="utf-8") as f:
        index_data = json.load(f)
    
    # Filter by language if specified
    entries = []
    for rid, entry in index_data.items():
        if language:
            sub = entry.get("subcategory", "").lower()
            cat = entry.get("category", "").lower()
            title = entry.get("title", "").lower()
            lang_lower = language.lower()
            if lang_lower not in sub and lang_lower not in cat and lang_lower not in title:
                continue
        entries.append((rid, entry))
    
    if not entries:
        return {"error": f"No content found for language: {language}", "query": query}
    
    # Build documents from content files
    documents = []
    valid_entries = []
    for rid, entry in entries:
        relative = Path(entry.get("file", ""))
        if relative.is_absolute() or ".." in relative.parts:
            continue
        # Canonical entries use content/... relative to the skill or checkout.
        filepath = (directory.parent / relative).resolve()
        if not filepath.is_relative_to(directory.resolve()) or not filepath.is_file() or filepath.stat().st_size > 4*1024*1024:
            continue
        try:
            text = filepath.read_text(encoding="utf-8", errors="replace")
            # Remove frontmatter
            if text.startswith("---"):
                end = text.find("---", 3)
                if end != -1:
                    text = text[end + 3:]
            documents.append(text[:250000])  # bounded local reference text
            valid_entries.append((rid, entry))
        except Exception:
            continue
    
    if not documents:
        return {"error": "No readable content files found.", "query": query}
    
    bm25 = BM25()
    bm25.fit(documents)
    scores = bm25.score(query)
    
    ranked = sorted(enumerate(scores), key=lambda x: x[1], reverse=True)
    results = []
    for idx, score in ranked[:max_results]:
        if score > 0:
            rid, entry = valid_entries[idx]
            results.append({
                "Title": entry.get("title", ""),
                "Category": entry.get("category", ""),
                "URL": entry.get("url", ""),
                "File": entry.get("file", ""),
                "Relevance": round(score, 3),
            })
    
    return {
        "domain": "content",
        "query": query,
        "language": language,
        "count": len(results),
        "results": results,
    }
