# Bluepencil Documentation

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="media/lockup-dark.svg">
    <img src="media/lockup-light.svg" alt="bluepencil" width="760">
  </picture>
</p>

Welcome to the documentation suite for `bluepencil`, the evidence-backed rules file editor (`AGENTS.md`, `CLAUDE.md`, `.cursorrules`) in the Retrospective Line.

## Documentation Index

| Document | Audience | Contents |
| :--- | :--- | :--- |
| [Operator & Integrator Guide](GUIDE.md) | Prompt & platform engineers | Installation, `propose` and `diff` workflows, threshold rules, input write-guard semantics |
| [Technical Architecture](ARCHITECTURE.md) | Systems engineers & contributors | Markdown rule extraction, midpoint promotion math, duplicate handling, OS CSPRNG atomic writes |
| [Wire Formats & Schemas](FORMATS.md) | Upstream/downstream integrators | `observations.json` (`unheard` output), `proposal.json` (`1.0`), `diff` rendering grammar, exit codes |
| [Ecosystem Comparison](COMPARISON.md) | Evaluators & leads | How `bluepencil` differs from LLM prompt optimizers (DSPy/TextGrad), static linters, and `retroforge` |
| [Performance & Scale](PERFORMANCE.md) | Infrastructure teams | Measured benchmarks up to `500` rules x `10,000` observations (`235,239` obs/sec on a GitHub-hosted ubuntu-latest runner) |
| [Frequently Asked Questions](FAQ.md) | All users | Crates.io naming note (package name settled as `bluemark`), why edits are never auto-applied, threshold rationale |
| [Storefront README Draft](STOREFRONT_README_DRAFT.md) | Maintainers & Muse seat | Drop-in visual storefront upgrade preserving all contracted `README.md` pins and `52 of 100` rounds line |

## Machine-Readable Contracts

- Observations Schema: [`../schema/observations.schema.json`](../schema/observations.schema.json)
- Proposal Schema: [`../schema/proposal.schema.json`](../schema/proposal.schema.json)
- Runnable Examples: [`../examples/rules.md`](../examples/rules.md) & [`../examples/observations.json`](../examples/observations.json)

## Distribution, Containers, Manual Page, and Reproducible Benchmarks

- **Unix Installer**: [`../install.sh`](../install.sh) (`curl -fsSL https://raw.githubusercontent.com/david-engelmann/bluepencil/main/install.sh | sh`)
- **Windows PowerShell Installer**: [`../install.ps1`](../install.ps1) (`irm https://raw.githubusercontent.com/david-engelmann/bluepencil/main/install.ps1 | iex`)
- **Manual Page**: [`../man/bluepencil.1`](../man/bluepencil.1) (`man ./man/bluepencil.1`)
- **Container Image**: [`../Dockerfile`](../Dockerfile) (`docker build -t bluepencil:local .`)
- **Reproducible Scale Benchmark**: [`../scripts/bench.py`](../scripts/bench.py) (`python3 scripts/bench.py`)
