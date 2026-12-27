"""Count STAC items on Microsoft Planetary Computer for a collection, bbox and date range.

    python stac_count.py COLL W S E N START END [MAX_CLOUD]

Metadata only (ids and dates), paging through the results. With MAX_CLOUD, only items whose
eo:cloud_cover is below it are counted. Stops with an error past MAX_PAGES pages, because a
count cut short must not look like a full one. Each page request goes through the shared
retry code in common/src/hcommon/http.py, so one dropped connection does not end a long
count (install it with `pip install -e ./common`)."""
import json
import sys

URL = "https://planetarycomputer.microsoft.com/api/stac/v1/search"
MAX_PAGES = 200


def _fetch(url, body, method="POST"):
    from hcommon.http import fetch  # imported here so the counting code can be tested without it

    data = json.dumps(body).encode() if method.upper() == "POST" else None
    return json.loads(fetch(url, body=data, headers={"Content-Type": "application/json"}, timeout=120))


def count(coll, bbox, start, end, max_cloud=None, fetch=_fetch, max_pages=MAX_PAGES):
    body = {"collections": [coll], "bbox": bbox, "datetime": f"{start}/{end}", "limit": 1000,
            "fields": {"include": ["id", "properties.datetime"], "exclude": ["assets", "links", "geometry"]}}
    if max_cloud is not None:
        body["query"] = {"eo:cloud_cover": {"lt": max_cloud}}
    total, pages, days = 0, 0, set()
    page = (URL, body, "POST")
    while page:
        if pages >= max_pages:
            raise SystemExit(f"more than {max_pages} pages; narrow the box or the dates (no count written)")
        d = fetch(*page)
        feats = d["features"]
        total += len(feats)
        pages += 1
        days.update(f["properties"]["datetime"][:10] for f in feats if f.get("properties", {}).get("datetime"))
        link = next((x for x in d.get("links", []) if x.get("rel") == "next"), None)
        page = (link["href"], link.get("body", body), link.get("method", "GET")) if link and feats else None
    return {"collection": coll, "bbox": bbox, "start": start, "end": end, "items": total,
            "distinct_days": len(days), "pages": pages, **({"max_cloud": max_cloud} if max_cloud is not None else {})}


if __name__ == "__main__":
    a = sys.argv
    print(json.dumps(count(a[1], [float(v) for v in a[2:6]], a[6], a[7], float(a[8]) if len(a) > 8 else None)))
