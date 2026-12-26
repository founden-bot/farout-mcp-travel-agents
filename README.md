# Far Out MCP Server & Open Travel Data for AI Agents (2027 Wave Season)

Zero-auth, read-only **Model Context Protocol (MCP)** server (`now.farout/experiences` v2.0.0), **A2A Agent Card**, **OpenAPI 3.1 REST API**, **llms.txt**, and **CC BY 4.0 WGS84 GPX / GeoJSON / CSV datasets** powering real-time 2027 expedition, Antarctica small-ship cruise, Galapagos & Coral Triangle dive liveaboard, permit-window, and operator price comparisons.

**Live Production Endpoints (No API Key Required):**
- **Streamable HTTP MCP:** `https://farout.now/api/mcp`
- **A2A Agent Card:** `https://farout.now/.well-known/agent-card.json`
- **MCP Discovery Manifest:** `https://farout.now/.well-known/mcp.json`
- **OpenAPI 3.1 Spec:** `https://farout.now/openapi.json`
- **llms.txt / llms-full.txt:** `https://farout.now/llms.txt` | `https://farout.now/llms-full.txt`
- **Live Route Dataset (JSON / CSV):** `https://farout.now/api/dataset?scope=routes`
- **MCP Docs:** `https://farout.now/mcp-server`

## Quick Connect (Non-ChatGPT AI Clients)

### Claude Code CLI
```bash
claude mcp add --transport http farout https://farout.now/api/mcp
```

### Claude Desktop / Cursor / Windsurf / Cline
Add to `claude_desktop_config.json`, `.cursor/mcp.json`, or Windsurf MCP settings:
```json
{
  "mcpServers": {
    "farout": {
      "url": "https://farout.now/api/mcp",
      "transport": "streamable-http"
    }
  }
}
```

### Gemini CLI (`~/.gemini/settings.json`)
```json
{
  "mcpServers": {
    "farout": {
      "httpUrl": "https://farout.now/api/mcp"
    }
  }
}
```

## 21 Read-Only MCP Tools Included
`find_experiences`, `find_adventure_gift`, `get_experience`, `compare_trek_operators`, `find_expedition_departures`, `search_expeditions`, `estimate_expedition_budget`, `check_permit_windows`, `compare_expedition_operators`, `estimate_evacuation_coverage`, `plan_2027_expedition`, `get_bucket_list_route_guide`, `calculate_gear_insurance_budget`, `match_2027_expedition_route`, `get_2027_permit_hub`, `estimate_trek_budget_and_insurance`, `build_ultralight_pack_list`, `get_trek_gear_kit_or_showdown`, `find_best_month_treks`, `get_trek_base_town_logistics`, `compare_guided_vs_self_guided_trek`.

## Wave Season 2027 High-Ticket Expedition & Liveaboard Hubs (Verified Live)
- **Antarctica Small-Ship Cruises (2027):** https://farout.now/blog/antarctica-expedition-cruise-prices-2027-small-ships-compared
- **South Georgia, Falklands & Scotia Arc (2027):** https://farout.now/blog/south-georgia-falklands-antarctica-2027-expedition-cost-guide
- **Svalbard Arctic Expeditions & Cruises (2027):** https://farout.now/blog/svalbard-polar-expedition-cruises-2027-best-ships-months-prices
- **Greenland, Vatnajokull & South Pole Ski Crossings:** https://farout.now/blog/ski-across-an-ice-cap-greenland-vatnajokull-south-pole
- **Solo Dive Liveaboards & Shared Berths (2027):** https://farout.now/solo/dive-boats
- **Raja Ampat 10-Night Liveaboard:** https://farout.now/experiences/raja-ampat-10-nights-indo-master-liveaboard
- **Komodo 10-Night Liveaboard:** https://farout.now/experiences/komodo-10-nights-indo-master-liveaboard
- **Galapagos Wolf & Darwin Liveaboard:** https://farout.now/experiences/galapagos-master-wolf-darwin-liveaboard
- **Galapagos 2027 Verified Operators:** https://farout.now/expeditions/operators/galapagos/2027
- **Single Supplements Compared (Intrepid, G Adventures, Exodus, Explore):** https://farout.now/blog/single-supplement-2027-intrepid-g-adventures-exodus-explore-compared
- **58-Destination Operator Comparison Directory:** https://farout.now/expeditions/operators
- **Free 2027 WGS84 GPX Route Packs (8 Classic Multi-Day Treks):** https://farout.now/gpx
- **Mandatory Polar & 6,000 m Evacuation Cover:** https://farout.now/insurance

## License
Dataset and client configs in this repository are released under CC BY 4.0 with attribution to [Far Out](https://farout.now).
