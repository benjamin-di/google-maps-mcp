# Changelog

All notable changes are recorded here. This project follows Semantic Versioning.

## [0.7.7] - 2026-12-26

### Fixed

- Spend less time comparing stop orders when planning a multi-stop route. (ae6e8b8a3f)

### Upgrade

- Action required: none.
- Rollback: compatible with 0.7.6.

## [0.7.6] - 2026-12-26

### Changed

- Show how leaving earlier can turn a shortened museum visit into a full hour, with a prompt to try in your assistant.
- Explain how to include the final venue for opening-hours checks in both route tools. Route calculations and defaults are unchanged.

### Upgrade

- Action required: none.
- Rollback: compatible with 0.7.5. No state or configuration changes.

## [0.7.5] - 2026-12-26

### Changed

- Add VS Code and Cursor install buttons alongside manual setup and local CLI commands.
- Show a route card with a fictional map and a closing-time warning. Link to the MCP Registry and Glama.

### Upgrade

- Action required: none.
- Rollback: compatible with 0.7.4. No server or configuration changes.

## [0.7.4] - 2026-12-26

### Changed

- Start with a walking itinerary and a closing-time warning. Add setup examples for Claude Code, Codex, Claude Desktop, Cursor and VS Code, and move the detailed tool guide to the reference.
- Publish the stdio setup for google-maps-keyless-mcp to the MCP Registry.
- Update the locked dnspython dependency to 2.9.2.

### Upgrade

- Action required: none.
- Rollback: compatible with 0.7.3. Rolling back the image restores the earlier dependency.

## [0.7.3] - 2026-12-26

### Changed

- Link from restaurant reservation links to Dine MCP for checking available times on supported booking pages.

### Upgrade

- Action required: none.
- Rollback: compatible with 0.7.2. No runtime changes.

## [0.7.2] - 2026-12-11

### Fixed

- Discard cached Google consent cookies and retry once with a fresh session when Google rejects a request with HTTP 400 (e.g., intermittent invalid `NID` cookies), avoiding 6-hour `schema_changed` outages.

### Upgrade

- Action required: none.
- Rollback: compatible with 0.7.1.

## [0.7.1] - 2026-11-26

### Fixed

- Declare `MAPS_MCP_DEPS_IMAGE` in global `Dockerfile` scope, exclude `scripts/smoke-image.sh` from public exports, and run offline `publish-public --check-head` in `make check`.

### Upgrade

- Action required: none.
- Rollback: compatible with 0.7.0.

## [0.7.0] - 2026-11-23

### Changed

- Trim MCP server instructions to remove redundant tool/parameter re-listings and the raw error-table dump.
- Migrate CI checks and image promotion to native Jenkins `fleetPipeline` with `mainCandidate`.

### Added

- Verify immutable Maps vendor source and projection during CI checks and vendor refresh.

### Upgrade

- Action required: none.
- Rollback: compatible with 0.6.3; stateless read-only server with no schema or persistent state changes.

## [0.6.3] - 2026-11-08

### Fixed

- Identify the producing version and source revision in map views and JSON diagnostics (#3).

### Upgrade

- Action required: none.
- Rollback: compatible with 0.6.2.

[0.6.3]: https://github.com/benjamin-di/google-maps-mcp/releases/tag/v0.6.3

## [0.6.2] - 2026-10-31

_Security: require patched FastMCP; older releases pin an affected version._

### Security

- Require FastMCP 4.1.4 or a compatible 4.1 patch release to resolve component authorization and OAuth issuer-binding advisories.

### Upgrade

- Action required: none.
- Rollback: compatible with 0.6.1, but restores its affected FastMCP dependency.

[0.6.2]: https://github.com/benjamin-di/google-maps-mcp/releases/tag/v0.6.2