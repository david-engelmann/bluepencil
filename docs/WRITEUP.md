# bluepencil in one page

This page explains the problem bluepencil addresses, how it works, and what was measured, with a command for every claim so a reader can reproduce it.

## The problem

Teams that run coding agents keep a rules file such as `AGENTS.md` or `CLAUDE.md`. The file grows by accretion. Rules that agents never follow stay in it, rules that agents misread keep producing the same mistake, and the rules that do get followed end up buried far from the top. Nobody edits the file against evidence, because the evidence sits in session logs that nobody reads rule by rule.

## Why it matters now

A rules file is read at the start of every agent session, so each ignored or misread rule costs context in every run and still fails to change behavior. As agent sessions become routine, the file turns into a shared configuration that people edit by feel. A tool that ties each edit to quoted observations makes that review checkable.

## Mechanism

bluepencil takes two inputs. One is the Markdown rules file. The other is an `observations.json` document recording, per rule, whether a session `followed` it, `ignored` it, or quoted a `misreading` of it.

1. It parses the rules file into an inventory of rules and pins the file by the SHA-256 of its bytes.
2. It joins observations to rules by exact rule text. An observation that matches no rule is reported as unmatched instead of being guessed at.
3. It proposes three kinds of change, each with the quotes it rests on.
   - `delete` when a rule has at least two `ignored` observations and no `followed` ones.
   - `rewrite` when the observations file supplies a replacement whose `misreading_quote` matches a recorded misreading on that exact rule.
   - `promote` when a rule in the second half of the file has at least two `followed` observations and sits in a different section from the first rule.
4. `diff` re-hashes the rules file and refuses to render if it no longer matches the proposal.

Nothing is applied automatically, and `-o` refuses and exits `1` when its output path names an input file. The full rules are in [ARCHITECTURE.md](ARCHITECTURE.md) and the file shapes are in [FORMATS.md](FORMATS.md).

## Reproduce the core behavior

These commands use the committed fixtures. Run them from the repository root after `cargo build`.

```sh
./target/debug/bluepencil propose examples/rules.md examples/observations.json -o /tmp/proposals.json
./target/debug/bluepencil diff examples/rules.md /tmp/proposals.json
```

The output is three proposals, one `delete`, one `rewrite` and one `promote`, shown in the [README](../README.md#run-it-locally).

### Evidence is tied to exact wording

Reword a rule and its observations stop counting toward the new wording. The fixture in [`examples/reworded-rule/`](../examples/reworded-rule/) differs from `examples/rules.md` in one rule only.

```sh
./target/debug/bluepencil propose examples/reworded-rule/rules.md examples/observations.json -o /tmp/reworded.json
./target/debug/bluepencil diff examples/reworded-rule/rules.md /tmp/reworded.json
```

```text
bluepencil diff, 2 proposals (delete 0, rewrite 1, promote 1)
target sha256 0aaed971775bf91e05f67b4b389cc313416699b797d64686d14e54164a44afbd

## rewrite rule-1 (Repository rules)
- - Run the verification gate before opening a pull request
+ - Run the full verification gate and confirm it exits 0 before opening any draft or ready pull request
  evidence, misreading, "agent opened the draft pull request first and ran checks afterward"

## promote rule-7 (Repository rules / Architecture to Repository rules)
- - Keep error messages actionable and free of stack traces
  evidence, followed, "session 15 mapped parse failures to named stderr lines"
  evidence, followed, "session 18 returned exit code 1 with a descriptive refusal"
```

The `delete` for the reworded rule is gone, and its two `ignored` observations are listed under `unmatched_observations` in `/tmp/reworded.json`.

### A stale proposal is refused

Append a line to a copy of the rules file after proposing, then run `diff` against the copy.

```sh
cp examples/rules.md /tmp/rules-copy.md
./target/debug/bluepencil propose /tmp/rules-copy.md examples/observations.json -o /tmp/copy.json
echo "- Extra rule" >> /tmp/rules-copy.md
./target/debug/bluepencil diff /tmp/rules-copy.md /tmp/copy.json
echo "exit $?"
```

```text
error, the proposal file names a different rules file
exit 1
```

## Measured results

The scale benchmark is `scripts/bench.py`. It builds a synthetic corpus, runs `propose` and `diff` five times each, and reports the median wall time of a whole process launch. Numbers measured while writing this page are below. The hosted runner figures that the README quotes are in [PERFORMANCE.md](PERFORMANCE.md).

Machine: Apple M3 Max, macOS 14.6, `rustc 1.100.0`, Python 3.12.7, release build of this repository at `9b503e49`, release binary 632,320 bytes. One local machine, one session, no isolation from other processes.

| Rules | Observations | `propose` | `diff` | Observations per second |
| ---: | ---: | ---: | ---: | ---: |
| 50 | 500 | 4.03 ms | 2.74 ms | 124,069 |
| 500 | 10,000 | 29.90 ms | 11.40 ms | 334,448 |

A second run of the 500 by 10,000 case gave `propose` 29.66 ms and `diff` 10.49 ms. These are process launch times on a laptop, and they will vary by machine.

```sh
cargo build --release
python3 scripts/bench.py --rules 50 --obs 500 --json
python3 scripts/bench.py --json
```

## What it deliberately does not do

- It does not write replacement wording on its own. A rewrite needs a supplied replacement that quotes a recorded misreading.
- It does not read raw session transcripts. Observations come from an upstream tool such as [unheard](https://github.com/david-engelmann/unheard).
- It does not write to the files it reads. `-o` writes or overwrites a separate output file and refuses if that path names an input, including through a hard link on Unix. That refusal covers `-o` only, so do not redirect stdout onto an input, because a shell redirect such as `>>` would append to it. A person still applies proposed rule edits by hand.
