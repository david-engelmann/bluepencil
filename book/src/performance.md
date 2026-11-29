# Bluepencil Performance & Scale Benchmarks

<p align="center">
  <img src="media/benchmark-chart.svg" alt="bluepencil benchmark profile" width="920">
</p>

Measured from a symbol-stripped `--release` build (`631.9 KiB` binary, exact-text rule join) on a GitHub-hosted **ubuntu-latest** runner (Linux `7.0.0-1020-azure`, **Intel Xeon Platinum 8573C**, 4 CPUs, `rustc 1.100.1 (20ddd0171 2026-11-25)`), median of 5 runs, at head `d43edabeaead370730796f97473edea473dd3e32` (bench run `46183689151`).

## Synthetic Scale Corpus Results

| Rules in `rules.md` | Session Observations | `propose` Latency (`-o`) | `diff` Latency | Observation Throughput (`propose`) |
| ---: | ---: | ---: | ---: | ---: |
| `50` | `500` | `3.34 ms` | `1.67 ms` | `149,701 obs/s` |
| `100` | `1,500` | `8.08 ms` | `2.91 ms` | `185,644 obs/s` |
| `500` | `10,000` | `42.51 ms` | `15.29 ms` | `235,239 obs/s` |
