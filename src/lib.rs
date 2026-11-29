//! `bluepencil` is an evidence-driven copy editor for agent instruction files (`CLAUDE.md`,
//! `AGENTS.md`, team Markdown rulebooks).
//!
//! Given a Markdown rules file and an `observations_version` `"1.0"` evidence document recording
//! what agents actually `followed`, `ignored`, or `misreading`-quoted across sessions,
//! `bluepencil` inventories every rule (`[`parse_rules`]`), joins observations in linear time
//! (`[`join`]`), generates SHA-256 target-pinned `delete`, `rewrite`, and `promote` proposals
//! (`[`build_document`]`), and renders human-reviewable diffs (`[`render_diff`]`) without ever
//! mutating the files it judges.
//!
//! ```text
//! let (rules, warnings) = bluepencil::parse_rules(&rules_text)?;
//! let (joined, unmatched) = bluepencil::join(&rules, &observations);
//! let doc = bluepencil::build_document(raw_bytes, &rules, &observations, &rewrites, &warnings)?;
//! ```

pub mod cli;
pub mod diff;
pub mod emit;
pub mod failure;
#[doc(hidden)]
pub mod helptext;
pub mod inventory;
pub mod json;
pub mod observations;
pub mod proposals;
#[doc(hidden)]
pub mod pyrepr;
#[doc(hidden)]
pub mod repr_table;
pub mod util;
pub mod value;

pub use diff::{check_target, load_proposals, render_diff};
pub use failure::Failure;
pub use inventory::{parse_rules, Rule};
pub use observations::{Observation, Rewrite, KINDS};
pub use proposals::{build_document, generate, join, validate_proposals, Joined, COUNTING_METHOD};
pub use value::{Text, Value};

/// Execute the `bluepencil` command-line interface on a dedicated 512 MiB stack thread
/// and return the process exit code (`0`, `1`, or `2`).
pub fn run_cli() -> i32 {
    let child = std::thread::Builder::new()
        .stack_size(512 * 1024 * 1024)
        .spawn(crate::cli::run_cli)
        .expect("the CLI thread starts");
    child.join().unwrap_or(1)
}
