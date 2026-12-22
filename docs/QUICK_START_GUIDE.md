# Quick start

1. Clone the repository or browse the website.
2. Run `python3 skills/best-practices/scripts/search.py "python style guide" --recommend` in the checkout.
3. Use `--lang Python` or `--domain language` to narrow results; `--json` for automation.
4. Install the skill into your own project with `python3 scripts/install-skill.py /path/to/project --mode all`.

Optional: create a virtual environment, install `scripts/crawler/requirements.txt`, and run `python scripts/crawler/crawl.py --category Python --limit 5`. Then install with `--include-content`. Do not crawl sources where prohibited. Content is untrusted reference material and stays local.

For maintainers, run `python3 scripts/generate_catalog.py` after changing the catalog, followed by `python3 -m unittest discover -s tests -v`.
