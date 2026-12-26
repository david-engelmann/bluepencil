//! The one failure shape every module returns: a
//! named refusal, the Python's error classes all
//! printing as one error line at the CLI, or the
//! crash class, where the Python dies with an
//! uncaught exception and the port exits 1 in
//! silence (a named deviation in the dossier).

use crate::util::Msg;

/// Why a command stopped.
///
/// `Named` carries the message the CLI prints as its one error line
/// before exiting `1`. `Crash` exits `1` with no output, matching the
/// reference implementation's uncaught exception.
#[derive(Debug)]
pub enum Failure {
    /// A refusal with a message to print.
    Named(Msg),
    /// A silent failure that still exits `1`.
    Crash,
}

impl Failure {
    /// Build a `Named` failure from a plain string.
    pub fn named(text: &str) -> Failure {
        Failure::Named(Msg::str(text))
    }

    /// Build a `Named` failure from an already built message.
    pub fn named_msg(message: Msg) -> Failure {
        Failure::Named(message)
    }
}
