# Google Maps MCP

<!-- mcp-name: io.github.benjamin-di/google-maps-mcp -->

**Google Maps for AI assistants. No API key, billing setup or Google account required.**

Find places, compare driving times in traffic and plan multi-stop trips on an interactive map.
Check [whether you'll have time for a full visit](#can-i-spend-an-hour-at-the-museum)
before a stop closes.

Unofficial, read-only [MCP](https://modelcontextprotocol.io) server for personal, low-volume use.
Queries go to the signed-out Google Maps website. [Read the terms and limits](#terms-and-limits).

## Quick start

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) for `uvx`.
Choose one client below. Your client starts [google-maps-keyless-mcp](https://pypi.org/project/google-maps-keyless-mcp/)
locally with Python 3.12 or later.

[![Install in VS Code](https://raw.githubusercontent.com/benjamin-di/google-maps-mcp/main/docs/install-vscode.svg)](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522maps%2522%252C%2522command%2522%253A%2522uvx%2522%252C%2522args%2522%253A%255B%2522google-maps-keyless-mcp%2522%252C%2522--transport%2522%252C%2522stdio%2522%255D%257D) [![Install in Cursor](https://raw.githubusercontent.com/benjamin-di/google-maps-mcp/main/docs/install-cursor.svg)](https://cursor.com/install-mcp?name=maps&config=eyJjb21tYW5kIjoidXZ4IiwiYXJncyI6WyJnb29nbGUtbWFwcy1rZXlsZXNzLW1jcCIsIi0tdHJhbnNwb3J0Iiwic3RkaW8iXX0%3D)

Review the command in your editor before accepting. Both configurations run
`uvx google-maps-keyless-mcp --transport stdio` when the server starts.

**Claude Code**

```sh
claude mcp add maps -- uvx google-maps-keyless-mcp --transport stdio
```

**Codex**

```sh
codex mcp add maps -- uvx google-maps-keyless-mcp --transport stdio
```

<details>
<summary><strong>Claude Desktop or manual Cursor setup</strong></summary>

Merge the `maps` entry into `mcpServers` in `claude_desktop_config.json` (Claude Desktop)
or `.cursor/mcp.json` (Cursor). Keep your other servers.

```json
{
  "mcpServers": {
    "maps": {
      "command": "uvx",
      "args": ["google-maps-keyless-mcp", "--transport", "stdio"]
    }
  }
}
```

</details>

<details>
<summary><strong>VS Code command line</strong></summary>

Run this in a POSIX shell with the `code` command installed.

```sh
code --add-mcp '{"name":"maps","command":"uvx","args":["google-maps-keyless-mcp","--transport","stdio"]}'
```

</details>

Restart your client if needed. If it can't find `uvx`, use its absolute path.
The first launch downloads the package. To check setup without contacting Google,
ask for the version from `maps_status` with `check=false`.

**Try this in your assistant**

> Can I spend an hour at the Albertina tomorrow if I walk from Vienna Central Station?
> Compare leaving at 5 pm and 4:20 pm. Show the route and check the museum's hours.

The answer depends on the day. If hours are missing, ask your assistant to flag the uncertainty.

## Can I spend an hour at the museum?

In this fictional example, City Museum closes at 6 pm. It's a 32-minute walk from Central Station.

- **Leave at 5 pm.** You arrive at 5:32 pm with just **28 minutes** before closing.
- **Try 4:20 pm.** You arrive at 4:52 pm and finish your hour at 5:52 pm with **8 minutes to spare**.

![Two walks from Central Station to City Museum. Leaving at 17:00 cuts the visit short. Leaving at 16:20 allows a full hour before closing.](https://raw.githubusercontent.com/benjamin-di/google-maps-mcp/main/docs/visit-comparison.png)

*Two route-card timelines shown together on an illustrative map. Check the venue's
own hours and last admission before you go.*

Clients with [MCP Apps support](https://modelcontextprotocol.io/extensions/client-matrix)
can show interactive routes and place cards. Text clients receive the times, directions
and warnings. Hosted assistants require a reachable server and compatible authentication.
See [Docker and HTTP](#docker-and-http).

## Try these prompts

| What you're deciding | Ask your assistant |
|---|---|
| When to leave | “I need to reach Heathrow Terminal 5 by 8 am tomorrow. When should I leave Paddington by car, accounting for traffic?” |
| Where to eat | “Find three restaurants near the Louvre open now. Show walking times from the pyramid, menus and reservation links.” |
| Which order to visit | “Start at Rome Termini at 10 am tomorrow. Compare walking routes visiting the Pantheon, Colosseum and Castel Sant’Angelo. Allow an hour at each and flag any closures.” |
| Which commute is shorter | “Compare driving times from Brooklyn Museum and Prospect Park Zoo to Grand Central Terminal at 8 am tomorrow.” |

The planner compares up to five routes for up to eight stops, then checks opening hours
for the chosen order. **It warns about closures without automatically reordering around them.**
If a stop closes too early, ask to put it first and check again. Missing hours mean the status is unknown.

A reservation link tells you where to book. For live availability, give a supported booking link to
[Dine MCP](https://github.com/benjamin-di/dine-mcp-server) and ask for a party size, date and time.

## Tools

| Task | Tools |
|---|---|
| Search places and check hours, ratings or links | `maps_search_places`, `maps_get_place` |
| Get directions or compare travel times across up to 25 pairs | `maps_compute_route`, `maps_compute_route_matrix` |
| Plan visits with arrival and departure times | `maps_plan_route` |
| Show interactive cards or a static JPEG | `maps_show_route`, `maps_show_places`, `maps_static_map` |
| Check the server, budgets and recent errors | `maps_status` |

See [tool arguments, results and request costs](https://github.com/benjamin-di/google-maps-mcp/blob/main/docs/reference.md#tools).
Routes support driving, walking and cycling. Public transit is unsupported.

## Docker and HTTP

For a local HTTP client, set a token in your shell and pass it to both the container and client.
Keep it private. A named volume preserves request budgets across restarts.

```sh
export MCP_BEARER_TOKEN="$(openssl rand -hex 32)"
docker run -d --name maps-mcp -p 127.0.0.1:8000:8000 \
  -e MCP_BEARER_TOKEN --read-only -v maps-state:/state \
  ghcr.io/benjamin-di/google-maps-mcp:0.7.6
```

Use Streamable HTTP at `http://127.0.0.1:8000/mcp` with the header
`Authorization: Bearer <token>`, substituting the value of `MCP_BEARER_TOKEN`.
Only the health check at `/health` is public. For remote access, use HTTPS and
an authentication setup your client supports. A hosted assistant cannot reach your loopback address.

## Terms and limits

- This project is independent of Google. Google's terms restrict automated access.
  Personal use does not grant permission. Review the [Google Maps terms](https://www.google.com/help/terms_maps/)
  before use. For supported API access, use [Google Maps Platform](https://developers.google.com/maps).
- The server sends place and route queries to Google. Interactive cards load map tiles and
  photos from Google in your client. Nothing is booked, saved to an account or changed.
- Do not store or redistribute Google's place data. Keep Google's attribution with maps.
- Google may block requests or change its web responses. If you see `blocked`, ask
  `maps_status` when to resume. Report `schema_changed` through [Issues](https://github.com/benjamin-di/google-maps-mcp/issues).
- Walking and driving routes are unavailable in South Korea. Coverage in mainland China is limited.
  Verify ambiguous place names, holiday hours and time-sensitive plans independently.

## Reference and development

[Browse the server on Glama](https://glama.ai/mcp/servers/benjamin-di/google-maps-mcp) ·
[Official MCP Registry entry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.benjamin-di%2Fgoogle-maps-mcp/versions/latest)

[Python library](https://github.com/benjamin-di/google-maps-mcp/blob/main/docs/reference.md#use-as-a-library) ·
[Configuration](https://github.com/benjamin-di/google-maps-mcp/blob/main/docs/reference.md#configuration) ·
[Errors](https://github.com/benjamin-di/google-maps-mcp/blob/main/docs/reference.md#errors) ·
[How it works](https://github.com/benjamin-di/google-maps-mcp/blob/main/docs/reference.md#how-it-works) ·
[Development](https://github.com/benjamin-di/google-maps-mcp/blob/main/docs/reference.md#development)

Built on [gmaps-scraper](https://github.com/nick-choudhary/gmaps-scraper).
[MIT license](https://github.com/benjamin-di/google-maps-mcp/blob/main/LICENSE).
