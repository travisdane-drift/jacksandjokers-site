# Jacks & Jokers Garage website

Static site for the Jacks & Jokers drift team. No build step is needed to host it: the HTML, CSS, JS and images in this folder are the site.

- `build.py` writes the `.html` pages from shared header and footer templates. Edit page copy there, then run `python3 build.py`.
- `js/site.js` holds the 2027 schedule (`EVENTS`). Update dates there when a series posts them.
- `css/site.css` holds colours, type and layout.
- Text shown in a dashed box on the site is a detail still to be filled in. Search `T("` in `build.py` to find them all.
- The partnership form on `partners.html` uses Netlify Forms.
