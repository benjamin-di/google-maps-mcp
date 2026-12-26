# Google Maps MCP

<!-- mcp-name: io.github.benjamin-di/google-maps-mcp -->

**Ask your assistant how long it takes to get there and whether you'll have time to stay.**
Find places, compare routes and check opening hours. Runs locally with **no Google API key,
billing setup or Google account**.

> **You** · If I leave Vienna Central Station at 5 pm and walk to the Albertina, can I spend an hour there?
>
> **Assistant** · You'd arrive around 5:32 pm. The museum closes at 6 pm, leaving you **28 minutes**.
> Leave before 4:28 pm to allow a full hour plus time for entry.

![Illustrative timeline showing a 32-minute walk and 28 minutes at the museum before closing](https://raw.githubusercontent.com/benjamin-di/google-maps-mcp/main/docs/visit.svg)

*Illustrative times. Check the venue's own hours and last admission before you go.*

Unofficial, read-only [MCP](https://modelcontextprotocol.io) server for personal, low-volume use.
It sends queries to the signed-out Google Maps website. [Read the terms and limits](#terms-and-limits).

## Quick start

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) for the `uvx` command.
The [PyPI package](https://pypi.org/project/google-maps-keyless-mcp/) requires Python 3.12 or later.
Choose one setup. Your client starts the server.

**Claude Code**

```sh
claude mcp add maps -- uvx google-maps-keyless-mcp --transport stdio
```

**Codex**

```sh
codex mcp add maps -- uvx google-maps-keyless-mcp --transport stdio
```

**Claude Desktop or Cursor**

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

**VS Code with GitHub Copilot** (POSIX shell with the `code` command)

```sh
code --add-mcp '{"name":"maps","command":"uvx","args":["google-maps-keyless-mcp","--transport","stdio"]}'
```

Restart your client if needed. If it can't find `uvx`, use its absolute path.
The first launch downloads the package. Ask your assistant to check the connection without contacting Google.

> Run `maps_status` with `check=false`. Show the server version and remaining request budget.

Then try a walk with a closing-time check.

> Walk from Vienna Central Station to the Albertina today at 5 pm. Treat the museum as a
> 60-minute stop. When would I arrive? Flag any closing time during my visit.

Clients that support [MCP Apps](https://modelcontextprotocol.io/extensions/client-matrix)
can display interactive maps, route timelines and place cards. Text clients get the route,
times and warnings too. Hosted clients need a reachable server and compatible authentication.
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
  ghcr.io/benjamin-di/google-maps-mcp:0.7.4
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

[Python library](https://github.com/benjamin-di/google-maps-mcp/blob/main/docs/reference.md#use-as-a-library) ·
[Configuration](https://github.com/benjamin-di/google-maps-mcp/blob/main/docs/reference.md#configuration) ·
[Errors](https://github.com/benjamin-di/google-maps-mcp/blob/main/docs/reference.md#errors) ·
[How it works](https://github.com/benjamin-di/google-maps-mcp/blob/main/docs/reference.md#how-it-works) ·
[Development](https://github.com/benjamin-di/google-maps-mcp/blob/main/docs/reference.md#development)

Built on [gmaps-scraper](https://github.com/nick-choudhary/gmaps-scraper).
[MIT license](https://github.com/benjamin-di/google-maps-mcp/blob/main/LICENSE).
