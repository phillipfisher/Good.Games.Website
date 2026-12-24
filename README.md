# Good Games Website

Official portfolio website, built as plain static HTML/CSS to replace GoodPixel.Website. No external scripts, fonts, analytics, build step, or server.

**Publish:** GitHub Pages → Deploy from a branch → main → /(root). Public URL: https://phillipfisher.github.io/Good.Games.Website/

## Maintenance
- `index.html` home; `games/index.html` app catalog; each game has a single public overview and support FAQ at `games/<id>/`; Good Family lives at `good-family/`.
- `support/` and `privacy/` cover the whole portfolio; individual app FAQ and stable privacy section anchors are linked. `age-suitability/` preserves the existing public information.
- Keep status and store links aligned with the Good.Games registry. Registration, TestFlight and prototype are not public release evidence. Recheck actual app behavior before updating privacy or releasing a new game.
- Website styling and pixel artwork adapted from GoodPixel.Website tree 7c55d64870114b0e4c074f2119c1226bf1f2b724; approved Good Pixel icon layers composited for web display from Good.Games at 34ac672aa7b868c189bfe1b737b92af9850ba011 (v1.0.0). Other proposed icon artwork and wordmark intentionally not published until approved. Website name is a plain text wordmark and favicon is a neutral initial.
- No app repositories, runtime catalog or store metadata are modified by this site.

## Migration checklist
Before retiring GoodPixel.Website, update live App Store Connect marketing URL to https://phillipfisher.github.io/Good.Games.Website/games/good-pixel/, support URL to https://phillipfisher.github.io/Good.Games.Website/support/, privacy URL to https://phillipfisher.github.io/Good.Games.Website/privacy/#good-pixel (or the shared privacy page if a store disallows fragments), and any age-suitability URL to https://phillipfisher.github.io/Good.Games.Website/age-suitability/. Update GoodPixel's checked-in listing metadata, in-app links and any other store records as needed. Existing listing metadata still points to the old repository. Verify production links before removing the old site; a redirect requires keeping the old GitHub Pages project alive. No changes to the old repo or app listings have been made.

## Local preview
`python3 -m http.server 8000` then visit http://localhost:8000/. All regular navigation and asset paths are relative to support GitHub project paths. The 404 page uses the production project path deliberately.
