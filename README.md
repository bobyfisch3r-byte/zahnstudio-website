# Zahnstudio Frankfurt – Website-Prototyp

Privater Entwurf. Alle Namen, Adressen, Zeiten und Beträge sind Platzhalter.

## Aufbau
- `pages/*.py` – Seiteninhalte (Startseite, Praxis, Behandlungen über `_treat.py`/`_treat2.py`)
- `build.py` – erzeugt die HTML-Seiten im Hauptordner
- `css/site.css`, `js/site.js` – Gestaltung und Tiefenfahrt
- `export.py` – baut und legt die veröffentlichbare Seite in `dist/` ab (mit `noindex`)
- `tests/` – Kontrastprüfung (Playwright) und html-validate-Konfiguration

## Bauen
```
python3 export.py
```

## Hosting (Cloudflare Pages, kostenlos)
- Build command: `python3 export.py`
- Build output directory: `dist`

## Kanon
Biomimetik nach Magne (E30), Kalk/Tinte, rote Pulpa als einzige Farbe, keine Superlative, keine Stockfotos.
