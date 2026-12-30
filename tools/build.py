#!/usr/bin/env python3
"""Składa statyczne strony PL i EN z tools/projects.json oraz tekstów poniżej.

Uruchom z dowolnego miejsca: python3 tools/build.py  (tylko biblioteka standardowa)
Wynik trafia do repo, więc GitHub Pages niczego nie buduje.
"""
import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "tools/projects.json").read_text(encoding="utf-8"))
SITE = "https://husk-labs.com"
MAIL = "hello@husk-labs.com"
GITHUB = "https://github.com/husk007"
LANG = "pl"

STATUS = {
    "store": ("W sklepie", "In store", "on"),
    "active": ("Aktywne", "Active", "on"),
    "online": ("Online", "Online", "on"),
    "test": ("Testy beta", "Beta", "test"),
    "dev": ("W budowie", "In progress", "test"),
    "planned": ("Planowane", "Planned", "plan"),
}
ARROW = ('<svg class="arrow" viewBox="0 0 12 12" width="12" height="12" aria-hidden="true">'
         '<path d="M2 10 10 2M3.5 2H10v6.5" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>')


def nbsp(s):
    if LANG == "pl":
        s = re.sub(r"(?<![\w&])([wziaouWZIAOU]) (?=\S)", "\\1\u00a0", s)
    return re.sub(r"(\d) (?=[^\W\d_])", "\\1\u00a0", s)


def t(pl, en):
    return nbsp(pl if LANG == "pl" else en)


def pick(v):
    """Wartość z JSON: wspólny napis albo {"pl": ..., "en": ...}; bezpieczna w HTML."""
    s = escape(nbsp(v[LANG] if isinstance(v, dict) else v))
    return s.replace("CHIP-8", '<span class="nb">CHIP-8</span>')


def day(iso):
    y, m, d = iso.split("-")
    return f"{d}.{m}" if LANG == "pl" else f"{d} {'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[int(m) - 1]}"


def label(num, text):
    return f'<p class="label" data-scramble><span class="num">{num}</span> {text}</p>'


def ext(url, text, cls="link"):
    return f'<a class="{cls}" href="{escape(url)}" rel="noreferrer">{text}{ARROW}</a>'


def head(title, desc, root, path, other):
    pl_url, en_url = (path, other) if LANG == "pl" else (other, path)
    return f"""<!doctype html>
<html lang="{LANG}" data-adsense>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0D1117">
<meta name="color-scheme" content="dark">
<link rel="canonical" href="{SITE}{path}">
<link rel="alternate" hreflang="pl" href="{SITE}{pl_url}">
<link rel="alternate" hreflang="en" href="{SITE}{en_url}">
<link rel="alternate" hreflang="x-default" href="{SITE}{en_url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="huSk Labs">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/assets/img/og-{LANG}.png">
<meta property="og:locale" content="{'pl_PL' if LANG == 'pl' else 'en_GB'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{root}assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{root}assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{root}assets/img/apple-touch-icon.png">
<link rel="preload" href="{root}fonts/space-grotesk-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/fonts.css">
<link rel="stylesheet" href="{root}assets/style.css">
<script>document.documentElement.classList.add('js')</script>
<script src="{root}assets/main.js" defer></script>
<script src="{root}assets/tag.js"></script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-4257504702627586" crossorigin="anonymous"></script>
</head>
<body>
<a class="skip" href="#main">{t('Przejdź do treści', 'Skip to content')}</a>
"""


def header(root, home, switch):
    cur = 'aria-current="true"'
    pl = f'<a href="{"#" if LANG == "pl" else switch}" lang="pl" hreflang="pl" {cur if LANG == "pl" else ""} aria-label="Polski">PL</a>'
    en = f'<a href="{"#" if LANG == "en" else switch}" lang="en" hreflang="en" {cur if LANG == "en" else ""} aria-label="English">EN</a>'
    links = [("aplikacje", t("Aplikacje", "Apps")), ("strony", t("Strony", "Web")),
             ("proces", t("Jak powstają", "How it’s made")), ("faq", "FAQ")]
    nav = "".join(f'<a href="{home}#{i}">{n}</a>' for i, n in links)
    return f"""<header class="top">
<div class="wrap bar">
<a class="logo" href="{home or '#'}" aria-label="{t('huSk, strona główna', 'huSk, home')}"><img src="{root}assets/img/husk-logo-lockup-jasny.svg" alt="" width="70" height="32"></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" data-open="{t('Menu', 'Menu')}" data-close="{t('Zamknij', 'Close')}">Menu</button>
<nav id="nav" class="nav" aria-label="{t('Główna', 'Main')}">
<div class="nav-main">{nav}</div>
<div class="nav-side"><a href="{GITHUB}">GitHub</a><a class="btn small" href="{home}#kontakt">{t('Kontakt', 'Contact')}</a></div>
</nav>
<div class="lang" role="group" aria-label="{t('Język', 'Language')}">{pl}<span aria-hidden="true">/</span>{en}</div>
</div>
</header>
"""


def footer(root, home, privacy):
    big = [("aplikacje", t("Aplikacje", "Apps")), ("strony", t("Strony", "Web")),
           ("proces", t("Proces", "Process")), ("kontakt", t("Kontakt", "Contact"))]
    proj = "".join(f'<li><a href="{escape(p["links"][0]["url"])}" rel="noreferrer">{pick(p.get("short", p["name"]))}</a></li>' for p in DATA["projects"])
    return f"""<footer class="foot">
<div class="wrap">
<div class="foot-top">
<nav class="foot-big" aria-label="{t('Stopka', 'Footer')}">{"".join(f'<a href="{home}#{i}">{n}</a>' for i, n in big)}</nav>
<div class="foot-cols">
<div><h2>{t('Projekty', 'Projects')}</h2><ul>{proj}</ul></div>
<div><h2>{t('Sieć', 'Links')}</h2><ul><li><a href="{GITHUB}">GitHub</a></li><li><a href="{home or '#'}">husk-labs.com</a></li><li><a href="{privacy}">{t('Polityka prywatności', 'Privacy policy')}</a></li></ul></div>
<div><h2>{t('Kontakt', 'Contact')}</h2><ul><li><a href="mailto:{MAIL}">{MAIL}</a></li></ul></div>
</div>
</div>
<div class="foot-end">
<span class="with-sq"><i class="sq"></i>{t('Pracownia czynna', 'Workshop open')}</span>
<span>© 2026 huSk</span>
<span class="made"><img src="{root}assets/img/husk-logo-sygnet-jasny.svg" alt="huSk" width="24" height="24" loading="lazy">{t('Wykonano przez @husk', 'Made by @husk')}</span>
</div>
</div>
</footer>
</body>
</html>
"""


def lab(root):
    rows = ""
    for p in DATA["projects"]:
        pl, en, cls = STATUS[p["status"]]
        rows += (f'<tr data-id="{p["id"]}" data-group="{p["group"]}"><th scope="row"><a href="#p-{p["id"]}">{pick(p.get("short", p["name"]))}</a></th>'
                 f'<td class="c-plat">{escape(p["platform"])}</td><td class="c-ver">{escape(p["version"])}</td>'
                 f'<td class="c-st"><span class="st st-{cls}">{t(pl, en)}</span></td></tr>\n')
    log = "".join(f'<li data-id="{e["id"]}"><time datetime="{e["date"]}">{day(e["date"])}</time><span>{pick(e)}</span></li>\n' for e in DATA["log"])
    n_app = sum(p["group"] == "app" for p in DATA["projects"])
    n_web = sum(p["group"] == "web" for p in DATA["projects"])
    return f"""<section class="lab-wrap wrap" aria-label="{t('Laboratorium huSk', 'huSk Lab')}">
<div class="lab" id="lab">
<div class="lab-bar">
<span class="lab-id"><img src="{root}assets/img/husk-logo-sygnet-jasny.svg" alt="" width="20" height="20">husk-labs.com / releases</span>
<div class="tabs" role="group" aria-label="{t('Filtruj projekty', 'Filter projects')}">
<button type="button" data-tab="all" aria-pressed="true">{t('Wszystkie', 'All')}</button><button type="button" data-tab="app" aria-pressed="false">{t('Aplikacje', 'Apps')}</button><button type="button" data-tab="web" aria-pressed="false">Web</button>
</div>
<span class="clock"><i class="sq pulse"></i>{t('WARSZAWA', 'WARSAW')} <time id="clock">--:--:--</time></span>
</div>
<div class="lab-mid">
<table>
<caption class="vh">{t('Projekty i ich status', 'Projects and their status')}</caption>
<thead class="vh"><tr><th scope="col">{t('Projekt', 'Project')}</th><th scope="col">{t('Platforma', 'Platform')}</th><th scope="col">{t('Wersja', 'Version')}</th><th scope="col">Status</th></tr></thead>
<tbody>
{rows}</tbody>
</table>
<div class="log">
<h2>{t('Dziennik zmian', 'Changelog')}</h2>
<ol id="log">
{log}</ol>
</div>
</div>
<dl class="lab-end">
<div><dt>{t('Aplikacje i gry', 'Apps and games')}</dt><dd>{n_app}</dd></div>
<div><dt>{t('Projekty w przeglądarce', 'Projects in the browser')}</dt><dd>{n_web}</dd></div>
<div><dt>{t('Podejście', 'Approach')}</dt><dd>100% Indie</dd></div>
</dl>
</div>
<p class="lab-note">{t('Podgląd projektów z pracowni huSk. Daty w dzienniku pochodzą z repozytoriów.', 'A look at the projects in the huSk workshop. Changelog dates come from the repositories.')}</p>
</section>
"""


def apps():
    out = ""
    for p in (p for p in DATA["projects"] if p["group"] == "app"):
        links = "".join(ext(l["url"], pick(l)) for l in p["links"])
        out += f"""<article class="row" id="p-{p['id']}">
<div class="r-a"><h3>{pick(p['name'])}</h3><p class="tags">{pick(p['tags'])}</p></div>
<p class="r-b">{pick(p['desc'])}</p>
<div class="r-c">{links}</div>
</article>
"""
    return out


def webs(root):
    out = ""
    for p in (p for p in DATA["projects"] if p["group"] == "web"):
        l = p["links"][0]
        out += f"""<article class="site" id="p-{p['id']}">
<a class="shot" href="{escape(l['url'])}" rel="noreferrer" tabindex="-1" aria-hidden="true"><img src="{root}assets/img/{p['image']}" alt="" width="1280" height="800" loading="lazy"></a>
<div class="site-txt"><h3>{pick(p['name'])}</h3><p class="tags">{pick(p['tags'])}</p>
<p class="desc">{pick(p['desc'])}</p>{ext(l['url'], pick(l))}</div>
</article>
"""
    return out


def home_page():
    root, privacy = ("", "privacy/") if LANG == "pl" else ("../", "privacy/")
    path, other = ("/", "/en/") if LANG == "pl" else ("/en/", "/")
    lines = (["Sprytne aplikacje", "i strony, których", "brakowało."] if LANG == "pl"
             else ["Clever apps", "and sites that", "were missing."])
    h1 = " ".join(f'<span class="ln"><span style="--i:{i}">{nbsp(x)}</span></span>' for i, x in enumerate(lines))
    steps = [
        (t("Realna potrzeba", "A real need"),
         t("Wszystko zaczyna się od rzeczy, której sam szukałem i nie znalazłem w sensownej formie. Albo była przeładowana reklamami i zbędnymi opcjami.",
           "It starts with something I looked for myself and couldn’t find in a sensible form. Or it was buried under ads and pointless options.")),
        (t("Czysty prototyp", "A clean prototype"),
         t("Najpierw działa rdzeń. Bez ozdobników, za to z naciskiem na szybkość, logikę i wygodę na telefonie oraz komputerze.",
           "The core works first. No decoration, just speed, logic and comfort on both phone and computer.")),
        (t("Testy w boju", "Tested in the field"),
         t("Sprawdzam każdą funkcję w codziennym użyciu, wycinam wszystko, co spowalnia, i dopracowuję interfejs do pełnej czytelności.",
           "I check every feature in daily use, cut whatever slows things down and refine the interface until it reads clearly.")),
        (t("Wydanie i rozwój", "Release and growth"),
         t("Projekt trafia do sklepu, na GitHuba albo pod własny adres, a kolejne aktualizacje powstają na podstawie realnego feedbacku.",
           "The project lands in a store, on GitHub or at its own address, and updates follow from real feedback.")),
    ]
    rules = [
        (t("Konkret zamiast obietnic", "Substance over promises"),
         t("Każda aplikacja i strona robi jedną rzecz dobrze, zamiast udawać kombajn do wszystkiego.",
           "Every app and site does one thing well instead of pretending to do everything."),
         t("1 CEL = 1 NARZĘDZIE", "1 GOAL = 1 TOOL")),
        (t("Szanuję Twój ekran i czas", "I respect your screen and time"),
         t("Czysty interfejs i szybkie ładowanie, bez nachalnych okienek co dwa kliknięcia.",
           "A clean interface and fast loading, with no pushy pop-ups every other click."),
         t("0 WYSKAKUJĄCYCH OKIENEK", "0 POP-UPS")),
        (t("Bezpośredni kontakt z twórcą", "Straight to the maker"),
         t("Gdy zgłaszasz błąd albo podrzucasz pomysł na funkcję, piszesz prosto do osoby, która napisała kod, a nie do bota na infolinii.",
           "When you report a bug or suggest a feature, you write to the person who wrote the code, not to a support bot."),
         "100% INDIE"),
    ]
    mail = f'<a href="mailto:{MAIL}">{MAIL}</a>'
    faq = [
        (t("Gdzie mogę pobrać aplikacje huSk?", "Where can I get huSk apps?"),
         t("Projekty przeglądarkowe działają od razu z linków na tej stronie, bez instalacji. Marioosh & Darioosh i Organize ROMs są na GitHubie. Drive Deck pobierzesz jako plik APK z wydań na GitHubie. Kod Paczki jest w fazie beta. Gdy aplikacja trafi do Google Play, link pojawi się na liście.",
           "Browser projects run straight from the links on this page, with nothing to install. Marioosh & Darioosh and Organize ROMs are on GitHub. Drive Deck is an APK download from its GitHub releases. Kod Paczki is in beta. Once an app reaches Google Play, its link will appear on the list.").replace("&", "&amp;")),
        (t("Czy aplikacje są darmowe?", "Are the apps free?"),
         t("Większość narzędzi udostępniam za darmo albo w prostym, przejrzystym modelu bez ukrytych pułapek. Opis każdego projektu mówi, na jakim jest etapie.",
           "Most tools are free or use a simple, transparent model with no hidden traps. Each project’s description says what stage it is at.")),
        (t("Znalazłem błąd albo mam pomysł na funkcję. Gdzie napisać?", "I found a bug or have a feature idea. Where do I write?"),
         t(f"Najprościej wysłać maila na {mail} albo otworzyć zgłoszenie na <a href=\"{GITHUB}\">GitHubie</a>. Czytam wszystko osobiście.",
           f"The easiest way is to email {mail} or open an issue on <a href=\"{GITHUB}\">GitHub</a>. I read everything myself.")),
        (t("Czy wykonujesz też strony internetowe na zamówienie?", "Do you also build websites to order?"),
         t("Jeśli podoba Ci się ten styl, prosty, szybki i dopracowany technicznie, napisz, czego potrzebujesz. Jeśli temat jest ciekawy i mam wolne okienko, pogadamy o szczegółach.",
           "If you like this style, simple, fast and technically polished, tell me what you need. If the topic is interesting and I have a free slot, we’ll talk details.")),
    ]
    steps_h = "".join(f'<li><i class="dot"></i><span class="n">{i:02d}</span><h3>{a}</h3><p>{b}</p></li>\n' for i, (a, b) in enumerate(steps, 1))
    rules_h = "".join(f'<div class="row rule"><h3>{a}</h3><p>{b}</p><span class="measure">{c}</span></div>\n' for a, b, c in rules)
    faq_h = "".join(
        f'<div class="q"><h3><button type="button" aria-expanded="true" aria-controls="a{i}" id="q{i}">{q}<i class="plus" aria-hidden="true"></i></button></h3>'
        f'<div class="a" id="a{i}" role="region" aria-labelledby="q{i}"><p>{a}</p></div></div>\n' for i, (q, a) in enumerate(faq, 1))
    title = t("huSk Labs: sprytne aplikacje i strony", "huSk Labs: clever apps and websites")
    desc = t("Autorskie aplikacje, gry i strony internetowe z niezależnej pracowni huSk. Konkret, który działa od pierwszego kliknięcia.",
             "Apps, games and websites from huSk, an independent workshop. Useful things that work from the first click.")
    return (head(title, desc, root, path, other) + header(root, "", "en/" if LANG == "pl" else "../") + f"""<main id="main">
<section class="hero wrap">
<p class="label with-sq" data-scramble><i class="sq pulse"></i>{t('HUSK LABS · AKTYWNE WYDANIA', 'HUSK LABS · ACTIVE RELEASES')}</p>
<h1>{h1}</h1>
<div class="hero-row">
<p class="lead">{t('Tworzę autorskie narzędzia, gry, aplikacje mobilne i strony internetowe, prosto z nocnego stanowiska pracy. Zero korporacyjnego nadęcia, zbędnych ekranów i funkcji, których nikt nie używa. <strong>Tylko konkret, który działa od pierwszego kliknięcia.</strong>', 'I make my own tools, games, mobile apps and websites, straight from a night-time desk. No corporate posturing, no needless screens, no features nobody uses. <strong>Just useful things that work from the first click.</strong>')}</p>
<div class="hero-cta"><div class="btns"><a class="btn" href="#aplikacje">{t('Zobacz aplikacje', 'See the apps')}</a><a class="btn ghost" href="#strony">{t('Zrealizowane strony', 'Browse the sites')}</a></div>
<p class="tech">Android · Windows · Web · Open Source · {t('Polska / Global', 'Poland / Global')}</p></div>
</div>
</section>
{lab(root)}
<section class="sec wrap" id="aplikacje">
{label('01', t('APLIKACJE', 'APPS'))}
<h2>{t('Narzędzia i gry na Twój sprzęt.', 'Tools and games for your devices.')}</h2>
<div class="rows">
{apps()}</div>
</section>
<section class="sec wrap" id="strony">
{label('02', t('STRONY I WEB', 'SITES AND WEB'))}
<h2>{t('Rzeczy, które działają w przeglądarce.', 'Things that run in your browser.')}</h2>
<div class="rows">
{webs(root)}</div>
</section>
<section class="sec wrap" id="proces">
{label('03', t('PROCES', 'PROCESS'))}
<h2>{t('Od irytującego problemu do gotowego narzędzia.', 'From an annoying problem to a finished tool.')}</h2>
<ol class="axis" id="axis">
{steps_h}</ol>
</section>
<section class="sec wrap" id="zasady">
{label('04', t('ZASADY', 'PRINCIPLES'))}
<h2>{t('Zero zbędnego szumu.', 'Zero unnecessary noise.')}</h2>
<div class="rows">
{rules_h}</div>
</section>
<section class="sec wrap" id="faq">
<div class="faq">
<div class="faq-h">{label('05', t('PYTANIA', 'QUESTIONS'))}
<h2>{t('Krótko i na temat.', 'Short and to the point.')}</h2></div>
<div class="faq-l">
{faq_h}</div>
</div>
</section>
<section class="cta" id="kontakt">
<div class="wrap">
<h2>{t('Masz pomysł albo chcesz pogadać o projekcie?', 'Got an idea or want to talk about a project?')}</h2>
<div class="cta-row"><p>{t('Aplikacja ma błąd, brakuje Ci konkretnej funkcji albo chcesz rzucić okiem na zaplecze? Napisz prosto do mnie.', 'Hit a bug, missing a feature, or want a look behind the scenes? Write straight to me.')}</p>
<a class="btn inv" href="mailto:{MAIL}">{t('Napisz:', 'Write to')} {MAIL}</a></div>
</div>
</section>
</main>
""" + footer(root, "", privacy))


def privacy_page():
    root = "../" if LANG == "pl" else "../../"
    path, other = ("/privacy/", "/en/privacy/") if LANG == "pl" else ("/en/privacy/", "/privacy/")
    switch = "../en/privacy/" if LANG == "pl" else "../../privacy/"
    a = lambda url, txt: f'<a href="{url}">{txt}</a>'
    kod = a("https://husk007.github.io/op-garmin-site/privacy-policy.html", t("osobną politykę prywatności", "its own privacy policy"))
    gh = a("https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement", t("polityka prywatności GitHuba", "GitHub’s privacy statement"))
    secs = [
        (t("Kto odpowiada za dane", "Who is responsible"),
         [t(f"Tę stronę i wymienione na niej projekty prowadzi huSk. W sprawach prywatności pisz na {a('mailto:' + MAIL, MAIL)}.",
            f"This site and the projects listed on it are run by huSk. For privacy matters, write to {a('mailto:' + MAIL, MAIL)}.")]),
        (t("Ta strona", "This website"),
         [t("Strona nie ma formularzy. Kroje pisma i grafiki są serwowane z tego samego adresu co strona. Reklamy i statystyki opisuje następna część.",
            "This site has no forms. Fonts and images are served from the same address as the site. Ads and analytics are covered in the next section."),
          t(f"Strona działa na GitHub Pages. GitHub może zapisywać adres IP odwiedzających ze względów bezpieczeństwa. Szczegóły opisuje {gh}.",
            f"The site is hosted on GitHub Pages. GitHub may log visitors’ IP addresses for security purposes. See {gh} for details."),
          t("Jeśli napiszesz maila, użyję Twojego adresu i treści wiadomości tylko po to, żeby odpowiedzieć i załatwić sprawę.",
            "If you email me, I will use your address and message only to reply and deal with your request.")]),
        (t("Reklamy i statystyki Google", "Google ads and analytics"),
         [t("Strony pod adresem husk-labs.com, także projekty przeglądarkowe, mogą wyświetlać reklamy Google AdSense i używać Google Analytics do liczenia odwiedzin. Quiz o Harrym Potterze i MULTIWERSUM Wiki nie mają reklam. Ekrany trwającej gry w quizach są bez reklam i bez statystyk.",
            "Pages on husk-labs.com, including the browser projects, may show Google AdSense ads and use Google Analytics to count visits. The Harry Potter quiz and MULTIWERSUM Wiki have no ads. Screens of a quiz game in progress have neither ads nor analytics."),
          t("Google i jego partnerzy otrzymują przy tym adres IP, adres odwiedzanej strony oraz dane o przeglądarce i urządzeniu. Mogą używać plików cookie i podobnych identyfikatorów, żeby dobierać reklamy na podstawie odwiedzin na tej i innych stronach, mierzyć ich skuteczność i zapobiegać nadużyciom.",
            "Google and its partners receive your IP address, the address of the page you visit and details of your browser and device. They may use cookies and similar identifiers to choose ads based on your visits to this and other websites, measure their performance and prevent abuse."),
          t("W Europejskim Obszarze Gospodarczym, Wielkiej Brytanii i Szwajcarii pliki cookie do reklam i statystyk wymagają Twojej zgody. Bez niej Google Analytics nie zapisuje niczego w przeglądarce i dostaje tylko ograniczone sygnały o wizycie. Zgodę możesz w każdej chwili wycofać w ustawieniach prywatności wyświetlanych na stronie albo usuwając jej pliki cookie.",
            "In the European Economic Area, the UK and Switzerland, cookies for ads and analytics require your consent. Without it, Google Analytics stores nothing in your browser and receives only limited signals about the visit. You can withdraw consent at any time in the privacy settings shown on the page or by deleting the site’s cookies."),
          t('Na stronach bez reklam o zgodę na statystyki pyta osobny pasek. Decyzja jest wspólna dla tych stron, zostaje w pamięci przeglądarki i jest ważna rok. <button type="button" class="btn small" data-ustawienia-statystyk>Ustawienia statystyk</button>',
            'On pages without ads, a separate bar asks for your consent to analytics. Your choice applies to all of those pages, is kept in your browser and lasts one year. <button type="button" class="btn small" data-ustawienia-statystyk>Analytics settings</button>'),
          t("MatKonkurs i OrlikPay liczą odwiedziny przez Google Analytics dopiero po Twojej zgodzie. Tag działa w osobnej ramce i nie dostaje wyników, nazwisk, kwot ani danych konta. Decyzję zmienisz przyciskiem „Ustawienia statystyk”. MatKonkurs nie ma reklam, a w OrlikPay są one tylko na publicznej stronie udostępnionej przez organizatora.",
            "MatKonkurs and OrlikPay count visits with Google Analytics only after you consent. The tag runs in a separate frame and receives no results, names, amounts or account data. You can change your choice with the “Ustawienia statystyk” button. MatKonkurs has no ads; OrlikPay shows them only on the public page shared by an organiser."),
          t(f"Reklamy spersonalizowane możesz też wyłączyć w {a('https://myadcenter.google.com/', 'Centrum reklam Google')}. Więcej: {a('https://policies.google.com/technologies/partner-sites?hl=pl', 'jak Google używa danych ze stron partnerów')}.",
            f"You can also turn off personalised ads in {a('https://myadcenter.google.com/', 'Google’s My Ad Center')}. More: {a('https://policies.google.com/technologies/partner-sites?hl=en', 'how Google uses data from partner sites')}.")]),
        ("Kod Paczki",
         [t(f"Aplikacja ma {kod}, która opisuje dostęp do powiadomień i SMS-ów oraz synchronizację z zegarkiem.",
            f"The app has {kod}, covering access to notifications and text messages and syncing with a watch.")]),
        (t("Projekty przeglądarkowe i gry", "Browser projects and games"),
         [t("Projekty nie wymagają kont. Ustawienia, rekordy i zapisy gry, jeśli dany projekt je ma, zostają w pamięci Twojej przeglądarki. Usuniesz je, czyszcząc dane strony.",
            "The projects need no accounts. Settings, high scores and saved games, where a project has them, stay in your browser’s storage. Clear the site data to remove them."),
          t("Świąteczny quiz i Quiz o Harrym Potterze łączą telefony graczy przez publiczne serwery MQTT. Imiona i odpowiedzi są szyfrowane kluczem z kodu gry. Kto zna kod, może dołączyć, więc nie podawaj w grze poufnych danych.",
            "Christmas Quiz and Harry Potter Quiz connect players’ phones through public MQTT servers. Names and answers are encrypted with a key derived from the game code. Anyone with the code can join, so don’t enter confidential data."),
          t("Etno Planszówki pobierają kroje pisma z Google Fonts, więc serwery Google otrzymują adres IP Twojego urządzenia.",
            "Etno Planszówki loads its typefaces from Google Fonts, so Google’s servers receive your device’s IP address."),
          t("MULTIWERSUM Wiki pobiera opisy z Wikipedii, ich tłumaczenia z Tłumacza Google, a ilustracje z serwisów podanych przy profilach. Te serwisy otrzymują adres IP Twojego urządzenia, a Wikipedia i Google także treść zapytania.",
            "MULTIWERSUM Wiki loads descriptions from Wikipedia, their translations from Google Translate and images from the sites credited on each profile. Those services receive your device’s IP address, and Wikipedia and Google also receive the query itself.")]),
        ("Organize ROMs",
         [t("Program działa na Twoim komputerze. Jeśli podasz własny klucz API, wysyła zapytania o tytuły gier do serwisu TheGamesDB, żeby pobrać ich opisy.",
            "The program runs on your computer. If you provide your own API key, it sends game titles to TheGamesDB to fetch their descriptions.")]),
        (t("Twoje prawa", "Your rights"),
         [t("Możesz poprosić o dostęp do swoich danych, ich poprawienie lub usunięcie. Masz też prawo do skargi do Prezesa Urzędu Ochrony Danych Osobowych.",
            "You can ask to access, correct or delete your data. You also have the right to complain to the Polish data protection authority (UODO) or the authority in your own country.")]),
        (t("Zmiany", "Changes"),
         [t("Gdy zmieni się sposób działania któregoś projektu, zaktualizuję tę stronę i datę u góry.",
            "If the way a project works changes, I will update this page and the date at the top.")]),
    ]
    body = "".join(f"<section><h2>{h}</h2>{''.join(f'<p>{x}</p>' for x in ps)}</section>\n" for h, ps in secs)
    title = t("Polityka prywatności | huSk Labs", "Privacy policy | huSk Labs")
    desc = t("Jakie dane przetwarza strona huSk Labs i projekty huSk.", "What data the huSk Labs website and huSk projects process.")
    return (head(title, desc, root, path, other) + header(root, "../", switch) + f"""<main id="main" class="wrap legal">
<p class="label" data-scramble>{t('OBOWIĄZUJE OD 30.12.2026', 'EFFECTIVE 30 DECEMBER 2026')}</p>
<h1>{t('Polityka prywatności', 'Privacy policy')}</h1>
{body}</main>
""" + footer(root, "../", "./"))


for LANG in ("pl", "en"):
    base = ROOT if LANG == "pl" else ROOT / "en"
    (base / "privacy").mkdir(parents=True, exist_ok=True)
    (base / "index.html").write_text(home_page(), encoding="utf-8")
    (base / "privacy/index.html").write_text(privacy_page(), encoding="utf-8")
print("OK: index.html, privacy/, en/, en/privacy/")
