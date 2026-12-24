"""Tests for derived provider discordInviteUrl export (#7416)."""

from csv_to_json import build_provider_meta_from_names, derive_discord_invite_url


def test_valid_bare_and_prefixed_codes():
    assert derive_discord_invite_url("yeQ2hcd2TD") == "https://discord.com/invite/yeQ2hcd2TD"
    assert derive_discord_invite_url("invite/algorand") == "https://discord.com/invite/algorand"
    assert derive_discord_invite_url("invite/jpPMeSZ") == "https://discord.com/invite/jpPMeSZ"


def test_missing_and_malformed_values():
    for bad in (None, "", "   ", "https://discord.com/invite/abc", "invite/invite/abc", "a/b", "abc?x=1"):
        assert derive_discord_invite_url(bad) is None


def test_build_provider_meta_from_names_includes_discord_invite_url():
    providers = {
        "Algorand": {"slug": "algorand", "discord": "invite/algorand", "starred": True},
        "NoDiscord": {"slug": "no-discord", "discord": None, "starred": False},
    }
    categories = {"Algorand": {"sdks"}, "NoDiscord": {"apis"}}
    meta = build_provider_meta_from_names(providers, categories, "algorand")
    assert meta["algorand"]["discord"] == "invite/algorand"
    assert meta["algorand"]["discordInviteUrl"] == "https://discord.com/invite/algorand"
    assert meta["no-discord"]["discordInviteUrl"] is None
