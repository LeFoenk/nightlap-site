# nightlap.de

The website of [Nightlap](https://nightlap.de), a casting companion for Le
Mans Ultimate leagues. Plain static HTML on GitHub Pages: no build step, no
cookies, no analytics, and nothing loaded from other servers (the font is in
`fonts/`).

| Page | File |
| --- | --- |
| Home | `index.html` |
| Support | `support/index.html` |
| Privacy policy | `privacy/index.html`, generated |
| Impressum | `impressum/index.html` |

The privacy policy's source is `docs/PRIVACY.md` in the app repo. After
changing it there, rebuild the page:

```sh
python tools/build_privacy.py ../Le-Mans-Ultimate-Broadcaster/docs/PRIVACY.md
```

Preview locally with `python -m http.server 8080` in this folder.

Font: Sofia Sans Condensed, SIL Open Font License (`fonts/OFL.txt`).
