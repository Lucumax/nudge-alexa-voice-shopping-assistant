# Changelog

Format follows Keep a Changelog. Dates are commit dates.

## [Unreleased]

### Added
- `docs/ARCHITECTURE.md`, `docs/USAGE.md`, `examples/mcp_client.py` (a standard-library MCP client), `CONTRIBUTING.md`, `SECURITY.md` and this changelog.

## 2026-10-22 (first public release, not versioned)

### Changed
- README: plain-language first screen, a simulation box and a three-command quick start.

### Fixed
- A stray "null" in the digest text and an origin label that claimed approval.

### Added
- First public release: the simulated Alexa+ shopping assistant. Three autonomy tiers per category with earned autonomy, a read-back bound to a proposal id and a terms hash, a step-up code for orders of $100 or more, 24 hour undo, reconcile on unknown outcomes, signed hash-chained receipts, a 16-tool MCP server with person and agent tokens, a rule-based language layer, an animated explainer and 297 tests. MIT licence.
