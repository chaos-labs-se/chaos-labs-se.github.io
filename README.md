# chaos-labs-se.github.io

The public website for [Chaos Labs](https://github.com/chaos-labs-se), an
independent engineering lab in Stockholm.

Live at **https://chaos-labs-se.github.io**.

## Stack

Plain HTML and CSS with small vanilla JavaScript files for locale routing,
localized not-found content and the theme toggle. There is no build step,
framework or third-party request. GitHub Pages serves the files on `main` as
they are.

## Locales

- `/sv/` contains the Swedish site and is the default locale.
- `/en/` contains the English site.
- `/` and the legacy `/solutions/` URL inspect the primary browser language.
  Swedish sends visitors to `/sv/`; every other language sends them to `/en/`.
- An unavailable browser language defaults to Swedish. Router pages show
  explicit Swedish and English links when JavaScript is unavailable. Direct
  locale URLs do not redirect, and language links allow manual switching.

## Run locally

```bash
python3 -m http.server 8000
```

Open http://localhost:8000/ for locale routing, or go directly to
http://localhost:8000/sv/ and http://localhost:8000/en/.

## Structure

- `index.html`: locale router for the homepage
- `sv/` and `en/`: localized homepages and solutions overviews
- `solutions/index.html`: locale router for the legacy solutions URL
- `404.html`: locale-aware not-found page
- `assets/site.css`: visual design and responsive layouts
- `assets/site.js`: light/dark theme behavior and localized control labels
- `assets/locale.js`: locale detection, redirects and not-found translations
- `assets/images/`: responsive local photography and its credit record
- `assets/logo.png`: the Chaos Labs mark

Keep the public copy honest in both locales: describe work that exists or
clearly describe it as an exploration. Do not invent projects, customers or
product claims.

## Photography

Homepage photographs are served locally in AVIF, WebP and JPEG formats at two
widths. Their sources, photographers and license references are recorded in
`assets/images/CREDITS.md`. The images are used under the
[Pexels license](https://www.pexels.com/license/) and are never hotlinked.

## Fonts

[Public Sans](https://github.com/uswds/public-sans) is used for headings and
[Atkinson Hyperlegible Next](https://github.com/googlefonts/atkinson-hyperlegible-next)
for body text. Both are distributed under the SIL Open Font License 1.1. Their
licence files are in `assets/fonts/`. The fonts are served locally, so visitors
are not sent to a third-party font provider.
