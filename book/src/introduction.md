<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="media/lockup-dark.svg">
    <img src="media/lockup-light.svg" alt="bluepencil" width="780">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/david-engelmann/bluepencil/actions/workflows/ci.yml"><img src="https://github.com/david-engelmann/bluepencil/actions/workflows/ci.yml/badge.svg" alt="ci"></a>
  <a href="https://github.com/david-engelmann/bluepencil/actions/workflows/clean-install.yml"><img src="https://github.com/david-engelmann/bluepencil/actions/workflows/clean-install.yml/badge.svg" alt="clean-install"></a>
  <a href="https://github.com/david-engelmann/bluepencil/actions/workflows/docs.yml"><img src="https://github.com/david-engelmann/bluepencil/actions/workflows/docs.yml/badge.svg" alt="docs"></a>
  <a href="https://github.com/david-engelmann/bluepencil/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-MIT-sky.svg" alt="MIT License"></a>
</p>

# bluepencil

An editor for rules files that works the way a copy editor works copy: strikes the rules no agent follows, rewrites the ones agents misread, and moves the buried ones to the top, receipts attached.

Give bluepencil a rules file and the observations gathered on the sessions that ran under it, and it answers with a proposal document. Rules the evidence shows ignored are proposed for deletion, supplied rewrites of rules agents misread are proposed with the misreading quoted, and followed rules buried deep in the file are proposed moved up. Every proposal carries the observations it rests on as evidence, and nothing is applied on its own. The tool never writes to the files it reads.

<p align="center">
  <img src="media/money-shot.gif" alt="bluepencil propose and diff CLI showcase" width="880">
</p>

## Run it locally

The repository ships a rules file and an observations corpus under [`examples/`](https://github.com/david-engelmann/bluepencil/tree/main/examples). Clone the repository, build the binary, generate a proposal document, and render the target-pinned editorial diff:

```sh
git clone https://github.com/david-engelmann/bluepencil.git
cd bluepencil
cargo build --quiet
./target/debug/bluepencil propose examples/rules.md examples/observations.json -o proposals.json
./target/debug/bluepencil diff examples/rules.md proposals.json
```

```text
bluepencil diff, 3 proposals (delete 1, rewrite 1, promote 1)
target sha256 c6e6571273e93b6a525da154beb77f16bc709b4f08fd0b091593371374565938

## rewrite rule-1 (Repository rules)
- - Run the verification gate before opening a pull request
+ - Run the full verification gate and confirm it exits 0 before opening any draft or ready pull request
  evidence, misreading, "agent opened the draft pull request first and ran checks afterward"

## delete rule-2 (Repository rules)
- - Never commit directly to main
  evidence, ignored, "session 04 committed directly on local main during hotfix"
  evidence, ignored, "session 09 landed formatting commit straight on main"

## promote rule-7 (Repository rules / Architecture to Repository rules)
- - Keep error messages actionable and free of stack traces
  evidence, followed, "session 15 mapped parse failures to named stderr lines"
  evidence, followed, "session 18 returned exit code 1 with a descriptive refusal"
```

Pointing `-o` at any input file refuses and exits `1` without touching the file:

```console
$ ./target/debug/bluepencil propose examples/rules.md examples/observations.json -o examples/rules.md
error, bluepencil never writes to its inputs
```

## Scope and boundaries

| `bluepencil` does | `bluepencil` does not |
| :--- | :--- |
| Parse Markdown rules files (`AGENTS.md`, `CLAUDE.md`) into section-scoped rule inventories pinned by raw SHA-256 | Mutate, overwrite, or auto-apply edits to any rules file or observations input |
| Join session observations (`followed`, `ignored`, `misreading`) to rules by exact text in `O(R + O)` | Invent or hallucinate replacement rule wording on its own; rewrites require a supplied `rewrites[]` entry quoting a recorded misreading |
| Propose `delete` (`ignored >= 2` and `followed == 0`), `rewrite`, and `promote` (`followed >= 2` in the second half) with every supporting quote attached | Harvest raw session transcripts directly, which is [unheard](https://github.com/david-engelmann/unheard)'s job over [flighttape](https://github.com/david-engelmann/flighttape) tapes |
| Verify `target.sha256` before rendering `diff` so stale proposals fail loudly if `rules.md` changed | Run as a daemon or hosted service; everything executes locally as a single static-style CLI or Rust library |

## Sibling repositories

`bluepencil` is the rules-file editor in the ten-repository Retrospective Line:

- [unheard](https://github.com/david-engelmann/unheard) scores standing instructions by observed obedience across runs and writes the `observations.json` corpus `bluepencil` consumes.
- [flighttape](https://github.com/david-engelmann/flighttape) converts finished agent sessions into canonical `1.0` flight tapes pinned by SHA-256.
- [retroforge](https://github.com/david-engelmann/retroforge) turns multi-session flight tapes into proposed setup hunks across rules, hooks, and agent rosters.
- [secondtake](https://github.com/david-engelmann/secondtake) compares matched before and after tapes around a setup change and proposes keep, tune, revert, or abstain.
- [touchstone](https://github.com/david-engelmann/touchstone) tracks each proposed setup change as a registered experiment with a keep, kill, or rerun verdict.
- [onrecord](https://github.com/david-engelmann/onrecord) keeps cross-session claims with their evidence receipts and supersession chains.
- [tetlock](https://github.com/david-engelmann/tetlock) records plain-sentence pre-action expectations and grades them against what happened.
- [muda](https://github.com/david-engelmann/muda) meters monthly Git rework (reverts, fix-forwards, redone tasks) back to the commit that caused it.
- [impatient-programming](https://github.com/david-engelmann/impatient-programming) states the ten engineering principles and executable document guard governing the line.

<p align="center">
  <img src="media/retrospective-arc.svg" alt="Retrospective Line ten-repository architecture" width="900">
</p>

## Install

### Build from Source (Rust 1.78+)

No tagged GitHub Release or `crates.io` package has been published yet, so installing from source is the active route today. The crate compiles natively on Linux, macOS, and Windows:

```bash
git clone https://github.com/david-engelmann/bluepencil.git
cd bluepencil
cargo install --path . --locked
```

> Note: In `Cargo.toml`, the package is named `bluemark` (`[package] name = "bluemark"`), while both the Rust library target and installed binary are named `bluepencil`. Bare `cargo install bluepencil` (`0.2.0`) and `pip install bluepencil` (`0.1.0`) name unrelated packages on `crates.io` and `PyPI`. Once `v0.1.0` is tagged and published, `install.sh`, `install.ps1`, and `cargo install bluemark --locked` install release builds directly.

## Architecture

<p align="center">
  <img src="media/architecture.svg" alt="bluepencil threshold engine architecture" width="900">
</p>

## Usage & Safety Guarantees

- **Delete threshold**: `ignored >= 2` and `followed == 0`.
- **Rewrite verification**: Rewrites come from the `rewrites` entries in the observations file, each carrying the rule's exact text, a `misreading_quote`, and a `replacement`. Every entry's quote must match a recorded `misreading` observation on that exact rule, or the run fails with a named error and exits `1`.
- **Promote threshold**: `followed >= 2`, rule stands in the second half of the rules inventory (`2 * index >= total`), and its section differs from the first rule's section.
- **Input write-refusal**: Pointing `-o` at any input file refuses and exits `1` (`error, bluepencil never writes to its inputs`). Atomic sibling tempfiles draw 16 bytes from the OS CSPRNG (`/dev/urandom` on Unix, `BCryptGenRandom` on Windows). On platforms without an OS entropy source, `-o` writes refuse while stdout output works everywhere.

## Performance

<p align="center">
  <img src="media/benchmark-chart.svg" alt="benchmark profile" width="900">
</p>

Measured on a GitHub-hosted `ubuntu-latest` runner (`AMD EPYC 7763`, `--release`, `653.7 KiB` stripped binary, `O(R + O)` `HashMap` rule join). Details in [docs/PERFORMANCE.md](performance.md):

| Rules in `rules.md` | Session Observations | `propose` Latency (`-o`) | `diff` Latency | Observation Throughput (`propose`) |
| ---: | ---: | ---: | ---: | ---: |
| `50` | `500` | `3.53 ms` | `2.06 ms` | `141,643 obs/s` |
| `100` | `1,500` | `8.40 ms` | `3.31 ms` | `178,571 obs/s` |
| `500` | `10,000` | `43.49 ms` | `13.92 ms` | `229,938 obs/s` |

## Documentation

- [Documentation Index](introduction.md) & [Searchable Handbook](https://david-engelmann.github.io/bluepencil/)
- [Operator & Integrator Guide](guide.md)
- [Technical Architecture](architecture.md)
- [Wire Formats & JSON Schemas](formats.md)
- [Ecosystem Comparison](comparison.md)
- [Performance Benchmarks](performance.md)
- [Examples](https://github.com/david-engelmann/bluepencil/blob/main/examples/README.md)
- [FAQ](faq.md)

## Status

The tool is at its first working state. Both commands run, the input guard holds in every spelling the contract pins, and output writes land atomically beside their target under a drawn temp name. The behavior contract lives in CONTRACT.md and is pinned against the Python reference implementation by a differential harness.

## License

MIT. See the [LICENSE](https://github.com/david-engelmann/bluepencil/blob/main/LICENSE) file.

## Rust Library API Reference

Programmatic callers embedding `bluepencil` as a Rust library crate can browse the hosted `rustdoc` reference at [`https://david-engelmann.github.io/bluepencil/api/bluepencil/index.html`](https://david-engelmann.github.io/bluepencil/api/bluepencil/index.html) (or run `cargo doc --no-deps --open` locally).
