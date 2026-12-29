"""Look up an exact departure, without credentials or personal data."""
import argparse
import datetime
import json
from urllib.parse import urlparse, parse_qs

from query_mcp_python import call_mcp


def lookup(kind, route, day, adults):
    if kind == "trek":
        name = "find_experiences"
        args = {"group_trip": route, "party_size": adults, "date_from": day}
    else:
        name = "find_expedition_departures"
        args = {"route": route, "party_size": adults, "window": day}
    raw = call_mcp("tools/call", {"name": name, "arguments": args})
    events = [line[5:].strip() for line in raw.splitlines() if line.startswith("data:")]
    response = json.loads(events[-1] if events else raw)
    result = response.get("result", {})
    if response.get("error") or result.get("isError"):
        raise ValueError("Check the route ID and date against tools/list.")
    data = result["structuredContent"]
    groups = data.get("groups") or {}
    rows = groups.get("group_starts", []) if kind == "trek" else data.get("results", [])
    matches = []
    for row in rows:
        href = row.get("booking_comparison_url") or ""
        link = urlparse(href)
        query = parse_qs(link.query)
        if (link.scheme != "https" or link.netloc != "farout.now"
                or query.get("date") != [day] or query.get("party") != [str(adults)]
                or row.get("party_size") != adults):
            continue
        if kind == "trek":
            if (link.path != "/group-trips" or query.get("trip") != [route]
                    or row["starts"] != day or row["places_left"] < adults):
                continue
        elif (link.path != "/expeditions/" + route or row["slug"] != route
              or day not in row["open_starts"]):
            continue
        matches.append(row)
    return {"read": groups.get("read") or data.get("checked_on"), "matches": matches}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=("trek", "day"))
    parser.add_argument("route")
    parser.add_argument("day", type=datetime.date.fromisoformat)
    parser.add_argument("adults", type=int, choices=range(1, 13))
    options = parser.parse_args()
    print(json.dumps(lookup(options.kind, options.route, options.day.isoformat(), options.adults),
                     indent=2, ensure_ascii=False))
