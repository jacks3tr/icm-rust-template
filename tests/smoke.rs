use icm_rust_service::greet;

#[test]
fn boundary_greeting_trims_whitespace() {
    assert_eq!(greet("  rustacean  "), "Hello, rustacean!");
}
