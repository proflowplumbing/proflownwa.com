# proflownwa.com

Website for ProFlow Plumbing & Supply, Northwest Arkansas.

- Static site of 7 pages: Home, Residential, Commercial, Service areas, About, Careers, Request a quote, plus a thank-you page.
- The pages are generated. Edit `src/build.py` (page text), `src/partials/`, `src/street.py` (the line-art street), `assets/site.css` and `assets/site.js`, then run `python3 src/build.py` and commit the regenerated HTML. Don't edit the generated `index.html` files by hand.
- Hosted on Netlify. Every push to `main` publishes the live site. Netlify serves the committed files as-is (no build command).
- Forms (`quote`, `careers`) use Netlify Forms. The quote form will be replaced by ProFlow's Jobber request form.
- Old one-page links such as `/#careers` are sent to the new pages by `assets/site.js`; short links like `/contact` redirect in `netlify.toml`.
- Highlighted `.tbd` text and the `Photo:` slots mark details and photos still to come from ProFlow.
