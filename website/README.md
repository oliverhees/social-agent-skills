# Website + Gratis-Kurs

Statische Website (DE + EN) mit Pro-Landingpage, 6-teiligem Gratis-Kurs und Rechtsseiten.

```bash
pip install markdown
python3 build.py          # -> dist/
```

- **Einstellungen:** ganz oben in `build.py` (`CONFIG`): Digistore24-Link, Preise, Ende des Launch-Preises, Domain.
- **Kurs-Texte:** `content/de/*.md` und `content/en/*.md`.
- **Bilder:** `static/img/`, Schriften liegen lokal in `static/fonts/` (keine Google Fonts, DSGVO).
- **Deployment:** `.github/workflows/pages.yml` baut und veröffentlicht bei jedem Push auf GitHub Pages.
  Einmalig: Settings → Pages → Source: **GitHub Actions**.
- **Vor dem Livegang:** Impressum und Datenschutz ausfüllen (gelb markierte Felder).
