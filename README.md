# tortiepoint-site

The Tortiepoint brand site. Plain HTML, CSS and a few lines of JS: no build step.

    open index.html                 # or: python3 -m http.server

- `index.html`, `css/site.css`, `js/site.js`: the whole site.
- `assets/img/`: web-sized images made from the Root Access repo.
- `tools/build_assets.py`: rebuilds `assets/img/` (`uv run tools/build_assets.py [path-to-root-access]`).
  The card faces come from `tabletop/build/cards/tgc/` there, so first run
  `uv run tools/tabletop/export.py` and
  `uv run tools/tabletop/cards.py --card rollback --card backdoor --card headshot --card flashpoint --card wasp-drone --backs`
  in that repo (needs Typst).

## Before going live

- The sign-up form sends nothing until `data-endpoint` on `<form class="signup">` is set to a URL
  that accepts a POST with an `email` field.

## Deploy

    npx wrangler deploy      # Cloudflare Workers static assets, routes in wrangler.jsonc
