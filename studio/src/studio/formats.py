"""Write a script out as draft files: the reel script, a thread and a newsletter section.

Every paragraph that states a figure carries its label and a footnote back to the
finding, so posts/check_claims.py passes on every file. Drafts carry a header that says
they are unpublished; nothing here posts anywhere.
"""

from __future__ import annotations

import textwrap

from .script import Script

HEADER = ("<!-- Draft written by studio from {ref} (commit {commit}). Not published. "
          "Each public post needs the author's yes on the full text. -->")
THREAD_LIMIT = 280


def _footnote(script: Script) -> str:
    finding = script.finding
    return (f"[^src]: Finding {finding.key}, \"{script.title}\", in {finding.path}: "
            f"{script.source_url}")


def _labelled(text: str, label: str) -> str:
    return f"{text} [{label}][^src]"


def script_markdown(script: Script, durations: list[float] | None = None) -> str:
    lines = [HEADER.format(ref=script.finding.ref, commit=script.commit or "working tree"), "",
             f"# Reel script: {script.title}", "",
             "<!-- not a claim --> One card per paragraph, read aloud as written. The "
             "status line closes the reel.", ""]
    for index, beat in enumerate(script.beats):
        timing = f" <!-- card {index + 2}, {durations[index + 1]:.1f} s -->" if durations else ""
        lines += [_labelled(beat.text, beat.label) + timing, ""]
    lines += [f"{script.closing} [{script.label}][^src]", ""]
    if script.notes:
        lines += ["## Not yet confirmed, left out of the reel", ""]
        lines += [f"{note} [unverified]" for note in script.notes] + [""]
    lines += [_footnote(script), ""]
    return "\n".join(lines)


def thread_posts(script: Script, limit: int = THREAD_LIMIT) -> list[str]:
    """Short posts: the title, one per beat (joined while they fit), then the source."""
    posts = [script.title if len(script.title) <= limit else textwrap.shorten(script.title, limit)]
    current = ""
    for beat in script.beats:
        text = beat.text
        if current and len(current) + 1 + len(text) <= limit:
            current += " " + text
        else:
            if current:
                posts.append(current)
            current = text if len(text) <= limit else textwrap.shorten(text, limit)
    if current:
        posts.append(current)
    posts.append(f"Status: {script.label}. Data, code and method: {script.source_url}")
    return posts


def thread_markdown(script: Script) -> str:
    posts = thread_posts(script)
    lines = [HEADER.format(ref=script.finding.ref, commit=script.commit or "working tree"), "",
             f"# Thread draft: {script.title}", "",
             "<!-- not a claim --> One paragraph per post. The labels and footnote mark are "
             "for review and come off before posting.", ""]
    for index, post in enumerate(posts):
        last = index == len(posts) - 1
        lines += [post if index == 0 or last else _labelled(post, script.label), ""]
    lines += [_footnote(script), ""]
    return "\n".join(lines)


def newsletter_markdown(script: Script) -> str:
    lines = [HEADER.format(ref=script.finding.ref, commit=script.commit or "working tree"), "",
             f"## {script.title}", ""]
    body = " ".join(b.text for b in script.beats)
    lines += [_labelled(body, script.label), ""]
    if script.notes:
        lines += ["Not yet confirmed: " + " ".join(script.notes) + " [unverified]", ""]
    lines += ["<!-- not a claim --> The code, data and method are public in the repository "
              "linked below.", "", _footnote(script), ""]
    return "\n".join(lines)
