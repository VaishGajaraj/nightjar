"""Listing public AWS Open Data buckets, with no account and no AWS libraries.

Many open climate records live in such buckets (NOAA's climate data records, GHCN,
NSF NCAR's ERA5). Listing uses the public ListObjectsV2 call over HTTPS.
"""

from __future__ import annotations

import urllib.parse
import xml.etree.ElementTree as ET

from .http import fetch

_NS = {"s3": "http://s3.amazonaws.com/doc/2006-03-01/"}


def bucket_url(bucket: str) -> str:
    return f"https://{bucket}.s3.amazonaws.com"


def object_url(bucket: str, key: str) -> str:
    return f"{bucket_url(bucket)}/{urllib.parse.quote(key)}"


def parse_listing(xml_bytes: bytes) -> tuple[list[dict], list[str], str | None]:
    """Objects, common prefixes and the continuation token of one listing page. The etag is
    the bucket's own fingerprint of a file: its MD5, unless it holds a "-" (sent in parts)."""

    root = ET.fromstring(xml_bytes)
    objects = [{"key": node.findtext("s3:Key", namespaces=_NS),
                "size": int(node.findtext("s3:Size", default="0", namespaces=_NS)),
                "etag": node.findtext("s3:ETag", default="", namespaces=_NS).strip('"')}
               for node in root.findall("s3:Contents", _NS)]
    prefixes = [node.findtext("s3:Prefix", namespaces=_NS) for node in root.findall("s3:CommonPrefixes", _NS)]
    truncated = root.findtext("s3:IsTruncated", default="false", namespaces=_NS) == "true"
    token = root.findtext("s3:NextContinuationToken", namespaces=_NS) if truncated else None
    return objects, prefixes, token


def list_objects(bucket: str, prefix: str = "", *, delimiter: str | None = None, fetcher=fetch) -> tuple[list[dict], list[str]]:
    """Every object (key and size) under a prefix, following continuation tokens."""

    objects, prefixes, token = [], [], None
    while True:
        query = {"list-type": "2", "prefix": prefix}
        if delimiter:
            query["delimiter"] = delimiter
        if token:
            query["continuation-token"] = token
        page = fetcher(f"{bucket_url(bucket)}/?{urllib.parse.urlencode(query)}")
        found, common, token = parse_listing(page)
        objects += found
        prefixes += common
        if not token:
            return objects, prefixes
