//! Core library crate for the project.
//!
//! Keep domain logic here so `src/main.rs` stays a thin binary entrypoint
//! and `tests/` can test public module boundaries cleanly.

/// Returns a greeting for the given subject.
pub fn greet(name: &str) -> String {
    let trimmed = name.trim();
    if trimmed.is_empty() {
        return String::from("Hello, world!");
    }
    format!("Hello, {trimmed}!")
}

#[cfg(test)]
mod tests {
    use super::greet;

    #[test]
    fn greets_named_subject() {
        assert_eq!(greet("Rust"), "Hello, Rust!");
    }

    #[test]
    fn falls_back_on_blank_input() {
        assert_eq!(greet("   "), "Hello, world!");
    }
}
