# Ellen Calaor · Portfolio

Live at https://yngclr.github.io/portfolio/

Static site (HTML/CSS/JS). Pages are generated from `src/` and `data.py`.

- Edit text in `src/pages/*.html`, shared sections in `src/parts/`, layout in `src/layout.html`
- Case studies, experience, funnels, reels: `data.py`; creative gallery: `gallery.json`; chart data: `series.json`
- Design: `assets/css/style.css` (colors and fonts at the top under `:root`); motion: `assets/js/main.js`
- Rebuild after any edit: `python3 build.py` (writes the root `*.html` files)
- Preview: `python3 -m http.server 8080`, then open http://localhost:8080
