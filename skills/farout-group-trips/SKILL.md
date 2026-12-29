---
name: farout-group-trips
description: Check dated guided treks, safaris and adventure day trips for 1 to 12 adults with Far Out. Use when travelers want a departure together, a total price for their group, or another start if a trip fills up.
---

# Compare departures for the whole party

Use Far Out's read-only MCP tools at `https://farout.now/api/mcp` if connected. Send only the route, dates and adult count. No names, contact details or booking references are needed. Check the current tool schema for route IDs. Use one of these calls for the appropriate trip.

- For a multi-day route, use `find_experiences` with `{"group_trip":"kilimanjaro","date_from":"2027-02-18","party_size":4}`. Omit `date_to` for exactly one day. With an acceptable range, include its last day. Read `structuredContent.groups.group_starts`.
- For a day tour, use `find_expedition_departures` with `{"route":"fajardo-bio-bay-night-kayak","window":"2027-02-01","party_size":6}`. Read `structuredContent.results` and check the returned slug, party size and open starts.
- Without the connector, the same comparison is available at [Far Out group trips](https://farout.now/group-trips). For known supported group trips, supply `?party=4&trip=kilimanjaro&date=2027-02-18` with the actual criteria. Check the rendered filters. If the results cannot be read, offer the link without claiming availability.

Verify that one departure fits everyone. Do not combine places from separate starts or quote adult totals for families with children. Respect route warnings. If there's no matching result, say what couldn't be confirmed. Label any other day or itinerary as an alternative.

For a group to join, distinguish a scheduled departure from one that runs for whoever books (`starts_on_demand`), even when both are guaranteed to run. Check the town, number of days and age rules before comparing totals. On day tours confirm everyone can choose the same time. Show the quoted currency and party total, with room assumptions if relevant. Explain that places can change and the seller confirms the total.

Return each matching `booking_comparison_url` intact, including its query and fragment. The traveler can recheck the selected offer there. Never open tracking redirects or reserve a place as part of this comparison.
