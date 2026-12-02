# Provenance and review

Source: https://github.com/Graphify-Labs/graphify
Pinned commit: d249de367088771edfe9acbc9613583899cafc89 (0.9.124).

Original skill was obtained with the host skill installer into a non-discoverable
staging directory, then replaced with this limited entrypoint. Upstream hooks,
MCP configuration, automatic installation and cloud-selection instructions are
not installed. See docs/security/GRAPHIFY_REVIEW.md in the project for the
original findings and the scope of this adaptation.

The actual Graphify structural extractor is used; the project wrapper supplies
input selection, output handling and a simple bounded search over its JSON.
Licenses and attribution are retained in this bundle and the source cache.
