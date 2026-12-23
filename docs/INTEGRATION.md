# Integrate into a project

Clone the source repository and run `python3 scripts/install-skill.py /path/to/project --mode all`. Python 3.10+ is required. No third-party Python dependencies, network calls or repository submodules are needed for the bundled catalog.

Use `--mode claude`, `codex`, `cursor`, `kiro` or `both` (Claude + Kiro). The installer writes only the selected skill directories, refuses symlinks, and refuses existing destinations unless `--force` is supplied. Review any local customizations first. The installed script finds its index relative to its own directory, so it can be run from any working directory.

To include a locally crawled cache, first install crawler dependencies in a virtual environment and run the crawler from the checkout, then install with `--include-content`. It copies only indexed files under the source cache and rewrites paths relative to the installed skill.

Claude plugin users can add the marketplace and install `best-practices-kb@programming-best-practices`. Use the plugin skill or search script; no separate slash commands are advertised. The installer and plugin are alternatives. See the [README](../README.md).
