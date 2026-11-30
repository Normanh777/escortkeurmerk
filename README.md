# escortkeurmerk.nl

De hoofdmap is de gepubliceerde site. De bron staat in `_bron/`:

- `build.py` bouwt alle pagina's, `steden.py` bevat de stadspagina's, `blog.py` de blogartikelen.
- Nieuw blogartikel: voeg een item toe aan `ARTIKELEN` in `_bron/blog.py` en draai `_bron/publiceer.sh`.
  De home toont automatisch de nieuwste drie artikelen.
