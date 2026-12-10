# devhub-format

The static format DevHub deploys as is, and the same format Shadw and Vercel serve. Site: https://devhub-format.shadw.app/

A project is a plain static site: a root `vercel.json` (no framework, no install or build, `outputDirectory` set to the site folder), a second `vercel.json` inside that folder (`outputDirectory: "."`), a `fluid.json` (`project`, `static_dir`, one static route), a root `index.html` that redirects to the site folder, and a committed output folder. Generators live in `_src/` (or `web/`) and are never deployed.

The home page is written for non-technical readers; the format reference lives under `developers.html`.

The model repository is [autheo-os/autheo-dev-docs](https://github.com/autheo-os/autheo-dev-docs).

## What is here

| Path | What |
|---|---|
| `site/` | The site, built and committed: a plain-language DevHub guide for anyone (home, get started, your address, change and undo, help, words) and a `developers.html` section with the format reference (8 pages) |
| `_src/` | `build.py` generator, `style.css`, `palette.py` (checks contrast and colour distance), `og.html` |
| `tools/check_format.py` | Checks any repository against the format; needs only Python 3 |
| `template/` | A complete starter that passes the checker |
| `fluid.json`, `vercel.json`, `index.html`, `.vercelignore` | This repo follows its own format |

## Use

```sh
python tools/check_format.py ../my-app     # check a repo
cp -r template my-app                      # start a new one
python _src/build.py                       # rebuild this site
python -m http.server 4200 --directory site
```

`_src/build.py` fails when the repo breaks its own format, a link is broken, or a page lacks its single `h1`.

## Deploy

Deploys on DevHub ([dev.autheo.com](https://dev.autheo.com)), Shadw and Vercel with no build step. Links are relative. Until a custom domain is added, a DevHub project is served on a `couchflare.app` subdomain.

Status as of 10 December 2026.
