# softa_landing (Frappe app)

A minimal Frappe app that provides static landing pages (home, terms, privacy, about, contact).

## Install

```bash
# from inside your bench directory
bench get-app https://github.com/<you>/softa-landing-frappe
bench --site your-site.local install-app softa_landing
bench build
```

Open:
- `/` (home)
- `/terms`
- `/privacy`
- `/about`
- `/contact`

## Development notes

- Static site assets live under `softa_landing/public/` and are included via `hooks.py`.
- Pages are plain HTML/Jinja in `softa_landing/www/`.
