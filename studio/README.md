# studio: draft videos, threads and newsletter sections from findings

studio turns a finding that has been merged into the repository into draft content: a
vertical reel (a short phone video, 1080 x 1920, voiced, with captions), a short thread
and a newsletter section. It runs on free, open tools on any machine with Python and
ffmpeg (a free video tool), and it never posts anything. Drafts land in
`posts/drafts/auto/`, and each public post still needs the author's yes on the full text.

```
pip install -e ./common -e "./studio[voice,test]"
studio fetch-voice                      # once: the open Kokoro voice, about 330 MB
studio list                             # every finding with its label
studio draft EDITORIAL.md#A --reel      # drafts plus reel.mp4 for one finding
studio new --since origin/main~1 --reel # drafts for findings added or changed since a commit
```

## What it does

1. **Reads findings** (`findings.py`). Any markdown heading of the form `### A. Title (confirmed)`
   in `EDITORIAL.md` or a `FINDINGS.md` is a finding. Each bullet or paragraph under it keeps
   its own label, so a reel can carry confirmed lines and leave unverified ones out.
2. **Writes a script from the finding's own sentences** (`script.py`). Hook first, then the
   sentences with figures, four at most. It drops unverified sentences, file paths, notes to
   the author and any sentence on a topic the author has ruled out (the list is in `ground.py`). No sentence is invented.
3. **Checks every line against the finding** (`ground.py`). Each number and number word in a
   draft must appear in the finding. Coordinate pairs and ruled-out topics are refused. A
   draft that fails is not written.
4. **Draws the cards** (`frames.py`): the key figure large, counting up when it is a number,
   the sentence under it, the label as a coloured badge and the repository at the bottom. Text
   stays out of the top and bottom strips that the apps cover with their own buttons.
5. **Voices it** (`voice.py`) with Kokoro-82M, an open text-to-speech model (Apache-2.0
   licence) that runs on the computer's main processor (CPU) through kokoro-onnx. A
   35-second reel takes about half a minute on four cores. A small pronunciation table
   fixes names the model misreads (Sentinel-1B, UCDP, ESA).
6. **Joins it** (`reel.py`) with ffmpeg: H.264 video and AAC audio (standard formats), 30
   frames a second, loudness set for phones. It also writes `captions.srt` (the subtitle
   file) and a `manifest.json` that records the finding, its digest (a fingerprint of the
   text), the commit and `"published": false`.
7. **Optionally rewords** the lines with a language model (`llm.py`, `--rewrite`, off by
   default). Every rewritten line goes back through the same check; a line that adds anything
   keeps the template wording. It uses the Anthropic API (an API is a way for programs to call a service) with server-side fallbacks enabled,
   and the model is set by `STUDIO_MODEL`.

Every draft file passes `posts/check_claims.py` (labels and footnotes) and
`tools/check_real_data.py`. CI (the automatic checks run on every change) runs both on
`posts/drafts/`, including `auto/`.

The `studio` workflow runs the same steps in GitHub Actions when a findings file changes on
main, and keeps the result as a downloadable artifact for 30 days. It only reads the
repository; it cannot post or schedule.

## Tools compared, prices checked 17 December 2026

The tools used here cost nothing to run. The table shows what else exists, so that any
paid step is a choice and not a default.

| Job | Used here (free) | Paid option | Price on the vendor's page | Notes |
|---|---|---|---|---|
| Voice | Kokoro-82M, open, runs locally | ElevenLabs API | Flash/Turbo $0.04 and v2/v3 $0.08 per 1,000 characters; Starter plan $6 a month | A 35-second reel is about 500 characters, so 2 to 4 cents a reel. Needs an account. |
| Voice | | OpenAI gpt-4o-mini-tts | $0.60 per million text tokens in, $12 per million audio tokens out | The page gives no per-minute figure. Needs an account. |
| Cards and motion | matplotlib + ffmpeg | Remotion (React video) | Free for individuals and companies of up to 3 people; company licences from $25 a seat a month | Worth it later for animated maps; not needed for cards. |
| Rewording | template, no model | Claude API | Opus 5.5 $4 / $20, Haiku 5.5 $0.10 / $0.50 per million tokens in / out | Roughly a few cents a draft on Opus at low effort, a fraction of a cent on Haiku. Needs an API key. |
| Scheduling reels | none: drafts only | Buffer | Free: 3 channels, 10 queued posts each. Essentials $6 a channel a month ($5 yearly) | Has an API; the page does not say whether it can create drafts. |
| Scheduling text | none: drafts only | Typefully | Free 10 posts a month; Creator $99 a year | X, LinkedIn, Threads, Bluesky, Mastodon. No Instagram, TikTok or YouTube, so not for reels. |
| Newsletter | `newsletter.md` to paste | Substack | Free | No official API for creating posts, so a person pastes the section in. |

What publishing a reel would take, from each platform's developer pages:

- **Instagram**: the Graph API publishes reels for professional accounts through a registered Meta
  app, with a daily cap on posts made through the API.
- **TikTok**: until an app passes TikTok's audit, posts made through its API are private to the
  account. It can instead upload a draft that the owner finishes in the TikTok app.
- **YouTube Shorts**: an upload through the YouTube Data API, with a Google Cloud project.

None of these is set up, and none will be without the owner's say.

## Why no generated footage

Image and video generators make pictures of things that did not happen. For reporting on real
harm, that breaks the repository's first rule: everything comes from real public data.
The visuals here are text and figures from the finding itself. The next step is charts and
maps drawn from the ledgers' own tables (counts per country and quarter), never imagery of a
place or a person.

## Tests

```
cd studio && python -m pytest -q
```

They run on the repository's real findings and on short inline strings. A reel renders with a
silent voice when the Kokoro model is not installed.
