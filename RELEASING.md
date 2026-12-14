# Releasing a new S8 version on the site

What to change in this repository when a new S8 archive is published. Below, `NEW` is the version being released (for example `1.4.0`) and `OLD` is the one it replaces (the current release before the change).

Last done: `1.2.0` → `1.3.0`.

## 0. Before touching the site

- The archive must already be online: `https://download.stack8.tech/S8-NEW.zip`.
- The previous archive must stay online: `https://download.stack8.tech/S8-OLD.zip` (the site keeps a small link to it).

```bash
curl -sI https://download.stack8.tech/S8-NEW.zip | head -1
```

Both must answer `200`.

## 1. Version markers

Every place that names the current or the previous release.

| File | What to change |
| --- | --- |
| `assets/js/site.js` | `VERSION = "vNEW"` and `PREVIOUS_VERSION = "vOLD"` (top of the file). Feeds the footer link and the "Aligned with S8 vNEW" line in the docs sidebar. |
| `tools/render-docs.py` | `S8_VERSION = "NEW"`. Feeds the badge and the alignment notice on `docs/index.html`. |
| `index.html` | JSON-LD `softwareVersion` and `downloadUrl`; the download card button (`href` and the `v…` label); the `Previous version: vOLD` link under it (`href` and label); the step text "Download vNEW and point…". |
| `download/index.html` | `<meta name="description">`; the hero line "Current release is vNEW"; the button (`href`, label, file name); the `Previous version:` link (`href` and file name); the paragraph naming `S8-NEW.zip` and the docs alignment. |
| `llms.txt` | The `## Version` section: current version and URL, the alignment sentence, the previous version and URL. |

Main downloads always point to `NEW`. Exactly one previous version is linked, and only as a small link: on the landing page download card and on the Download page.

## 2. Documentation alignment

The site states that all documentation is aligned with the current release. Make that true before changing the markers.

- Compare the docs with the `S8-API` sources (`com.s8.api`) and with `S8-tools` (CLI, `build.properties` keys, `/etc/s8-conf.properties` keys).
- Edit `tools/render-docs.py`, never the files under `docs/`: they are generated and would be overwritten.
- Add any new docs page to the `DOCS` menu in `assets/js/site.js` and to `sitemap.xml`.
- The same API shows up outside `docs/` and must follow:
  - `index.html`: the code samples in the tabs;
  - `learn/index.html`: the first-app walkthrough;
  - `download/index.html`: the `s8-conf.properties` sample;
  - `ecosystem/index.html`: the module table (new, renamed or removed modules);
  - `tech/index.html`: the twelve tiles and their module chips;
  - `llms.txt`: names, call shapes and the doc index;
  - `schema.xsd`: replace it if the server XML config schema changed.

Then regenerate:

```bash
python3 tools/render-docs.py
```

## 3. Cache busting

`/assets/*` is served as immutable for a year (see `_headers`). If `assets/css/site.css` or `assets/js/site.js` changed, and `site.js` always does on a release, raise the `?v=` number in every HTML file and in the head of `tools/render-docs.py`, then regenerate the docs.

```bash
grep -rhoE "site\.(css|js)\?v=[0-9]+" --include="*.html" . | sort | uniq -c
```

Each of the two files must show a single version number.

## 4. Checks

```bash
grep -rn "OLD" --include="*.html" --include="*.js" --include="*.py" --include="*.txt" . | grep -v "^./bin/"
```

With `OLD` written with escaped dots (for example `1\.2\.0`). The only hits left must be the previous-version links (`index.html`, `download/index.html`), `PREVIOUS_VERSION` in `site.js`, and the previous-version sentence in `llms.txt`.

Then preview locally and look at the landing page, Download, Docs and one API page:

```bash
python3 -m http.server 8080
```

- Both download buttons fetch `S8-NEW.zip`; both small links fetch `S8-OLD.zip`.
- The docs sidebar and the docs landing page say "aligned with S8 vNEW".
- No console errors.

## 5. Publish

Cloudflare deploys `main` on push. Commit and push only once the checks pass: there is no staging step.

## House rules that apply to every release

- Copyright is Pierre Convert. Contact is `pierre.convert@stack8.tech`.
- No links to GitHub on the site.
- The projects are "AI-turbocharged", never "vibe-coded".
- This file, `tools/` and `.claude/` are listed in `.assetsignore` and are not deployed.
