# Landing page maintenance

`index.html` is the QyrusAI Assure installation and usage page. It ships in
the plugin root so the public mirror publishes it at
<https://qqyrus.github.io/qyrion/>. `.nojekyll` keeps it a static site.

The page is plain HTML with inline CSS and JavaScript, native controls, and
Tailwind's CDN utilities. It uses Qyrus color tokens and the system font in
continuous full-width landing-page sections, with display-size headings. It
does not load the private Qyrus Web Components package or use the application
island layout. Light and dark themes share `qyrus-theme` in localStorage. The
page remains readable when the CDN is unavailable; clipboard failure selects
the prompt for manual copying. It does not accept or transmit API credentials.

## Content sources

Keep these sections aligned with the files they summarize:

- Value loop stages and the assurance loop recipes (A1-A7):
  `skills/qyrus-value-loops/SKILL.md` and its `references/loop-recipes.md`.
  The page covers the assurance loops only. The operations and modernization
  recipes are left out on purpose; do not add them.
- The ten skill cards: the `Skills` table in `README.md`.
- The hero run panel is an illustration and is labelled as one. Do not put
  real ticket ids, customer names, or measured results in it.

## Motion

All motion is decorative and the page works without it:

- Sections fade up on scroll (`data-reveal`, IntersectionObserver).
- The hero run panel types its request and completes its steps in a loop.
- The value-loop track lights each stage in turn (CSS keyframes).
- Cards lift on hover with a glow that follows the pointer.

With `prefers-reduced-motion: reduce` every animation and transition is off
and the hero panel shows its finished state. Without JavaScript all content
is visible. New content must stay readable in both of those cases.

## Local preview

From the plugin root:

```bash
python3 -m http.server 8766 --bind 127.0.0.1
```

Open <http://127.0.0.1:8766/index.html>. Check desktop and narrow mobile widths
in both themes, theme persistence, prompt copying, disclosure controls,
relative links, and video playback. The source HTML can also be opened as a
file; clipboard permissions vary by host, so the manual-copy fallback is
intentional. No build or package installation is required.

## Tutorial media

- `assets/qyrusai-logo-dark.svg`: the supplied QyrusAI wordmark for light backgrounds. The Codex plugin metadata uses `assets/qyrusai-logo.png`, rendered from that SVG.
- `assets/favicon.svg` and `assets/favicon-180.png`: the Qyrus mark used as
  the browser-tab and home-screen icon, copied from
  `apps/qyrus-df-desktop/resources/icon.svg` and `icon.png`.
- `assets/create-x-api-key.mp4`: 60 seconds, H.264, 1600×900, 30 fps, with a
  spoken narration (mono AAC, 24 kHz, about 36 kb/s), approximately 1.85 MB,
  with MP4 metadata placed first for playback.
- `assets/create-x-api-key.vtt`: English captions of the narration, loaded by
  the page's `<track kind="captions">`.
- `assets/create-x-api-key-poster.jpg`: a safe frame showing token setup.

### Narration

The recording is silent; the voice-over was added afterwards. It is made
locally with [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M) (open-weight,
Apache-2.0), Python package `kokoro==0.9.4` with `misaki[en]==0.9.4`, voice
`af_heart` (American English, warm and clear) at speed 1.0.

- `assets/narration/create-x-api-key.json`: the timed script. `start` is the
  second the step appears on screen, `text` is the caption, and `say` (when
  present) is the spelling Kokoro reads, so "Qyrus" is spoken as "Cyrus" and
  "MCP" and "API" letter by letter. It names steps only; never put a key
  value in it.
- `assets/narration/render.py`: speaks each line, places it at its `start`
  (0.25 s after the line before when that one is still speaking), muxes one
  AAC track into the video with the video stream copied unchanged and the
  length kept at the video's, and rewrites the captions from the placed times.

To regenerate after editing the script or replacing the recording (needs
`uv` and `ffmpeg`; the first run downloads about 330 MB of model weights into
the Hugging Face cache, never into the repository):

```bash
uv run plugins/qyrion-agent-plugin/assets/narration/render.py
```

It replaces `create-x-api-key.mp4` and `create-x-api-key.vtt` in place; any
audio already in the video is dropped, so it can be re-run. It stops if a line
would run past the end of the video. Watch the result with captions on and
check each line against the step on screen. On macOS, if espeak reports
`Error processing file '.../phontab'`, the virtual environment sits under a
path longer than espeak accepts (about 160 characters); run it from a shorter
`uv` cache or project path.

The original screen recording showed a real key inside the generated MCP
JSON even though the token input was masked. Only the redacted derivative
belongs in this package. In the 1920×1080 source, the derivative masks the
token field at `(558, 394, 860, 46)` and the entire MCP configuration box at
`(558, 549, 860, 244)` from 46.5 seconds to the end, before the result dialog
appears. Masking is applied before scaling and encoding; the source recording
is not included. The original tutorial selects broad permissions; the written
instructions tell viewers to grant the permissions their tasks need.

For a replacement recording, review the entire video and every transition
where credentials appear. Do not reuse the current rectangles or timestamps
without checking the new recording. Cover keys in inputs, JSON, downloads,
notifications, and clipboard previews; inspect the exported frames after
encoding. Strip source metadata, export H.264/yuv420p with `+faststart`, then
regenerate a safe poster and the narration. Keep the written instructions,
the narration script and the duration label aligned with the recording. Do not add raw recordings or unredacted frames.

## Publication

The private release mirror copies this directory to the public repository,
including the page, logo, favicons, tutorial, poster, and `.nojekyll`. It configures
GitHub Pages from the root of `master`, then verifies a successful build of
the mirrored commit and the exact HTML served at the public URL. Source sync
or a queued build alone is not verified publication. A feature-branch push
does not publish the site; the release must include these assets.
