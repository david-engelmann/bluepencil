# Bluepencil Performance & Scale Benchmarks

<p align="center">
  <img src="media/benchmark-chart.svg" alt="bluepencil benchmark profile" width="920">
</p>

Measured by `.github/workflows/bench.yml` from a symbol-stripped `--release` build (`653.7 KiB`, `669,392` bytes, `O(R + O)` `HashMap` rule join) on a GitHub-hosted `ubuntu-latest` runner (`AMD EPYC 7763 64-Core Processor`, 4 CPUs, `rustc 1.100.1`), median of 5 runs at `main` (`13adc4bb`):

## Synthetic Scale Corpus Results

| Rules in `rules.md` | Session Observations | `propose` Latency (`-o`) | `diff` Latency | Observation Throughput (`propose`) |
| ---: | ---: | ---: | ---: | ---: |
| `50` | `500` | `3.53 ms` | `2.06 ms` | `141,643 obs/s` |
| `100` | `1,500` | `8.40 ms` | `3.31 ms` | `178,571 obs/s` |
| `500` | `10,000` | `43.49 ms` | `13.92 ms` | `229,938 obs/s` |

## Scaling Characteristics

- **Linear `O(R + O)` Rule Join**: `src/proposals.rs` indexes rule texts once into `HashMap<&[u16], usize>` and streams observations in a single pass, keeping 500-rule x 10,000-observation corpora well under `50 ms` on shared CI runners.
- **`O(B + R + P)` Diff Verification**: `src/diff.rs` hashes the `B` raw `rules.md` bytes to verify `target.sha256` and indexes `R` inventory/rule IDs by `HashMap<&[u16], _>` before rendering `P` proposal hunks.
