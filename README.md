# McAuliffe Contractors — independent portfolio concept

[Website (after GitHub Pages is enabled)](https://barbosawebstudio.github.io/McAuliffe-Contractors/)

An AI-assisted contracting website design and planning tool. Not an official company site; actual services, credentials and images are unverified. No real quotes, appointments or inquiries are sent.

## Features
- Navy and steel-blue visual identity, split photographic hero and service list.
- Interactive cost calculation: area × assumed rate + additional costs + contingency.
- Sequential calendar-day schedule using UTC date arithmetic, editable phases and visual timeline.
- Downloadable project plans and inquiry drafts; no collection or transmission of personal data.
- Native form validation, keyboard navigation, responsive design, no-JavaScript fallback.
- Unit tests, Playwright Chromium browser tests and automated axe accessibility checks in GitHub Actions.

## Reference photos
- [Interior construction with exposed beams and framing](https://unsplash.com/photos/interior-construction-with-exposed-beams-and-framing-WXFfxZLHXlE) — Olek Buzunov, Unsplash License.
- [Room under construction with wooden framing](https://unsplash.com/photos/a-room-that-is-under-construction-with-wooden-framing-eZtWDby4HJ0) — Taylor Heery, Unsplash License.

Photos are third-party references, not verified company projects. CDN loading is not covered by offline tests. Replace only with authorized company assets.

## Local development
Run `python3 -m http.server 8000` and open http://localhost:8000/.
Run `node --test model.test.mjs` for unit tests.
For browser tests: `npm install --no-save --package-lock=false axe-core@4.10.3`, `python -m pip install playwright==1.51.0`, `python -m playwright install chromium`, then `python browser_test.py`.

## Deploy
GitHub Settings → Pages → Deploy from a branch → main → / (root).
Automated tests do not establish full WCAG compliance, real browser/device coverage, or image availability. Manual verification remains necessary.
