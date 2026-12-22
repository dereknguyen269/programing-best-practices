# Contributing

1. Fork and edit `data/resources.csv`, the canonical catalog. Prefer first-party documentation, stable links and actionable guidance.
2. Add a concise title, topic, category, URL, source and authority. Record difficulty, applicable version, verification date, and license when known; otherwise leave unknown values honest. Avoid duplicate URLs (use related topics).
3. Run `python3 scripts/generate_catalog.py` and `python3 -m unittest discover -s tests -v`.
4. Check the original URL and submit your PR. Do not commit crawled article bodies or unlicensed third-party content.
5. Report broken links, stale advice and search-quality problems in [issues](https://github.com/dereknguyen269/programing-best-practices/issues).

Edit the canonical skill under `skills/best-practices/`; generated Kiro compatibility files should not be edited by hand.
