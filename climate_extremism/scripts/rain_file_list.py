"""List every daily rainfall file part 1 reads, with its size and the bucket's fingerprint.

    python scripts/rain_file_list.py             # a few minutes; no rainfall is downloaded

Writes results/rain_files.csv (one line per record and year: files, bytes and a checksum of
the year's list) and results/rain_files_list.csv.gz (one line per file). The fingerprint is
the ETag that NOAA's bucket gives. For a file sent in one piece it is the file's MD5; one
sent in parts has a "-" in it, and its ETag is not an MD5. Nothing here proves that the
bucket held the same bytes when the study first ran. The file count and the total size can be
compared with results/provenance.json, which that run wrote.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import io
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from climex import cli, rain, study
from hcommon import ledger_io


def year_line(product: str, year: int, files: list[dict]) -> dict:
    """Totals for one year, and the SHA-256 of its "name size etag" lines in name order."""

    lines = sorted(f"{f['key']} {f['size']} {f['etag']}\n" for f in files)
    return {"record": product, "year": year, "files": len(files), "bytes": sum(f["size"] for f in files),
            "etag_is_md5": sum("-" not in f["etag"] for f in files),
            "list_sha256": hashlib.sha256("".join(lines).encode()).hexdigest()}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=cli.RESULTS)
    a = ap.parse_args()
    jobs = [(p, y) for p in rain.PRODUCTS for y in range(study.FIRST_YEAR, study.LAST_YEAR + 1)]
    with ThreadPoolExecutor(6) as pool:
        found = list(pool.map(lambda job: list(rain.day_keys(*job).values()), jobs))
    rows = [year_line(p, y, files) for (p, y), files in zip(jobs, found)]
    ledger_io.write_table(rows, a.out / "rain_files.csv", list(rows[0]))
    text = io.StringIO()
    writer = csv.writer(text, lineterminator="\n")
    writer.writerow(["record", "key", "bytes", "etag"])
    for (product, _), files in zip(jobs, found):
        writer.writerows([product, f["key"], f["size"], f["etag"]] for f in sorted(files, key=lambda f: f["key"]))
    (a.out / "rain_files_list.csv.gz").write_bytes(gzip.compress(text.getvalue().encode(), 9, mtime=0))
    for product in rain.PRODUCTS:
        mine = [r for r in rows if r["record"] == product]
        print(product, sum(r["files"] for r in mine), "files,", sum(r["bytes"] for r in mine), "bytes,",
              sum(r["etag_is_md5"] for r in mine), "with an MD5")


if __name__ == "__main__":
    main()
