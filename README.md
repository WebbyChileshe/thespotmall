# The Spot Mall Zambia

Live site: https://webbychileshe.github.io/thespotmall/

Plain HTML, CSS and JavaScript. No build step; open `index.html` or run
`python tools/serve.py`.

- `index.html`: homepage, one commented block per section
- `category.html`: shows the items in a category, for example `category.html?c=refrigerators`
- `js/catalog.js`: **every category, item and price** used by the menu and category pages. Edit this to add stock. The eight showroom cards on the homepage are written in `index.html`, so change those prices there too
- `js/category.js`: fills the category page
- `css/tokens.css`: colours, fonts, spacing (from the Stitch design system)
- `css/styles.css`: layout and components
- `js/main.js`: menus, hero showcase and footer year (also holds the WhatsApp number for the category pages)
- `images/`: website images; `images/source/` holds the originals
- `tools/crop_images.py`, `tools/cutouts.py`, `tools/cutout_photos.py`, `tools/brand_logos.py`: regenerate `images/` from the originals

`images/source/`, `.claude/` and `NOTES.md` stay on this computer and are not in the repository.
