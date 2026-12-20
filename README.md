# chaos-labs-se.github.io

The public website for [Chaos Labs](https://github.com/chaos-labs-se), an
independent engineering lab in Stockholm.

Live at **https://chaos-labs-se.github.io**.

## Stack

Plain HTML and CSS with no build step, JavaScript or third-party requests.
GitHub Pages serves the files on `main` as they are.

## Run locally

```bash
python3 -m http.server 8000
```

Open http://localhost:8000.

## Structure

- `index.html`: content and page structure
- `assets/site.css`: visual design and responsive layouts
- `assets/logo.png`: the Chaos Labs mark
- `404.html`: the not-found page

Keep the public copy honest: describe work that exists or clearly label it as
an exploration. Do not invent projects, customers or product claims.

## Fonts

[Space Grotesk](https://github.com/floriankarsten/space-grotesk) and
[Atkinson Hyperlegible Next](https://github.com/googlefonts/atkinson-hyperlegible-next)
are distributed under the SIL Open Font License 1.1. Their licence files are in
`assets/fonts/`. The fonts are served locally, so visitors are not sent to a
third-party font provider.
