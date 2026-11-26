# Profile sources and regeneration

Verified snapshot: **2026-11-26**. GitHub account: `Chowhound2341`, profile alias: `whisky` (chosen by the owner; separate from GitHub account metadata). The profile API has no biography or homepage, so the introductory copy describes the visible repositories rather than inventing a job title, employer or expertise claim.

## Selection and attribution

Only **two public code repositories** existed at selection time. The profile repository itself is excluded from all project metrics. The 2×2 grid therefore contains **two repositories and two explicitly labelled feature views**, not four independent flagship projects.

| Repository | GitHub primary language | Stars | GitHub releases | License | Provenance |
| --- | --- | ---: | ---: | --- | --- |
| mailfree | JavaScript | 0 | 0 | Apache-2.0 | GitHub marks it non-fork; its README identifies the upstream Freemail project |
| grok2api | Python | 0 | 0 | MIT | GitHub fork of TQZHR/grok2api |

API metadata and counters: [profile-data.json](profile-data.json). The hero shows 02 selected public code repositories, 02 distinct GitHub primary languages, 00 stars across those two repositories and 04 account followers. These are dated snapshots, not live counters. Neither repository has a published GitHub Release; package or README version numbers are not described as releases.

### Immutable code evidence

- [mailfree README](https://github.com/Chowhound2341/mailfree/blob/093fbad8d6655ff563074ed365194fb223b7aacc/README.md): temporary inboxes; Cloudflare Workers, D1 and R2; receive, send and forwarding; Freemail upstream attribution.
- [mailfree sender](https://github.com/Chowhound2341/mailfree/blob/093fbad8d6655ff563074ed365194fb223b7aacc/src/email/sender.js) and [forwarder](https://github.com/Chowhound2341/mailfree/blob/093fbad8d6655ff563074ed365194fb223b7aacc/src/email/forwarder.js): mail dispatch feature card.
- [grok2api pyproject.toml](https://github.com/Chowhound2341/grok2api/blob/d9338d420e944fb48dff5a8ce93050a4ebde6dec/pyproject.toml): Python and FastAPI.
- [grok2api TypeScript entry](https://github.com/Chowhound2341/grok2api/blob/d9338d420e944fb48dff5a8ce93050a4ebde6dec/src/index.ts) and [deployment workflow](https://github.com/Chowhound2341/grok2api/blob/d9338d420e944fb48dff5a8ce93050a4ebde6dec/.github/workflows/cloudflare-workers.yml): Workers implementation and automatic D1/KV provisioning.

## Website and link checks

Both GitHub `homepage` fields are empty. The mailfree README points to an upstream demonstration at `https://mailexhibit.dinging.top/`; the HTTPS check failed during the TLS handshake (unexpected EOF), and it is not identified as whisky's site, so it is excluded from the profile. Repository/source links replace website buttons. All nine links actually included in the profile returned HTTP 200 before publication. The exact results are in [link-checks.json](link-checks.json).

## Visual system

Adapted from [GitSkins Swiss-Bauhaus Pixel Poster](https://github.com/Furina-he/gitskins/tree/main/themes/swiss-bauhaus-pixel), following its [SPEC.md](https://raw.githubusercontent.com/Furina-he/gitskins/main/themes/swiss-bauhaus-pixel/SPEC.md) and [generator.py](https://raw.githubusercontent.com/Furina-he/gitskins/main/themes/swiss-bauhaus-pixel/generator.py). The reused glyph, weave and component builders retain their [MIT notice](../scripts/LICENSE-GitSkins).

- Light: gallery paper `#FAF9F5`, white panels, ink `#0A0A0A`.
- Dark: slate `#101115`, terminal surfaces `#16181F`, text `#F4F4F6`, grid `#2E313D`.
- Avatar accents: pink hair `#E8C8D0`, dusty rose `#A84565` / `#E8AFCA`, grey-blue eyes `#8EA9AF`.
- Nine-row geometric handle and counters; system sans body and Consolas-compatible monospace utility labels.
- 846×294 split hero, 142×142 portrait frame with a 4px hard shadow, hand-traced 28×28 portrait and 5.2s step blink.
- Four 417×194 posters, four different 6px orthogonal weaves and bespoke 16×16 glyphs: envelope, API brackets, outgoing paper plane and cloud/Workers lightning.
- 0px corners, 1px structural rules; 1.4s terminal cursor. Reduced-motion media queries show a static open-eyed portrait and cursor.

## Regenerate and verify

Python 3.10+; no third-party dependencies:

```sh
python scripts/generator.py
python scripts/validate.py
```

Generation validates each SVG using `xml.etree.ElementTree.fromstring`. Both themes were rendered in Chromium with an 846px content width: 57 text elements per theme; no text overflow or pairwise text overlap; measured terminal cursor gap 5.053px. Both screenshots were visually inspected for portrait, contrast, tag padding and grid alignment. The two closed-eye and open-eye frames are separate 28×28 vector grids; reduced-motion behavior is encoded explicitly.

## Contribution snake

[snake.yml](../.github/workflows/snake.yml) generates a light/dark pink contribution snake at 01:23 UTC (09:23 China Standard Time) daily, on manual dispatch, and when the workflow changes on main. Dependencies are pinned to commit SHAs. The job parses both output files as XML before publishing to the `output` branch. It uses the repository's built-in `GITHUB_TOKEN`, with write permission limited to this job; no personal token is required. Daily timing is best-effort because GitHub may delay scheduled jobs or suspend schedules after long repository inactivity.
