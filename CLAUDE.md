# Zahnstudio-Website – Arbeitsregeln für Claude

Sprache: Deutsch. Vor jeder Aufgabe einen kurzen Experten-Prompt (Rolle, Auftrag, Kriterien) ausgeben.
Ziel: Awwwards-Niveau. Halo Dental ist Niveau-Maßstab, keine Vorlage. Nichts kopieren, nur Prinzipien übernehmen.
Kosten: alles kostenlos. Vor dem ersten kostenpflichtigen Schritt (z. B. Higgsfield) anhalten und Bobby fragen.
Veröffentlichung: nicht öffentlich. Vorschau nur als privates Claude-Artefakt (Slug 84c159d7-1fc6-48ca-a637-49cb4c859be0).

## Kanon (Kurzfassung)
- Biomimetik nach Pascal Magne (E30): Biologie, Mechanik, Funktion, Ästhetik. Leitsatz „Der Zahn ist das Vorbild.“
- Farben: Kalk #F2EFE8, Tinte #1F1E1C, Pulpa-Rot #8C4A3E (nur für die Pulpa). Schriften: EB Garamond, Instrument Sans.
- Bildsprache: Linienzeichnung. Keine Stockfotos, kein Stock-Lächeln, keine KI-Patienten, keine Vorher-nachher-Bilder.
- Recht: keine Superlative, kein „schmerzfrei“, kein „Spezialist“ ohne Qualifikation, Befundvorbehalt bei Spannen (HWG, UWG, BO LZK Hessen).
- „biomimetisch“ höchstens einmal je Seite und erklärt.

## Technik
- Seiten entstehen aus `pages/*.py` über `python3 build.py`; `python3 export.py` legt die Auslieferung in `dist/`.
- Bewegung: zwei Kurven `--ease-out` (.23,1,.32,1) und `--ease-io` (.77,0,.175,1); kein Federn; `prefers-reduced-motion` immer respektieren.
- Bibliotheken nur lokal in `js/vendor/` (Lenis). GSAP ist kostenlos und erlaubt, wenn es einen klaren Mehrwert bringt.

## Pflichtprüfung vor jeder Version
1. `python3 tests/kontrast_ruhe.py`: Kontrast im Ruhezustand ≥ 4,5:1, kein horizontales Scrollen.
2. `npx -y html-validate@8 -c tests/html-validate.json *.html behandlungen/*.html`: fehlerfrei.
3. Screenshots 1440 und 390 px der geänderten Stellen ansehen.
4. Entwurfslabel in `build.py` hochzählen, committen, Artefakt veröffentlichen.

## Agenten-Team (siehe .claude/agents/)
- `recherche-scout`: Inspiration, Award-Referenzen, Neuerungen im Webdesign → `recherche/`
- `motion-lead`: Bewegung nach Emil-Kowalski-Standards
- `jury`: strenge Bewertung (Design, Motion, Recht, Barrierefreiheit) → Bericht im Projekt unter `03_review/`
