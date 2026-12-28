# Photo geolocation: what exists, and where a new tool adds something (16 Dec 2026)

Question: could we build a tool that estimates where a photo was taken from
public street and map data, as GeoGuessr players and verification groups do? This note
surveys what exists before anything is built.

## What exists

**Image-to-coordinates models (the photo goes in, a guess comes out).**

| System | Open? | Accuracy on Im2GPS3k (share within 1 / 25 / 200 / 750 km) | Notes |
|---|---|---|---|
| PIGEOTTO (Stanford, CVPR 2024) | code only; authors withheld weights | 11.3 / 36.7 / 53.8 / 72.4 | PIGEON, the street-view variant, also unreleased. Authors flag military and privacy misuse. [paper](https://arxiv.org/html/2307.05845v6) |
| GeoCLIP (UCF, NeurIPS 2023) | yes, MIT; heads on PyPI, backbone is OpenAI CLIP ViT-L/14 | 14.1 / 34.5 / 50.7 / 69.7 | [paper](https://arxiv.org/pdf/2309.16020) |
| StreetCLIP (2023) | yes, CC BY-NC 4.0, Hugging Face | — / 22.4 / 37.4 / 61.3 (zero-shot) | card: geolocating private images is out of scope; trained on street-level images biased to Western countries, no India or China. [model card](https://huggingface.co/geolocal/StreetCLIP) |
| General vision-language models (GPT-4.1, o3, Gemini, Qwen, LLaMA) | mixed | best ~41% at city level averaged over sets; ~61% within 1 km on social-media-style photos | [Assessing the Geolocation Capabilities ... of Generative VLMs](https://arxiv.org/html/2508.19967v1) |
| GeoSpy (Graylark) | commercial, closed | not published | public access closed in January 2025 after 404 Media asked the company for comment; the maker says it was built for government and law enforcement, and an EFF technologist warned of wrongful arrests. [heise](https://heise.de/-10252293), [Malwarebytes](https://www.malwarebytes.com/blog/news/2025/01/ai-tool-geospy-analyzes-images-and-identifies-locations-in-seconds) |

At 1 km, the scale that matters for verifying a strike or a burning, the best open
models are right about one time in seven on these benchmarks. They are good at the
country and region, which is useful for choosing where to search, and weak at the
street, where the verification question is.

**Clue search over map data (an analyst names features, the map is searched).**

- Bellingcat's [OpenStreetMap search tool](https://bellingcat.com/resources/how-tos/2023/05/08/finding-geolocation-leads-with-bellingcats-openstreetmap-search-tool):
  pick features (presets or any OSM tag), a maximum distance between them (default
  100 m, at most 500 m) and an area; it returns up to 100 matches. Self-hosting needs a full OSM
  planet import (about 700 GB). Worked examples in the guide: 15 results for a Brussels
  intersection, 100 (the cap) for a Xinjiang wind farm. [code](https://www.github.com/bellingcat/osm-search)
- Overpass turbo: the raw query language behind such searches; powerful, hard to write.
- Deutsche Welle's SPOT ([paper](https://arxiv.org/html/2506.13188v1)): a fine-tuned
  LLaMA 3 turns a typed scene description into an OSM query. Evaluated on how well it
  parses 195 queries gathered from DW journalists, fact-checkers and verification
  staff; the authors leave end-to-end evaluation with users to future work.

## The gap

Nobody publishes how often a clue search actually narrows a city to a handful of
places. Bellingcat's guide shows two examples; SPOT measures the parser, not the
search. Whether three correctly named clues leave 3 candidates or 300 decides whether
the method is worth an analyst's afternoon, and it should differ a lot between a city
that is mapped in detail (Kyiv) and one that is not (El Fasher). That fits this
repository's question exactly: does a free data source show what people assume it
shows, and where does it fail?

## What was built (geolocate/)

1. A clue search over Overture Maps (places from Meta and Microsoft sources, OSM roads,
   rail, water, land use and infrastructure), read straight from Overture's open S3
   bucket by bounding box, no account and no planet import. It returns every candidate
   site and their count.
2. An evaluation against footage that the Centre for Information Resilience and
   Bellingcat already geolocated in Ukraine, plus the same measure on random cells in
   Khartoum, El Fasher, Nyala and Gaza City, where no event table was at hand.

The image-model step (17 Dec 2026, after Hugging Face was allowed): see
`geolocate/results/README.md`, section 5.

## Use and misuse

Image geolocation is dual use. The same capability that places footage of a strike
places a private person's holiday photo; GeoSpy's public version was closed after
press reporting on that risk, and PIGEON's authors withheld weights. The tool here is a clue search an analyst
drives by hand, published with its capabilities stated plainly in its README, with no
person or face matching and no bulk processing of other people's photos.


Citations re-read on 17 Dec 2026 (validation pass, see RETRO.md): PIGEOTTO, GeoCLIP,
StreetCLIP and the VLM figures match their sources; the GeoSpy, Bellingcat distance and
SPOT lines were corrected to say only what the sources say.
