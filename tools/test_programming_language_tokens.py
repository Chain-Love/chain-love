"""Tests for derived SDK programmingLanguageTokens export (#7413)."""

from csv_to_json import derive_programming_language_tokens, ensure_sdks_tbd_fields


def test_multi_language_order_and_dedup():
    assert derive_programming_language_tokens("JavaScript, TypeScript") == ["JavaScript", "TypeScript"]
    assert derive_programming_language_tokens("TypeScript, JavaScript") == ["JavaScript", "TypeScript"]
    assert derive_programming_language_tokens("Rust, Rust, Go") == ["Go", "Rust"]


def test_whole_token_and_punctuation():
    assert derive_programming_language_tokens("Go, C") == ["C", "Go"]
    js_tokens = derive_programming_language_tokens("JavaScript")
    assert js_tokens == ["JavaScript"]
    assert "Java" not in js_tokens
    assert derive_programming_language_tokens("C++, C#") == ["C#", "C++"]


def test_unknown_and_reserved_markers():
    assert derive_programming_language_tokens(None) is None
    assert derive_programming_language_tokens("") is None
    assert derive_programming_language_tokens("TBD") is None
    assert derive_programming_language_tokens("N/A, unknown") is None


def test_ensure_sdks_preserves_original_and_counts():
    payload = {
        "sdks": [
            {"slug": "algorand-js", "programmingLanguage": "JavaScript, TypeScript"},
            {"slug": "unknown-sdk", "programmingLanguage": ""},
        ]
    }
    ensure_sdks_tbd_fields(payload)
    assert len(payload["sdks"]) == 2
    assert payload["sdks"][0]["programmingLanguage"] == "JavaScript, TypeScript"
    assert payload["sdks"][0]["programmingLanguageTokens"] == ["JavaScript", "TypeScript"]
    assert payload["sdks"][1]["programmingLanguage"] == ""
    assert payload["sdks"][1]["programmingLanguageTokens"] is None
