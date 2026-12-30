# husk-labs-page

Dwujęzyczna strona pracowni **huSk** (husk-labs.com). Statyczny HTML, CSS i JS. Z zewnątrz wczytuje tylko reklamy i statystyki Google.

| Adres | Zawartość |
|---|---|
| `/` | strona główna PL |
| `/en/` | strona główna EN |
| `/privacy/`, `/en/privacy/` | polityka prywatności |

## Publikacja na GitHub Pages

1. *Settings → Pages → Source: Deploy from a branch → `main`, `/ (root)` → Save*.
2. W tym samym miejscu, w polu *Custom domain*, wpisz domenę. GitHub sam doda plik `CNAME`.
3. Gdy DNS zadziała, włącz *Enforce HTTPS*.

## Zmiana treści

Plików `index.html` nie edytuj ręcznie, bo nadpisze je generator. GitHub Pages niczego nie buduje: gotowe pliki są w repo.

- **Projekty i dziennik zmian** (oba języki): `tools/projects.json`
- **Pozostałe teksty** (PL i EN obok siebie): `tools/build.py`
- **Wygląd i ruch:** `assets/style.css`, `assets/main.js`
- **Reklamy i statystyki** (wszystkie strony pod husk-labs.com, także projekty z innych repo): `assets/tag.js`. Identyfikator Google Analytics wpisuje się w stałej `GA4`, a strony bez reklam w `BEZ_REKLAM`; na nich o zgodę na statystyki pyta własny pasek. `ads.txt` potwierdza konto AdSense.

Po zmianie uruchom (wystarczy sam Python 3):

```bash
python3 tools/build.py
python3 -m http.server   # podgląd: http://localhost:8000
```

Pole `status` projektu przyjmuje: `store`, `active`, `online`, `test`, `dev`, `planned`. Projekt z `"group": "web"` potrzebuje zrzutu 16:10 w `assets/img/`.

Kroje Space Grotesk, Inter i JetBrains Mono są na licencji SIL OFL 1.1 (pliki `fonts/OFL-*.txt`).

---

Wykonano przez **@husk**
