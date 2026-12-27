"""Did VIIRS active-fire flag the confirmed burned villages? (pre-registered test)

Settings are fixed in docs/preregistration_fire.md. Two steps:

  fire_check.py scan     find the fire granules over each site in its window, read the
                         fire mask and its terrain-corrected positions, and write
                         per-site, per-overpass class counts to local/fire/ (git-ignored)
  fire_check.py summary  print aggregate rates and the test only

Two more steps give the flag counts alone, in about 20 minutes instead of many hours, and
write them where a site page or a check can read them:

  fire_check.py fires    save the fire pixels each granule lists over the area, with the
                         positions NOAA printed in the same file, to local/fire/ (no
                         geolocation file needed, so no count of clear or cloudy looks)
  fire_check.py totals   count flagged places from those pixels and write counts per area
                         and kind of place to --write (no ids, no names, no positions)
  fire_check.py files    write one line per satellite and day to --write: how many of NOAA's
                         files covered the area, and a checksum of their sorted names, so a
                         rerun can be compared with this one

Any monitor can run it on its own confirmed burnings: pass --events (one or more CSVs in
the events schema, each a reported group) and --aois (footprints keyed by event_id,
under a local/ folder). The defaults are the pre-registered settings.

Footprints are read only through load_local_aois. Nothing positional is printed.
Data: NOAA's public AWS buckets (Enterprise Active Fire v1r2, VIIRS I-band).
"""

from __future__ import annotations

import csv
import functools
import hashlib
import io
import json
import math
import re
import statistics
import sys
import threading
import urllib.request
import multiprocessing
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from datetime import date, datetime, timedelta
from pathlib import Path

import h5py
import numpy as np
from shapely import wkt
from shapely.geometry import Point, shape

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from sudan_radar.events import load_local_aois  # noqa: E402

LOCAL = ROOT / "local" / "fire"
BUCKETS = {"npp": "noaa-nesdis-snpp-pds", "n20": "noaa-nesdis-n20-pds"}
FIRE_PREFIX = "VIIRS_EFIRE_VIIRSI_EDR"
GEO_PREFIX = "VIIRS-IMG-GEO-TC"
PRODUCT_START = date(2024, 2, 22)  # first day in both buckets (listed 17 Dec 2026)
RADIUS_KM = 1.0
SHIFT_KM = 5.0
EVENT_FILES = ["data/events_yale_hrl_2024.csv", "data/events_yale_hrl_kutum_oct2024.csv"]
# Wide UTC windows of start time that may cover Sudan (afternoon and night passes).
# Physics: a 13:30 local-time orbit sees 22-27 E at about 10:50-12:55 and 22:50-00:55
# UTC across its swath; the windows add margin, and the check days test it.
WIDE = [(10 * 60 + 30, 13 * 60 + 15), (22 * 60 + 30, 24 * 60), (0, 1 * 60 + 15)]
# Both satellites repeat their ground track every 16 days in 227 orbits, so passes over a
# place recur every 16 x 1440 / 227 minutes. The first day of each run of window days is
# scanned wide; on later days only granules starting within MARGIN minutes of a predicted
# pass are read. One day in CHECK_EVERY is scanned wide again as a check, and any hit the
# prediction would have missed is logged in hit_minutes.txt as "wide-only".
ORBIT_MIN = 16 * 1440 / 227
MARGIN, CHECK_EVERY = 6, 16


class RangeFile(io.RawIOBase):
    """Read-only HTTP file served by range requests, with a block cache."""

    def __init__(self, url: str, size: int, block: int = 1 << 16):
        self.url, self.size, self.block, self.pos, self.cache = url, size, block, 0, {}

    def readable(self): return True
    def seekable(self): return True
    def tell(self): return self.pos

    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else self.pos + off if whence == 1 else self.size + off
        return self.pos

    def _blk(self, i):
        if i not in self.cache:
            a = i * self.block
            b = min(self.size, a + self.block) - 1
            self.cache[i] = get(self.url, f"bytes={a}-{b}")
        return self.cache[i]

    def readinto(self, buf):
        n = min(len(buf), self.size - self.pos)
        if n <= 0:
            return 0
        out, p = bytearray(), self.pos
        while len(out) < n:
            i, o = divmod(p, self.block)
            chunk = self._blk(i)[o:o + n - len(out)]
            out += chunk
            p += len(chunk)
        buf[:n] = out
        self.pos += n
        return n


def get(url: str, rng: str | None = None) -> bytes:
    for k in range(5):
        try:
            req = urllib.request.Request(url, headers={"Range": rng} if rng else {})
            with urllib.request.urlopen(req, timeout=180) as r:
                return r.read()
        except Exception:
            if k == 4:
                raise
    raise RuntimeError("unreachable")


@functools.lru_cache(maxsize=4096)
def list_day(sat: str, prefix: str, d: date) -> list[tuple[str, int]]:
    base = f"https://{BUCKETS[sat]}.s3.amazonaws.com/"
    out, token = [], None
    while True:
        q = f"?list-type=2&prefix={prefix}/{d:%Y/%m/%d}/"
        if token:
            q += "&continuation-token=" + urllib.request.quote(token, safe="")
        t = get(base + q).decode()
        out += [(k, int(s)) for k, s in re.findall(r"<Key>(.*?)</Key>.*?<Size>(\d+)</Size>", t)]
        m = re.search(r"<NextContinuationToken>(.*?)</NextContinuationToken>", t)
        if not m:
            return out
        token = m.group(1)


def start_minute(key: str) -> int:
    m = re.search(r"_s\d{8}(\d{2})(\d{2})", key)
    return int(m.group(1)) * 60 + int(m.group(2))


def load_sites(event_files=None, aois_path=None) -> list[dict]:
    aois = load_local_aois(Path(aois_path) if aois_path else ROOT / "local" / "aois.geojson")
    sites = []
    for f in event_files or [ROOT / f for f in EVENT_FILES]:
        f = Path(f)
        group = {"events_yale_hrl_2024": "north_darfur", "events_yale_hrl_kutum_oct2024": "kutum"}.get(f.stem, f.stem)
        for r in csv.DictReader(open(f, encoding="utf-8")):
            if r.get("kind", "burned") != "burned":
                continue
            c = shape(aois[r["event_id"]]).centroid
            ws = max(date.fromisoformat(r["window_start"]), PRODUCT_START)
            we = date.fromisoformat(r["window_end"])
            sites.append({"id": r["event_id"], "group": group, "lon": c.x, "lat": c.y, "start": ws, "end": we})
    return sites


def discs(sites: list[dict], shift_km: float = SHIFT_KM) -> list[dict]:
    """Each site, four copies moved shift_km north, south, east and west, and the site
    over the same calendar window one year later."""
    out = []
    for s in sites:
        base = {"site": s["id"], "group": s["group"]}
        out.append({**base, "kind": "site", "lon": s["lon"], "lat": s["lat"], "start": s["start"], "end": s["end"]})
        k = shift_km / (111.32 * math.cos(math.radians(s["lat"])))
        for name, dlon, dlat in [("n", 0, shift_km / 110.57), ("s", 0, -shift_km / 110.57), ("e", k, 0), ("w", -k, 0)]:
            out.append({**base, "kind": "shift_" + name, "lon": s["lon"] + dlon, "lat": s["lat"] + dlat,
                        "start": s["start"], "end": s["end"]})
        ps, pe = s["start"].replace(year=s["start"].year + 1), s["end"].replace(year=s["end"].year + 1)
        out.append({**base, "kind": "placebo", "lon": s["lon"], "lat": s["lat"], "start": ps, "end": pe})
    for d in out:
        # A stable key, not a list position: records.jsonl is appended to across runs, so a
        # position would point at another site once the events, their order or the
        # radius changed.
        d["n"] = f"{d['site']}/{d['kind']}"
    return out


def keyed(recs: list[dict], ds: list[dict]) -> list[dict]:
    """Records written before 19 Dec 2026 carry the disc's list position in ``ds``; give
    them the disc's key, so old and new records read the same way."""
    legacy = {i: d["n"] for i, d in enumerate(ds)}
    return [{**r, "disc": legacy.get(r["disc"])} if isinstance(r["disc"], int) else r for r in recs]


def guard_settings(event_files, radius_km: float, shift_km: float) -> None:
    """Refuse to add to a scan folder made with other events or another disc size, since its
    granules are already marked done and its records would be mixed with the new ones."""
    want = {"events": sorted(str(Path(f).name) for f in (event_files or ["default"])),
            "radius_km": radius_km, "shift_km": shift_km}
    path = LOCAL / "scan_settings.json"
    if path.exists():
        have = json.loads(path.read_text())
        if have != want:
            raise SystemExit(f"{LOCAL} holds a scan made with {have}; this run asks for {want}. "
                             "Use another folder, or move the old one away.")
    elif (LOCAL / "records.jsonl").exists() and (LOCAL / "records.jsonl").stat().st_size:
        print(f"note: {LOCAL} predates scan_settings.json; assuming it was made with {want}")
    path.write_text(json.dumps(want, indent=1))


def granule_header(sat, key, size):
    url = f"https://{BUCKETS[sat]}.s3.amazonaws.com/{key}"
    f = h5py.File(RangeFile(url, size), "r")
    a = f.attrs
    return {"bounds": a["geospatial_bounds"].decode(), "dn": a["day_night_data_flag"].decode(),
            "source": a["source"].decode()}


def process(sat, key, size, hdr, ds):
    base = f"https://{BUCKETS[sat]}.s3.amazonaws.com/"
    fire = h5py.File(io.BytesIO(get(base + key)), "r")["fire_mask"][:]
    gname = [s for s in hdr["source"].split(",") if s.strip().startswith("GITCO")][0].strip()
    m = re.search(r"_d(\d{8})_", gname)
    gd = datetime.strptime(m.group(1), "%Y%m%d").date()
    gkeys = [k for k in list_day(sat, GEO_PREFIX, gd) if k[0].endswith(gname)]
    if not gkeys:
        raise FileNotFoundError(gname)
    g = h5py.File(RangeFile(base + gkeys[0][0], gkeys[0][1], block=1 << 22), "r")["All_Data/VIIRS-IMG-GEO-TC_All"]
    lat, lon = g["Latitude"][:], g["Longitude"][:]
    lo = min(d["lon"] for d in ds) - 0.05; hi = max(d["lon"] for d in ds) + 0.05
    la = min(d["lat"] for d in ds) - 0.05; lb = max(d["lat"] for d in ds) + 0.05
    sel = (lon > lo) & (lon < hi) & (lat > la) & (lat < lb)
    plat, plon, pcls = lat[sel], lon[sel], fire[sel]
    recs = []
    for d in ds:
        dx = (plon - d["lon"]) * 111.32 * math.cos(math.radians(d["lat"]))
        dy = (plat - d["lat"]) * 110.57
        near = dx * dx + dy * dy <= RADIUS_KM ** 2
        if not near.any():
            continue
        counts = np.bincount(pcls[near].astype(int), minlength=10)[:10].tolist()
        recs.append({"disc": d["n"], "sat": sat, "granule": key.rsplit("/", 1)[1][:60], "dn": hdr["dn"],
                     "date": key.split("/")[1] + "-" + key.split("/")[2] + "-" + key.split("/")[3], "counts": counts})
    return recs


_DS: list[dict] = []


def examine(job):
    """Runs in a worker process (h5py serialises all reads within one process)."""
    sat, key, size, d, wide = job
    name = key.rsplit("/", 1)[1]
    try:
        hdr = granule_header(sat, key, size)
        poly = wkt.loads(hdr["bounds"])
        x0, _, x1, _ = poly.bounds
        if x1 - x0 > 90:  # crosses the date line; never Sudan
            return {"name": name, "covers": False}
        poly = poly.buffer(0.05)
        live = [x for x in _DS if x["start"] <= d <= x["end"]]
        hit = [x for x in live if poly.contains(Point(x["lon"], x["lat"]))]
        covers = bool(hit) or any(poly.contains(Point(x["lon"], x["lat"])) for x in _DS)
        recs = process(sat, key, size, hdr, hit) if hit else []
        return {"name": name, "covers": covers, "dn": hdr["dn"], "minute": start_minute(key),
                "matched": bool(hit), "records": recs}
    except Exception as e:  # counted and reported, per the pre-registration
        return {"name": name, "error": type(e).__name__}


def scan(event_files=None, aois_path=None, threads: int = 12):
    LOCAL.mkdir(parents=True, exist_ok=True)
    guard_settings(event_files, RADIUS_KM, SHIFT_KM)
    ds = discs(load_sites(event_files, aois_path), SHIFT_KM)
    days = sorted({d["start"] + timedelta(n) for d in ds for n in range((d["end"] - d["start"]).days + 1)})
    done_path, fail_path, rec_path = LOCAL / "granules_done.txt", LOCAL / "granules_failed.txt", LOCAL / "records.jsonl"
    done = set(done_path.read_text().split()) if done_path.exists() else set()
    lock = threading.Lock()
    rec_fh, done_fh, fail_fh = open(rec_path, "a"), open(done_path, "a"), open(fail_path, "a")
    stats = {"headers": 0, "matched": 0, "records": 0, "failed": 0}

    anchors: dict[tuple[str, str], list[datetime]] = {(sat, dn): [] for sat in BUCKETS for dn in ("day", "night")}
    all_pts = [Point(x["lon"], x["lat"]) for x in ds]
    hit_log = open(LOCAL / "hit_minutes.txt", "a")

    def predicted(sat, d):
        """Minutes of day d within MARGIN of a pass predicted from the latest anchor."""
        out = set()
        for t in anchors[(sat, "day")][-2:] + anchors[(sat, "night")][-2:]:
            n0 = (datetime.combine(d, datetime.min.time()) - t).total_seconds() / 60 / ORBIT_MIN
            for n in range(math.floor(n0) - 1, math.ceil(n0) + 16):
                p = t + timedelta(minutes=n * ORBIT_MIN)
                if p.date() == d:
                    out.add(p.hour * 60 + p.minute)
        return out

    def one_day(sat, d, wide, pool):
        keys = [(k, s) for k, s in list_day(sat, FIRE_PREFIX, d)
                if any(a <= start_minute(k) < b for a, b in WIDE)]
        pred = predicted(sat, d)
        if not wide:
            keys = [(k, s) for k, s in keys if any(abs(start_minute(k) - m) <= MARGIN for m in pred)]
        keys = [(k, s) for k, s in keys if k.rsplit("/", 1)[1] not in done]
        new_anchors = []
        for r in pool.map(examine, [(sat, k, s, d, wide) for k, s in keys]):
            with lock:
                if "error" in r:
                    stats["failed"] += 1
                    fail_fh.write(f"{r['name']}\t{r['error']}\n"); fail_fh.flush()
                    continue
                stats["headers"] += 1
                if r["covers"]:
                    m = r["minute"]
                    missed = (wide and not any(abs(m - q) <= MARGIN for q in pred)
                              and bool(anchors[(sat, r["dn"])]))
                    new_anchors.append((r["dn"], datetime.combine(d, datetime.min.time()) + timedelta(minutes=m)))
                    hit_log.write(f"{sat}\t{d}\t{m}\t{'wide' if wide else 'predicted'}"
                                  f"{chr(9) + 'wide-only' if missed else ''}\n"); hit_log.flush()
                if r.get("matched"):
                    stats["matched"] += 1
                    stats["records"] += len(r["records"])
                    for x in r["records"]:
                        rec_fh.write(json.dumps(x) + "\n")
                    rec_fh.flush()
                done_fh.write(r["name"] + "\n"); done_fh.flush()
        for dn in ("day", "night"):
            got = [t for x, t in new_anchors if x == dn]
            if got:
                anchors[(sat, dn)].append(max(got))
        print(f"{sat} {d} {'wide' if wide else 'pred'} headers={stats['headers']} matched={stats['matched']} "
              f"records={stats['records']} failed={stats['failed']}", flush=True)

    # Days run in order per satellite (each day's anchor feeds the next); the two
    # satellites and the granules within a day run in parallel threads.
    global _DS
    _DS = ds
    pool = ProcessPoolExecutor(threads, mp_context=multiprocessing.get_context("fork"))
    list(pool.map(abs, range(threads * 2)))  # start the workers before any thread exists

    def run_sat(sat):
        prev = None
        for i, d in enumerate(days):
            wide = (prev is None or (d - prev).days > 1 or i % CHECK_EVERY == 0
                    or not anchors[(sat, "day")] or not anchors[(sat, "night")])
            one_day(sat, d, wide, pool)
            prev = d

    with ThreadPoolExecutor(len(BUCKETS)) as ex:
        list(ex.map(run_sat, BUCKETS))
    pool.shutdown()


def look(counts: list[int]) -> str:
    """One overpass's neighbourhood: 'fire', 'clear', 'cloudy' or 'unusable'."""
    if sum(counts[7:10]):
        return "fire"
    if sum(counts[5:10]):
        return "clear"
    if sum(counts) and counts[4] == sum(counts):
        return "cloudy"
    return "unusable"


def fisher_one_sided(a, b, c, d):
    """P(X >= a) for the 2x2 table [[a, b], [c, d]] with fixed margins (hypergeometric)."""
    n1, n2, k = a + b, c + d, a + c
    tot = math.comb(n1 + n2, k)
    return sum(math.comb(n1, x) * math.comb(n2, k - x) for x in range(a, min(n1, k) + 1)) / tot


def cross_with_source(flagged: dict, source: dict) -> dict:
    """Pool this run's flags against the source's own thermal check, site by site.

    `flagged` and `source` map a site id to True or False. Returns counts for the four
    cells, keyed (source found a detection, this run flagged), over sites in both."""
    cells = {(a, b): 0 for a in (True, False) for b in (True, False)}
    for site in flagged.keys() & source.keys():
        cells[(source[site], flagged[site])] += 1
    return cells


def read_source_thermal(path) -> dict:
    """A CSV with columns event_id and thermal (1 if the source's own fire check found a
    detection at the site, else 0)."""
    with open(path) as handle:
        return {r["event_id"]: r["thermal"].strip() in ("1", "true", "yes") for r in csv.DictReader(handle)}


def still_failed(fail_text: str, done: set[str]) -> set[str]:
    """Granules that failed and were never read later. The failure file is appended to on
    every run, so a granule that failed once and was read on a rerun is not a failure."""
    return {line.split("\t")[0] for line in fail_text.splitlines() if line.strip()} - done


# --- flag counts from the fire pixels NOAA lists (steps "fires" and "totals") -------------

HEADER_BYTES = "bytes=14000-26000"  # the outline sits here in v1r2 files; else read the file
AREA_MARGIN_DEG = 0.1


def area_box(ds: list[dict], margin: float = AREA_MARGIN_DEG) -> list[float]:
    """West, south, east, north around every disc, with a margin wider than any radius used."""
    lons, lats = [d["lon"] for d in ds], [d["lat"] for d in ds]
    return [min(lons) - margin, min(lats) - margin, max(lons) + margin, max(lats) + margin]


def outline_touches(raw: bytes, box) -> bool | None:
    """Whether the granule outline printed in the file's header overlaps ``box``. None if
    these bytes hold no outline. An outline wider than 90 degrees crosses the date line."""
    m = re.search(rb"POLYGON\(\((.*?)\)\)", raw)
    if not m:
        return None
    pts = [tuple(map(float, p.split())) for p in m.group(1).decode().split(",")]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    if max(xs) - min(xs) > 90:
        return False
    return min(xs) <= box[2] and max(xs) >= box[0] and min(ys) <= box[3] and max(ys) >= box[1]


def listed_fires(raw: bytes, box) -> list[list[float]]:
    """[lat, lon, class] of every fire pixel the file lists inside ``box``."""
    f = h5py.File(io.BytesIO(raw), "r")
    if "FP_Latitude" not in f:
        return []
    lat, lon, cls = f["FP_Latitude"][:], f["FP_Longitude"][:], f["FP_FireMask"][:]
    keep = (lon >= box[0]) & (lon <= box[2]) & (lat >= box[1]) & (lat <= box[3])
    return [[float(a), float(b), int(c)] for a, b, c in zip(lat[keep], lon[keep], cls[keep])]


def fires(event_files=None, aois_path=None, threads: int = 24):
    LOCAL.mkdir(parents=True, exist_ok=True)
    guard_settings(event_files, RADIUS_KM, SHIFT_KM)
    ds = discs(load_sites(event_files, aois_path), SHIFT_KM)
    box = area_box(ds)
    days = sorted({d["start"] + timedelta(n) for d in ds for n in range((d["end"] - d["start"]).days + 1)})
    path = LOCAL / "fires.jsonl"
    # One line per satellite and day; a day with a failed granule is read again next time.
    saved = {}
    if path.exists():
        for line in path.read_text().splitlines():
            r = json.loads(line)
            if not r["failed"]:
                saved[(r["sat"], r["day"])] = r

    def one(sat, key):
        url = f"https://{BUCKETS[sat]}.s3.amazonaws.com/{key}"
        name = key.rsplit("/", 1)[1]
        try:
            raw = None
            touches = outline_touches(get(url, HEADER_BYTES), box)
            if touches is None:
                raw = get(url)
                touches = outline_touches(raw, box)
            if touches is None:
                raise ValueError("no outline in the file")
            if not touches:
                return name, start_minute(key), None, None
            return name, start_minute(key), listed_fires(raw or get(url), box), None
        except Exception as e:  # counted and reported, per the pre-registration
            return name, start_minute(key), None, type(e).__name__

    epoch = days[0]
    with ThreadPoolExecutor(threads) as pool:
        for sat in BUCKETS:
            passes: list[float] = []  # minutes since epoch of granules that covered the area
            for i, d in enumerate(days):
                base = (d - epoch).days * 1440
                if (sat, d.isoformat()) not in saved:
                    keys = [k for k, _ in list_day(sat, FIRE_PREFIX, d)
                            if any(a <= start_minute(k) < b for a, b in WIDE)]
                    # As in scan: two days in 16, and the first day of each run, are read wide.
                    if i % CHECK_EVERY >= 2 and (d - days[i - 1]).days == 1 and passes:
                        near = lambda m: any(abs((base + m - p + ORBIT_MIN / 2) % ORBIT_MIN - ORBIT_MIN / 2) <= MARGIN
                                             for p in passes[-60:])
                        keys = [k for k in keys if near(start_minute(k))]
                    got = list(pool.map(lambda k: one(sat, k), keys))
                    saved[(sat, d.isoformat())] = {
                        "sat": sat, "day": d.isoformat(), "read": len(got),
                        "minutes": [m for _, m, f, _ in got if f is not None],
                        "files": sorted(n for n, _, f, _ in got if f is not None),
                        "fires": [[n, *p] for n, _, f, _ in got for p in (f or [])],
                        "failed": [f"{n}: {e}" for n, _, _, e in got if e]}
                    path.write_text("".join(json.dumps(r) + "\n" for r in saved.values()))
                r = saved[(sat, d.isoformat())]
                passes += [base + m for m in r["minutes"]]
                print(f"{sat} {d}: headers {r['read']}, over the area {len(r['minutes'])}, "
                      f"failed {len(r['failed'])}", flush=True)


def flagged_places(ds: list[dict], days: list[dict], radius_km: float, min_class: int = 7) -> dict[str, bool]:
    """{disc key: whether any listed fire pixel of at least ``min_class`` lies within
    ``radius_km`` of it on a day in its window}."""
    out = {}
    for d in ds:
        kx, ky = 111.32 * math.cos(math.radians(d["lat"])), 110.57
        out[d["n"]] = any(
            cls >= min_class and ((lon - d["lon"]) * kx) ** 2 + ((lat - d["lat"]) * ky) ** 2 <= radius_km ** 2
            for r in days if d["start"].isoformat() <= r["day"] <= d["end"].isoformat()
            for _, lat, lon, cls in r["fires"])
    return out


def file_rows(days: list[dict]) -> list[dict]:
    """One row per satellite and day: files over the area and the SHA-256 of
    their sorted names, one name to a line."""
    return [{"satellite": r["sat"], "day": r["day"], "files_over_area": len(r["files"]),
             "names_sha256": hashlib.sha256("".join(f"{n}\n" for n in sorted(r["files"])).encode()).hexdigest()}
            for r in sorted(days, key=lambda r: (r["sat"], r["day"]))]


def files(write=None):
    days = [json.loads(line) for line in (LOCAL / "fires.jsonl").read_text().splitlines()]
    if any("files" not in r for r in days):
        raise SystemExit("fires.jsonl was made before file names were kept; run 'fires' into a new folder")
    rows = file_rows(days)
    print(f"{len(rows)} satellite-days, {sum(r['files_over_area'] for r in rows)} files over the area")
    if write:
        Path(write).mkdir(parents=True, exist_ok=True)
        with open(Path(write) / "files_read.csv", "w", newline="", encoding="utf-8") as handle:
            out = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
            out.writeheader()
            out.writerows(rows)


KINDS = {"site": "burned", "shift": "shifted 5 km", "placebo": "same weeks a year later"}


def totals_rows(ds: list[dict], any_flag: dict[str, bool], strong_flag: dict[str, bool]) -> list[dict]:
    """Counts per area and kind of place. Groups of fewer than five places are left out."""
    rows = []
    for group in dict.fromkeys(d["group"] for d in ds):
        for kind, label in KINDS.items():
            sel = [d["n"] for d in ds if d["group"] == group and d["kind"].startswith(kind)]
            if len(sel) >= 5:
                rows.append({"area": group.replace("_", " ").title(), "kind": label, "places": len(sel),
                             "flagged": sum(any_flag[n] for n in sel),
                             "flagged_nominal_or_high": sum(strong_flag[n] for n in sel)})
    return rows


def totals(event_files=None, aois_path=None, source_thermal=None, write=None):
    ds = discs(load_sites(event_files, aois_path), SHIFT_KM)
    days = [json.loads(line) for line in (LOCAL / "fires.jsonl").read_text().splitlines()]
    have = {(r["sat"], r["day"]) for r in days}
    need = {(sat, (d["start"] + timedelta(n)).isoformat()) for sat in BUCKETS for d in ds
            for n in range((d["end"] - d["start"]).days + 1)}
    failed = sum(len(r["failed"]) for r in days)
    if need - have or failed:
        raise SystemExit(f"{len(need - have)} satellite-days missing and {failed} granules failed; run 'fires' again")
    flag = flagged_places(ds, days, RADIUS_KM)
    rows = totals_rows(ds, flag, flagged_places(ds, days, RADIUS_KM, 8))
    tables = [("totals.csv", rows)]
    if source_thermal:
        cells = cross_with_source({d["site"]: flag[d["n"]] for d in ds if d["kind"] == "site"},
                                  read_source_thermal(source_thermal))
        tables.append(("against_source_check.csv", [
            {"source_found_a_fire": "yes" if s else "no", "this_run_flagged": "yes" if m else "no",
             "villages": n if n == 0 or n >= 5 else "fewer than 5"} for (s, m), n in cells.items()]))
    for name, table in tables:
        print(name)
        for row in table:
            print("  " + ", ".join(f"{k} {v}" for k, v in row.items()))
        if write:
            Path(write).mkdir(parents=True, exist_ok=True)
            with open(Path(write) / name, "w", newline="", encoding="utf-8") as handle:
                out = csv.DictWriter(handle, fieldnames=list(table[0]), lineterminator="\n")
                out.writeheader()
                out.writerows(table)


def summary(event_files=None, aois_path=None, source_thermal=None):
    ds = discs(load_sites(event_files, aois_path), SHIFT_KM)
    recs = keyed([json.loads(l) for l in open(LOCAL / "records.jsonl")], ds)
    by = {}
    for r in recs:
        by.setdefault(r["disc"], []).append(r["counts"])
    fail_path, done_path = LOCAL / "granules_failed.txt", LOCAL / "granules_done.txt"
    done = set(done_path.read_text().split()) if done_path.exists() else set()
    failed = len(still_failed(fail_path.read_text(), done)) if fail_path.exists() else 0
    print(f"granules that failed after retries: {failed}")
    out = {}
    for group in dict.fromkeys(d["group"] for d in ds):
        for kind in ["site", "shift", "placebo"]:
            sel = [d for d in ds if d["group"] == group and d["kind"].startswith(kind)]
            seen = [d for d in sel if d["n"] in by]
            prim = [d for d in seen if any(look(c) == "fire" for c in by[d["n"]])]
            sec = [d for d in seen if any(sum(c[8:10]) > 0 for c in by[d["n"]])]
            clear = sorted(sum(1 for c in by[d["n"]] if look(c) in ("fire", "clear")) for d in seen)
            cloudy = sorted(sum(1 for c in by[d["n"]] if look(c) == "cloudy") for d in seen)
            out[(group, kind)] = (len(seen), len(prim))
            if len(seen) < 5:
                print(f"{group} {kind}: fewer than 5 discs seen, withheld")
                continue
            med = lambda v: f"{statistics.median(v):g}"
            print(f"{group} {kind}: discs {len(sel)}, seen {len(seen)}; with a fire flag (7-9) {len(prim)} "
                  f"({len(prim) / len(seen):.0%}), nominal or high (8-9) {len(sec)} ({len(sec) / len(seen):.0%}); "
                  f"clear looks median {med(clear)} (range {clear[0]} to {clear[-1]}), "
                  f"cloudy looks median {med(cloudy)} (range {cloudy[0]} to {cloudy[-1]})")
        (n1, f1), (n2, f2) = out[(group, "site")], out[(group, "shift")]
        if n1 >= 5 and n2 >= 5:
            p = fisher_one_sided(f1, n1 - f1, f2, n2 - f2)
            print(f"{group} test, burned vs shifted discs, one-sided Fisher exact: p = {p:.3f}")
    if source_thermal:
        # If the source used fire satellites to find or date its sites, the hit rate
        # above is not independent of the product: compare site by site and report
        # only the pooled table (sudan_radar/docs/fire_flags.md, 17 Dec).
        flagged = {d["site"]: any(look(c) == "fire" for c in by[d["n"]])
                   for d in ds if d["kind"] == "site" and d["n"] in by}  # a site never seen is not a miss
        cells = cross_with_source(flagged, read_source_thermal(source_thermal))
        total = sum(cells.values())
        print(f"against the source's own thermal check, pooled over {total} sites:")
        for (src, mine), n in cells.items():
            label = ("source found a detection" if src else "source found none") + ", " + \
                    ("this run flagged" if mine else "this run did not")
            print(f"  {label}: {n if n == 0 or n >= 5 else 'fewer than 5, withheld'}")
        if cells[(True, True)] + cells[(True, False)]:
            print("  the source used thermal data, so the hit rate above is an upper bound for burnings in general")


def main(argv=None):
    import argparse
    global LOCAL, RADIUS_KM, SHIFT_KM
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["scan", "summary", "fires", "totals", "files"])
    ap.add_argument("--events", nargs="+", help="events CSVs (default: the two Yale HRL sets)")
    ap.add_argument("--aois", help="footprints GeoJSON under a local/ folder (default: local/aois.geojson)")
    ap.add_argument("--out", help="output folder under a local/ folder (default: local/fire)")
    ap.add_argument("--radius-km", type=float, default=RADIUS_KM)
    ap.add_argument("--shift-km", type=float, default=SHIFT_KM)
    ap.add_argument("--processes", type=int, default=12)
    ap.add_argument("--source-thermal", help="CSV (event_id, thermal) of the source's own fire check per site, "
                                             "under a local/ folder; adds the independence table to the summary")
    ap.add_argument("--write", help="folder for the CSVs of steps 'totals' and 'files', e.g. sudan_radar/results/fire")
    a = ap.parse_args(argv)
    if a.out:
        out = Path(a.out)
        if "local" not in out.resolve().parts:
            raise SystemExit("--out must be under a local/ folder, which git ignores")
        LOCAL = out
    RADIUS_KM, SHIFT_KM = a.radius_km, a.shift_km
    if a.step == "scan":
        scan(a.events, a.aois, a.processes)
    elif a.step == "fires":
        fires(a.events, a.aois)
    elif a.step == "files":
        files(a.write)
    elif a.step == "totals":
        totals(a.events, a.aois, a.source_thermal, a.write)
    else:
        summary(a.events, a.aois, a.source_thermal)


if __name__ == "__main__":
    main()
