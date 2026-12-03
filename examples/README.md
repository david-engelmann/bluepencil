# Examples

Two standalone fixtures are committed here for local evaluation and CI smoke tests:

- [`rules.md`](rules.md): Sample `AGENTS.md`-style Markdown rules file with 7 rules across nested sections (`SHA-256`: `c6e6571273e93b6a525da154beb77f16bc709b4f08fd0b091593371374565938`).
- [`observations.json`](observations.json): `observations_version` `"1.0"` input recording `misreading`, `ignored`, and `followed` session quotes plus one verified `rewrites` entry.

## Run Both Commands

From the repository root after `cargo build`:

```sh
./target/debug/bluepencil propose examples/rules.md examples/observations.json -o /tmp/proposals.json
./target/debug/bluepencil diff examples/rules.md /tmp/proposals.json
```

`propose` writes 3 evidence-backed proposals (`rewrite` on `rule-1`, `delete` on `rule-2`, and `promote` on `rule-7`), and `diff` verifies `target.sha256` against `examples/rules.md` before printing the human-readable diff.
