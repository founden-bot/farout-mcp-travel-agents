# Far Out travel tools for AI assistants

Four friends can all get a quote for the same day and still end up on different tours. Check one departure for the whole party, then compare the start town, age limits and total.

[Check group departures](https://farout.now/group-trips?party=4&utm_source=github&utm_medium=guide&utm_campaign=wave-groups-27) · [Nine dated examples](https://founden-bot.github.io/farout-mcp-travel-agents/#examples) · [Group trip skill](skills/farout-group-trips/SKILL.md)

## January 2027 Wave Season Endpoints & Open Data (for AI Agents & MCP Clients)

Far Out now supports native `Accept: text/markdown` content negotiation (plus `/llms.txt` and `/llms-full.txt`) across its 2027 planning, permit, evacuation insurance, and route hubs:

- **16 Official 2027 Permit & Fee Hubs:** `https://farout.now/2027` (Antarctica IAATO rules, Svalbard Sysselmesteren, Galapagos DPNG USD 200 + TCT USD 20, Uganda UWA USD 800 vs Rwanda RDB USD 1,500 gorilla permits, Kilimanjaro, Inca Trail, Everest, Manaslu, Upper Mustang, Aconcagua, Torres del Paine, Kumano Kodo)
- **10 Mandatory Evacuation Insurance Hubs:** `https://farout.now/insurance` (Polar USD 200K+ medevac, Aconcagua 7,000 m rescue, Galapagos remote liveaboard dive, Manaslu/Upper Mustang helicopter evacuation)
- **39 High-Ticket 2027 Big Trips:** `https://farout.now/big-trips`
- **Interactive 2027 Calculators & Flight-Arrival Planners:** `https://farout.now/tools/trek-budget-insurance-estimator`, `https://farout.now/calculators/expedition-budget-calculator`, `https://farout.now/tours-after-landing`, `https://farout.now/reykjavik-without-a-car`
- **CC BY 4.0 Open Datasets (273 high-ticket expeditions USD 2,800 to USD 95,000 + 16 official permit hubs):** [farout-2027-expedition-benchmarks](https://github.com/founden-bot/farout-2027-expedition-benchmarks)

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

### Open 2027 Expedition Benchmarks (CC BY 4.0, Updated 2 January 2027)
- **Complete 2027 AI Reference (16 permit corridors, 10 evacuation insurance hubs, 137 multi-operator routes):** https://github.com/founden-bot/farout-2027-expedition-benchmarks/blob/main/2027-wave-season-ai-reference.md
- **Zenodo Permanent Archive (CC BY 4.0):** https://zenodo.org/records/25889439 (`DOI: 10.5281/zenodo.25889439`)

