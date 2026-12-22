"use strict";
const $ = id => document.getElementById(id);
let resources = [], limit = 40;
const filters = $("filters");
const addOptions = (element, values) => {
  for (const v of [...new Set(values)].sort()) element.add(new Option(v, v));
};
function render() {
  const terms = $("query").value.toLowerCase().trim().split(/\s+/).filter(Boolean);
  const matches = resources.filter(r => {
    if ($("category").value && r.category !== $("category").value) return false;
    if ($("topic").value && r.language_or_topic !== $("topic").value) return false;
    if ($("authority").value && r.authority !== $("authority").value) return false;
    const hay = [r.title,r.language_or_topic,r.related_topics,r.category,r.org].join(" ").toLowerCase();
    return terms.every(t => hay.includes(t));
  });
  $("results").replaceChildren();
  for (const r of matches.slice(0,limit)) {
    const li = document.createElement("li"), a = document.createElement("a"), meta = document.createElement("p");
    // The catalog is data, not HTML. Only navigate to public HTTP(S) sources.
    let url;
    try { url = new URL(r.url); } catch { continue; }
    if (!["http:","https:"].includes(url.protocol) || url.username || url.password) continue;
    a.href = url.href; a.textContent = r.title; a.target = "_blank"; a.rel = "noopener noreferrer";
    meta.className = "meta";
    meta.textContent = [r.category,r.language_or_topic,r.authority,r.org || url.hostname,
      r.difficulty !== "unspecified" ? r.difficulty : "",r.version ? "Version "+r.version : "",
      r.last_verified ? "Verified "+r.last_verified : "Verification date unavailable"].filter(Boolean).join(" · ");
    li.append(a,meta); $("results").append(li);
  }
  $("status").textContent = matches.length ? `Showing ${Math.min(limit,matches.length)} of ${matches.length} resources` : "No matching resources. Try another query or reset the filters.";
  $("more").hidden = limit >= matches.length;
}
filters.addEventListener("submit", e => e.preventDefault());
filters.addEventListener("input", () => { limit=40; render(); });
filters.addEventListener("reset", () => { setTimeout(() => {limit=40;render();}); });
$("more").addEventListener("click", () => {limit += 40;render();});
fetch("data/catalog.json").then(r => {if(!r.ok) throw Error("Catalog unavailable"); return r.json();}).then(data => {
  resources = data.resources; $("version").textContent = "Index v"+data.manifest.version;
  addOptions($("category"),resources.map(r=>r.category));
  addOptions($("topic"),resources.map(r=>r.language_or_topic));
  render();
}).catch(() => {
  $("status").textContent = "Couldn't load the catalog. Browse the GitHub README instead.";
});
