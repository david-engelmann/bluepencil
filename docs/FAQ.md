# Bluepencil Frequently Asked Questions

### Why shouldn't I run `cargo install bluepencil` or `pip install bluepencil` from public registries?
Both `crates.io/crates/bluepencil` (`0.2.0`, an unrelated prose linter) and `pypi.org/project/bluepencil` (`0.1.0`, an unrelated prose gate) are third-party packages unrelated to this repository. This crate's package name is `bluemark` under `BP-48`, preserving the `bluepencil` binary and library target names. Until its first crates.io release, install prebuilt binaries via `install.sh` / GitHub Releases or build from source with `cargo install --git https://github.com/david-engelmann/bluepencil --locked`.

### Why did an observation land in `unmatched_observations`?
`bluepencil` matches observations to rules by **exact rule text**. Once a rule in `AGENTS.md` is edited, observations gathered against the old wording intentionally stop matching so stale failure counts from before the edit never penalize the new wording.

### Why wasn't a rule with one `ignored` observation proposed for deletion?
A single missed instruction in one session is noise. `bluepencil` requires at least **two** `ignored` observations and **zero** `followed` observations before proposing `delete`.

### What happens if `rules.md` is edited between `bluepencil propose` and `bluepencil diff`?
`proposal.json` pins `target.sha256`. `bluepencil diff` hashes `rules.md` first and exits `1` if the file changed, preventing out-of-date line numbers or hunks from being misread.
