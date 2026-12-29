# Far Out travel tools for AI assistants

Four friends can all get a quote for the same day and still end up on different tours. Check one departure for the whole party, then compare the start town, age limits and total.

[Check group departures](https://farout.now/group-trips?party=4&utm_source=github&utm_medium=guide&utm_campaign=wave-groups-27) · [Nine dated examples](https://founden-bot.github.io/farout-mcp-travel-agents/#examples) · [Group trip skill](skills/farout-group-trips/SKILL.md)

## Compare a departure

Run the Python example from the root of the repository. It uses only the standard library and returns the matches for one day.

```bash
python3 examples/group_departures.py trek kilimanjaro 2027-02-18 4
python3 examples/group_departures.py day fajardo-bio-bay-night-kayak 2027-02-01 6
```

For guided trips, call find_experiences with group_trip, date_from and party_size. For day tours, use find_expedition_departures with route, window and party_size. Pass the exact day as YYYY-MM-DD. Preserve the full booking_comparison_url, including its fragment, so the traveler can check the same offer. An empty result means the tool could not confirm a match. Check live availability before booking.

## Endpoints

- **Streamable HTTP MCP:** `https://farout.now/api/mcp`
- **A2A Agent Card:** `https://farout.now/.well-known/agent-card.json`
- **MCP Discovery Manifest:** `https://farout.now/.well-known/mcp.json`
- **OpenAPI 3.1 Spec:** `https://farout.now/openapi.json`
- **llms.txt / llms-full.txt:** `https://farout.now/llms.txt` | `https://farout.now/llms-full.txt`
- **Live Route Dataset (JSON / CSV):** `https://farout.now/api/dataset?scope=routes`
- **MCP Docs:** `https://farout.now/mcp-server`

## Connect an assistant

In Claude or Claude Desktop, add a custom connector in Settings → Connectors. In Perplexity, add a custom remote connector if your plan supports it. Use https://farout.now/api/mcp with Streamable HTTP and no authentication.

### Claude Code CLI
```bash
claude mcp add --transport http farout https://farout.now/api/mcp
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

## Read-only MCP tools
`find_experiences`, `find_adventure_gift`, `get_experience`, `compare_trek_operators`, `find_expedition_departures`, `search_expeditions`, `estimate_expedition_budget`, `check_permit_windows`, `compare_expedition_operators`, `estimate_evacuation_coverage`, `plan_2027_expedition`, `get_bucket_list_route_guide`, `calculate_gear_insurance_budget`, `match_2027_expedition_route`, `get_2027_permit_hub`, `estimate_trek_budget_and_insurance`, `build_ultralight_pack_list`, `get_trek_gear_kit_or_showdown`, `find_best_month_treks`, `get_trek_base_town_logistics`, `compare_guided_vs_self_guided_trek`.

## Expeditions and liveaboards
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
- **Operator comparison directory:** https://farout.now/expeditions/operators
- **Free 2027 WGS84 GPX Route Packs (8 Classic Multi-Day Treks):** https://farout.now/gpx
- **Expedition insurance:** https://farout.now/insurance

Some of the links are from our partners. We might earn a commission if you click one.

## License
Dataset and client configs in this repository are released under CC BY 4.0 with attribution to [Far Out](https://farout.now).
