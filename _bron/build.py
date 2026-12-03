#!/usr/bin/env python3
"""Bouwt escortkeurmerk.nl als statische site.
  python3 build.py            -> dist/     (productie, root-absolute links)
  python3 build.py voorbeeld  -> preview/  (relatieve links voor de voorvertoning)
"""
import json, re, sys, shutil, pathlib, html

ROOT = pathlib.Path(__file__).parent
VOORBEELD = len(sys.argv) > 1 and sys.argv[1] == "voorbeeld"
UIT = ROOT / ("preview" if VOORBEELD else "dist")
BASIS = "https://escortkeurmerk.nl"

PROVINCIES_ALLE = [
 ("Groningen", [("Groningen","/groningen/"),("Delfzijl","/delfzijl/"),("Hoogezand-Sappemeer","/Hoogezand-Sappemeer/")]),
 ("Friesland", [("Leeuwarden","/leeuwarden/"),("Heerenveen","/Heerenveen/"),("Sneek","/Sneek/"),("Drachten","/Drachten/"),("Harlingen","/Harlingen/")]),
 ("Drenthe", [("Assen","/assen/"),("Emmen","/Emmen/"),("Hoogeveen","/Hoogeveen/"),("Meppel","/Meppel/"),("Coevorden","/coevorden/")]),
 ("Overijssel", [("Zwolle","/zwolle/"),("Deventer","/deventer/"),("Enschede","/enschede/"),("Hengelo","/hengelo/"),("Almelo","/almelo/")]),
 ("Flevoland", [("Almere","/almere/"),("Lelystad","/Lelystad/"),("Dronten","/Dronten/"),("Emmeloord","/emmeloord/"),("Zeewolde","/Zeewolde/")]),
 ("Gelderland", [("Arnhem","/arnhem/"),("Nijmegen","/Nijmegen/"),("Apeldoorn","/Apeldoorn/"),("Ede","/ede/"),("Doetinchem","/Doetinchem/")]),
 ("Utrecht", [("Utrecht","/utrecht/"),("Amersfoort","/Amersfoort/"),("Veenendaal","/veenendaal"),("Nieuwegein","/Nieuwegein/"),("Zeist","/Zeist/")]),
 ("Noord-Holland", [("Amsterdam","/amsterdam/",3),("Haarlem","/Haarlem/"),("Zaanstad","/zaanstad/"),("Alkmaar","/alkmaar/"),("Haarlemmermeer","/haarlemmermeer/")]),
 ("Zuid-Holland", [("Rotterdam","/rotterdam/"),("Den Haag","/den-haag/")]),
 ("Zeeland", [("Middelburg","/middelburg/"),("Vlissingen","/vlissingen/"),("Goes","/goes/"),("Terneuzen","/terneuzen/"),("Hulst","/hulst/")]),
 ("Noord-Brabant", [("Eindhoven","/eindhoven/"),("Tilburg","/tilburg/"),("Breda","/Breda/"),("Den Bosch","/Den-bosch/"),("Helmond","/helmond/")]),
 ("Limburg", [("Maastricht","/Maastricht/"),("Venlo","/venlo/"),("Sittard-Geleen","/Sittard-Geleen/"),("Heerlen","/Heerlen/"),("Roermond","/roermond/")]),
]

BUREAUS = [
 ("Pretty Women Escort", "/pretty-women-escort/", "Escortbureau", "Amsterdam", "b1", "P"),
 ("Erotic Massage Amsterdam", "/erotic-massage-amsterdam/", "Massage aan huis en in hotel", "Amsterdam", "b2", "E"),
 ("Desire Escorts", "/desire-escorts/", "Escortbureau", "Amsterdam", "b4", "D"),
]

VINK = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="#0E3B39"/><path d="M7 12.5l3.2 3.2L17 8.8" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

from steden import STEDEN
PROVINCIES = [(n, [s for s in st if s[1] in STEDEN]) for n, st in PROVINCIES_ALLE]
OVERGESLAGEN = [s[1] for _, st in PROVINCIES_ALLE for s in st if s[1] not in STEDEN]

def provincies_html():
    uit = []
    for naam, steden in PROVINCIES:
        rijen = []
        for s in steden:
            extra = f"<small>{s[2]} {'bureau' if s[2]==1 else 'bureaus'}</small>" if len(s) > 2 else ""
            rijen.append(f'<li><a href="{s[1]}">{s[0]}{extra}</a></li>')
        uit.append(f'<div class="provincie"><h3>{naam}</h3><ul>{"".join(rijen)}</ul></div>')
    return "\n".join(uit)

def opties_html():
    alle = sorted((s for _, st in PROVINCIES for s in st), key=lambda s: s[0])
    return "".join(f'<option value="{s[1]}">{s[0]}</option>' for s in alle)

def beeld(n, u, l):
    slug = u.strip("/")
    if (ROOT / "bureaus" / f"{slug}.webp").exists():
        return f'<div class="bureau-beeld foto"><img src="/assets/bureaus/{slug}.webp" alt="Schermafbeelding van de website van {n}" width="900" height="540" loading="lazy"></div>'
    return f'<div class="bureau-beeld" aria-hidden="true">{l}</div>'
def kaart(n, u, t, s, k, l):
    return (f'<a class="bureau {k}" href="{u}">{beeld(n, u, l)}'
            f'<div class="bureau-tekst"><span class="label">{VINK}Keurmerk</span><h3>{n}</h3><span>{t}, {s}</span></div></a>')
def bureaus_html():
    return "\n".join(kaart(*x) for x in BUREAUS)

# ---------- bron: de goedgekeurde homepage ----------
bron = (ROOT / "index.html").read_text(encoding="utf-8")
css = re.search(r"<style>(.*?)</style>", bron, re.S).group(1)
kop = re.search(r'<header class="kop">.*?</header>', bron, re.S).group(0)
voet = re.search(r'<footer class="voet">.*?</footer>', bron, re.S).group(0)

css += """
/* vervolgpagina's */
.paginakop{background:var(--petrol);color:#EFF6F4;position:relative;overflow:hidden}
.paginakop::before{content:"";position:absolute;right:-120px;top:-160px;width:420px;height:420px;border-radius:50%;
  background:repeating-radial-gradient(circle,transparent 0 9px,rgba(194,154,85,.3) 9px 10px)}
.paginakop .wrap{position:relative;padding-top:40px;padding-bottom:52px;display:grid;gap:16px}
.paginakop h1{font-size:clamp(2rem,5.2vw,3.4rem);max-width:20ch}
.paginakop p{max-width:60ch;font-size:1.1rem;color:#CFE2DE}
.kruimel{font-size:.9rem;display:flex;flex-wrap:wrap;gap:6px;list-style:none;margin:0;padding:0;color:#B9CDC9}
.kruimel li+li::before{content:"/";margin-right:6px;opacity:.6}
.kruimel a{text-underline-offset:4px}
.tekst{max-width:70ch;display:grid;gap:18px}
.tekst h2{font-size:clamp(1.55rem,3.4vw,2.1rem);margin-top:26px}
.tekst h3{margin-top:10px}
.tekst ul,.tekst ol{margin:0;padding-left:1.2em;display:grid;gap:8px}
.tekst a{text-underline-offset:4px;text-decoration-color:var(--roos);text-decoration-thickness:2px}
.kern{background:var(--wit);border-left:4px solid var(--roos);border-radius:0 16px 16px 0;padding:20px 22px;font-size:1.08rem}
.punten{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));max-width:none}
.punt{background:var(--wit);border:1px solid var(--lijn);border-radius:20px;padding:22px;display:grid;gap:8px;align-content:start}
.punt p{color:var(--inkt-zacht)}
.bron{font-size:.92rem;color:var(--inkt-zacht)}
.bijgewerkt{font-size:.9rem;color:var(--inkt-zacht)}
.blog h2{font-size:1.35rem;line-height:1.25}
.bronnen{font-size:.95rem}
.bronnen a{overflow-wrap:anywhere}
.formulier{display:grid;gap:16px;max-width:560px;margin:8px 0 12px;padding:22px;background:var(--wit);border:1px solid var(--lijn);border-radius:18px}
.formulier p{margin:0}
.veld{display:grid;gap:6px}
.veld label{font-weight:600}
.veld label span{font-weight:400;color:var(--inkt-zacht)}
.veld input,.veld textarea{width:100%;min-height:48px;padding:10px 14px;border:1px solid #8C8494;border-radius:10px;font:400 1rem var(--body);color:var(--inkt);background:#fff}
.veld textarea{resize:vertical}
.veld input:focus-visible,.veld textarea:focus-visible{outline:3px solid var(--roos);outline-offset:1px}
.veld small,.klein{font-size:.9rem;color:var(--inkt-zacht)}
.valkuil{position:absolute;left:-9999px}
.banner{margin-top:26px;padding-top:26px;border-top:1px solid var(--lijn);align-items:start}
.banner-info{display:grid;gap:10px;min-width:0;justify-items:start}
.banner-info .code{width:100%}
.banner-beeld.donker{background:var(--petrol-diep)}
.banner-beeld img{max-width:100%;height:auto}
.codelabel{font-weight:600;margin-top:6px}
.tekst code{font-size:.92em;background:var(--papier);padding:2px 6px;border-radius:6px}
.bureau-beeld.foto{background:var(--petrol-diep);padding:0}
.bureau-beeld.foto::before,.bureau-beeld.foto::after{content:none}
.bureau-beeld.foto{position:relative;overflow:hidden;display:block;width:100%}
.bureau-beeld.foto img{position:absolute;inset:0;width:100%;height:100%;max-width:none;object-fit:cover;object-position:top left;display:block}
.bureau{min-width:0}
.bureau-tekst{min-width:0}
.bureau-tekst h3,.bureau-tekst span{overflow-wrap:anywhere}
.profielbeeld{max-width:560px;border-radius:18px;border:1px solid var(--lijn);display:block;height:auto;margin:6px 0 4px}
.formfout{padding:12px 14px;border-radius:10px;background:var(--roos-zacht);color:#5A0F25;font-weight:600}
.bureaus{grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr))}
.stedenrij{display:flex;flex-wrap:wrap;gap:8px}
.stedenrij a{background:var(--wit);border:1px solid var(--lijn);border-radius:999px;padding:6px 14px;text-decoration:none;font-size:.95rem}
.stedenrij a:hover{border-color:var(--petrol)}
.gegevens{border-collapse:collapse;width:100%;max-width:520px;table-layout:fixed}\n.gegevens td{overflow-wrap:anywhere}
.gegevens th,.gegevens td{text-align:left;padding:10px 0;border-bottom:1px solid var(--lijn);vertical-align:top}
.gegevens th{font-weight:600;width:46%;padding-right:14px}
.tarief{background:var(--wit);border:1px solid var(--lijn);border-radius:26px;padding:30px 26px;display:grid;gap:16px;max-width:560px}
.tarief .prijs{font-family:var(--display);font-size:3.4rem;line-height:1;color:var(--petrol)}
.tarief .prijs small{font-family:var(--body);font-size:1rem;color:var(--inkt-zacht);margin-left:6px}
.tarief ul{margin:0;padding:0;list-style:none;display:grid;gap:10px}
.tarief li{display:grid;grid-template-columns:22px 1fr;gap:10px;align-items:start}
.tarief li svg{width:22px;height:22px;margin-top:3px}
.banner{display:grid;gap:18px;align-items:start;max-width:none}
.banner-beeld{background:var(--wit);border:1px solid var(--lijn);border-radius:20px;padding:22px;display:grid;place-items:center}
.banner-beeld img{max-width:100%;height:auto}
.code{background:var(--petrol-diep);color:#EAF2F0;border-radius:16px;padding:18px;font:500 .88rem/1.55 ui-monospace,Menlo,Consolas,monospace;overflow-x:auto;white-space:pre-wrap;word-break:break-word;margin:0}
.kopieer{justify-self:start}
@media(min-width:760px){.banner{grid-template-columns:220px 1fr}}
"""

HOOFD = """<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titel}</title>
<meta name="description" content="{beschrijving}">
<link rel="canonical" href="{canoniek}">
<meta property="og:type" content="{ogtype}">
<meta property="og:locale" content="nl_NL">
<meta property="og:site_name" content="Escort Keurmerk">
<meta property="og:title" content="{titel}">
<meta property="og:image" content="https://escortkeurmerk.nl/assets/banners/keurmerk-rond.png">
<meta name="twitter:card" content="summary">
<meta property="og:description" content="{beschrijving}">
<meta property="og:url" content="{canoniek}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Gloock&family=Hanken+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
<script type="application/ld+json">{schema}</script>
</head>
<body>
"""

WACHT = """<script>document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href^='/']");if(a)e.preventDefault();});</script>"""

def faq_schema(vragen):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": v, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
        for v, a in vragen]}

def faq_html(vragen):
    return '<div class="vragen">' + "".join(
        f"<details{' open' if i == 0 else ''}><summary>{v}</summary><p>{a}</p></details>"
        for i, (v, a) in enumerate(vragen)) + "</div>"

def pagina(pad, titel, beschrijving, h1, inleiding, inhoud, vragen=None, extra_schema=None, bijgewerkt="25 november 2026"):
    canoniek = BASIS + pad
    if len(titel) > 60 and titel.endswith(" | Escort Keurmerk"): titel = titel[:-len(" | Escort Keurmerk")]
    if len(titel) > 60 or len(beschrijving) > 160: print("LET OP lengte:", pad, len(titel), len(beschrijving))
    graaf = [
        {"@type": "WebPage", "@id": canoniek + "#pagina", "url": canoniek, "name": titel, "description": beschrijving,
         "inLanguage": "nl-NL", "dateModified": "@@ISO@@",
         "isPartOf": {"@id": BASIS + "/#website"}, "publisher": {"@id": BASIS + "/#organisatie"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASIS + "/"},
            {"@type": "ListItem", "position": 2, "name": h1, "item": canoniek}]},
    ]
    if pad in STEDEN or pad == "/het-escort-keurmerk/":
        graaf.append({"@type": "Article", "headline": titel, "description": beschrijving, "inLanguage": "nl-NL",
                      "dateModified": "@@ISO@@", "mainEntityOfPage": canoniek,
                      "author": {"@id": BASIS + "/#organisatie"}, "publisher": {"@id": BASIS + "/#organisatie"}})
    if vragen: graaf.append(faq_schema(vragen))
    if extra_schema: graaf.append(extra_schema)
    schema = json.dumps({"@context": "https://schema.org", "@graph": graaf}, ensure_ascii=False)
    lijf = f"""{kop}
<main>
<section class="paginakop"><div class="wrap">
  <ol class="kruimel" aria-label="Kruimelpad"><li><a href="/">Home</a></li><li>{h1}</li></ol>
  <h1>{h1}</h1>
  <p>{inleiding}</p>
</div></section>
{inhoud}
{('<section class="band wit" id="vragen"><div class="wrap"><div class="intro"><h2>Veelgestelde vragen</h2></div>' + faq_html(vragen) + '</div></section>') if vragen else ''}
<section class="band"><div class="wrap"><p class="bijgewerkt">Laatst bijgewerkt: @@NL@@</p></div></section>
</main>
{voet}
</body>
</html>
"""
    return HOOFD.format(titel=html.escape(titel), beschrijving=html.escape(beschrijving), canoniek=canoniek,
                        ogtype="article", schema=schema) + lijf

PAGINAS = {}

# ---------- Het keurmerk ----------
vragen_keurmerk = [
 ("Is het Escort Keurmerk een keurmerk van de overheid?",
  "Nee. Escort Keurmerk is een particulier initiatief uit de branche. De vergunning zelf wordt verleend door de gemeente, en de gemeente houdt daar ook toezicht op."),
 ("Heeft elk escortbureau in Nederland een vergunning nodig?",
  "Wie een seksbedrijf wil exploiteren, waaronder een escortbedrijf, vraagt een exploitatievergunning aan bij de gemeente waar het bedrijf gevestigd is. De regels staan in de Algemene Plaatselijke Verordening (APV) en verschillen per gemeente. Op onze stadspagina's lees je wat er per gemeente geldt."),
 ("Wat kan ik doen als ik twijfel of een escort vrijwillig werkt?",
  "Ga niet door met de afspraak en meld je vermoeden. Dat kan anoniem bij Meld Misdaad Anoniem via 0800-7000. Bij direct gevaar bel je 112."),
 ("Wat kost het keurmerk voor een bureau?",
  'Een vermelding kost € 25 per maand, exclusief btw. Meer lees je op de pagina <a href="/tarieven/">Tarieven</a>.'),
]
PAGINAS["/het-escort-keurmerk/"] = pagina(
 "/het-escort-keurmerk/",
 "Het Escort Keurmerk: wat het is en waar het voor staat",
 "Het Escort Keurmerk is voor escortbureaus die met een vergunning en netjes werken. Lees waar een bureau met keurmerk voor staat en hoe de vergunning werkt.",
 "Het Escort Keurmerk",
 "Een herkenbaar teken voor escortbureaus die met een vergunning werken en goed omgaan met hun klanten en hun escorts.",
 f"""
<section class="band"><div class="wrap"><div class="tekst">
  <p class="kern">Escort Keurmerk is een keurmerk voor escortbureaus in Nederland die een vergunning hebben en netjes werken. Voor klanten is het een snelle manier om een legaal en betrouwbaar bureau te vinden. Voor bureaus is het een manier om te laten zien dat ze hun zaken op orde hebben.</p>

  <h2>Waarom er een keurmerk is</h2>
  <p>Escortservice is in Nederland legaal. Veel dames en heren doen dit werk vrijwillig en met plezier, vaak naast een studie of een gewone baan. Ze vinden het werk spannend, verdienen er graag iets mee bij en doen hun best om het hun klanten naar de zin te maken.</p>
  <p>Tegelijk zijn er aanbieders die zonder vergunning werken, of waar een escort haar verdiensten moet afdragen aan iemand die haar uitbuit. Als klant zie je dat verschil niet aan een advertentie. Het keurmerk maakt dat onderscheid zichtbaar.</p>

  <h2>Waar een bureau met keurmerk voor staat</h2>
</div>
<div class="punten" style="margin-top:22px">
  <div class="punt"><h3>Een geldige vergunning</h3><p>Het bureau werkt met een vergunning van de gemeente en is daar open over tegenover klanten.</p></div>
  <div class="punt"><h3>Vrijwillig werk</h3><p>Escorts kiezen zelf voor dit werk, bepalen hun eigen grenzen en mogen een afspraak of een verzoek weigeren.</p></div>
  <div class="punt"><h3>Eigen inkomsten</h3><p>De escort neemt zelf het afgesproken bedrag in ontvangst en hoeft dat niet voor de date af te dragen.</p></div>
  <div class="punt"><h3>Veilig werken</h3><p>Intiem contact is altijd met condoom. Escorts laten zich regelmatig medisch controleren, inclusief een soa-test.</p></div>
  <div class="punt"><h3>Duidelijke afspraken</h3><p>Het bedrag en de wensen worden vooraf besproken. Er komen achteraf geen verrassingen bij.</p></div>
</div>
<div class="tekst" style="margin-top:22px">
  <h2>Hoe de vergunning in Nederland werkt</h2>
  <p>In 2000 is het bordeelverbod uit het Wetboek van Strafrecht geschrapt. Sindsdien regelen gemeenten de seksbranche zelf, in hun Algemene Plaatselijke Verordening (APV). Een ondernemer vraagt de exploitatievergunning aan bij de gemeente waar het bedrijf gevestigd is.</p>
  <p>De regels zijn niet overal hetzelfde. Gemeenten bepalen zelf welke eisen ze aan een escortbedrijf stellen, hoeveel vergunningen ze verlenen en hoe ze controleren. Daarom hebben we per stad een eigen pagina met de lokale regels.</p>
  <p>Jarenlang is gewerkt aan één landelijke wet, de Wet regulering sekswerk, die in januari 2021 is ingediend. In een Kamerbrief van 3 april 2026 heeft het kabinet laten weten dat die wet niet wordt voortgezet. Het kabinet werkt nu aan losse maatregelen, zoals een minimumleeftijd van 21 jaar. De gemeente blijft dus het aanspreekpunt.</p>
  <p class="bron">Bronnen: <a href="https://ondernemersplein.overheid.nl/bedrijf-starten/startsituaties/stappenplan-seksbedrijf-starten-of-overnemen/" rel="noopener">Ondernemersplein, stappenplan seksbedrijf starten</a> en <a href="https://hetccv.nl/themas/integraal-veiligheidsbeleid/sekswerkbeleid/achtergrond-sekswerkbeleid/" rel="noopener">Het CCV, achtergrond Wet regulering sekswerk</a>.</p>

  <h2>Wat het keurmerk niet is</h2>
  <p>Escort Keurmerk is geen overheidsinstantie en vervangt het toezicht van de gemeente niet. Het is een initiatief uit de branche zelf. Heb je een slechte ervaring met een aangesloten bureau, laat het ons dan weten via de <a href="/contact/">contactpagina</a>.</p>

  <h2>Zo gebruik je het keurmerk</h2>
  <ol>
    <li>Zoek in het <a href="/overzicht/">bureau-overzicht</a> of kies je stad.</li>
    <li>Lees het profiel van het bureau: werkgebied, openingstijden en afspraken.</li>
    <li>Neem rechtstreeks contact op met het bureau en bespreek vooraf je wensen en het bedrag.</li>
  </ol>
</div></div></section>
""", vragen_keurmerk)

# ---------- Voor escortbureaus ----------
vragen_bureaus = [
 ("Welke bureaus kunnen zich aanmelden?",
  "Escortbureaus en aanverwante bedrijven, zoals massage aan huis, die in Nederland met een geldige vergunning werken en de uitgangspunten van het keurmerk onderschrijven."),
 ("Kan ik me aanmelden als zelfstandig werkende escort?",
  'Neem hiervoor contact met ons op via de <a href="/contact/">contactpagina</a>. Welke regels voor zelfstandigen gelden, verschilt per gemeente.'),
 ("In welke steden kan mijn bureau vermeld worden?",
  "In de steden waar je bureau werkt. Het overzicht is ingedeeld per provincie en stad, van Groningen tot Maastricht."),
 ("Wat kost deelname?",
  'Een vermelding kost € 25 per maand, exclusief btw. Meer lees je op de pagina <a href="/tarieven/">Tarieven</a>.'),
]
PAGINAS["/voor-escort-bureaus/"] = pagina(
 "/voor-escort-bureaus/",
 "Escort Keurmerk voor je bureau: voordelen en aanmelden",
 "Heb je een escortbureau met vergunning? Met het Escort Keurmerk laat je klanten zien dat je legaal en netjes werkt. Lees wat het oplevert en hoe je je aanmeldt.",
 "Voor escortbureaus",
 "Laat klanten in één oogopslag zien dat je bureau legaal en netjes werkt.",
 """
<section class="band"><div class="wrap"><div class="tekst">
  <p class="kern">Bureaus met een geldige vergunning kunnen het Escort Keurmerk voeren. Je krijgt een eigen profielpagina, een vermelding in de steden waar je werkt en je mag het keurmerk op je eigen website tonen.</p>

  <h2>Wat het keurmerk je bureau oplevert</h2>
</div>
<div class="punten" style="margin-top:22px">
  <div class="punt"><h3>Vertrouwen bij nieuwe klanten</h3><p>Klanten kiezen sneller voor een bureau waarvan ze weten dat het met een vergunning werkt.</p></div>
  <div class="punt"><h3>Een eigen profielpagina</h3><p>Met je werkgebied, openingstijden, diensten en een link naar je website.</p></div>
  <div class="punt"><h3>Vindbaar per stad</h3><p>Je bureau staat op de stadspagina's van de plaatsen waar je werkt.</p></div>
  <div class="punt"><h3>Onderscheid van illegale aanbieders</h3><p>Je laat zien dat je aan de goede kant van de streep staat.</p></div>
</div>
<div class="tekst" style="margin-top:22px">
  <h2>Voorwaarden</h2>
  <ul>
    <li>Je bureau heeft een geldige vergunning van de gemeente.</li>
    <li>Escorts werken bij jou vrijwillig, bepalen hun eigen grenzen en ontvangen zelf het afgesproken bedrag.</li>
    <li>Je werkt veilig: altijd met condoom en met regelmatige medische controles.</li>
    <li>Je maakt vooraf duidelijke afspraken met de klant over het bedrag en de dienst.</li>
    <li>Je plaatst de keurmerkbanner op je eigen website.</li>
  </ul>

  <h2>Zo meld je je aan</h2>
  <ol>
    <li>Een vermelding kost € 25 per maand, exclusief btw. De details staan op de pagina <a href="/tarieven/">Tarieven</a>.</li>
    <li>Meld je bureau aan met het formulier op de pagina <a href="/aanmelden/">Aanmelden</a>.</li>
    <li>Na goedkeuring zetten we je profielpagina online en plaats je de keurmerkbanner op je eigen website.</li>
  </ol>
  <p><a class="knop" href="/aanmelden/">Bureau aanmelden</a></p>
</div></div></section>
""" + (ROOT / "banner_blok.html").read_text(encoding="utf-8"), vragen_bureaus)

# ---------- Overzicht ----------
steden_links = "".join(f'<a href="{s[1]}">{s[0]}</a>' for _, st in PROVINCIES for s in st)
PAGINAS["/overzicht/"] = pagina(
 "/overzicht/",
 "Overzicht escortbureaus met het Escort Keurmerk",
 "Alle escortbureaus die het Escort Keurmerk voeren, met hun werkgebied. Zoek daarnaast per stad of provincie.",
 "Bureau-overzicht",
 "Alle bureaus die het Escort Keurmerk voeren. Klik op een bureau voor het volledige profiel.",
 f"""
<section class="band wit"><div class="wrap">
  <div class="bureaus">{bureaus_html()}</div>
</div></section>
<section class="band"><div class="wrap">
  <div class="intro"><h2>Zoek per stad</h2><p>Op elke stadspagina staan de bureaus die daar werken en de regels van de gemeente.</p></div>
  <div class="stedenrij">{steden_links}</div>
</div></section>
""", None,
 {"@type": "ItemList", "name": "Escortbureaus met het Escort Keurmerk", "itemListElement": [
   {"@type": "ListItem", "position": i + 1, "name": b[0], "url": BASIS + b[1]} for i, b in enumerate(BUREAUS)]})

# ---------- Disclaimer ----------
PAGINAS["/disclaimer/"] = pagina(
 "/disclaimer/",
 "Disclaimer Escort Keurmerk",
 "De voorwaarden voor het gebruik van escortkeurmerk.nl: voor wie de site bedoeld is en hoe je de informatie moet lezen.",
 "Disclaimer",
 "Voor wie deze website bedoeld is en hoe je de informatie moet lezen.",
 """
<section class="band"><div class="wrap"><div class="tekst">
  <h2>Alleen voor volwassenen</h2>
  <p>Deze website gaat over escortservice en is bedoeld voor bezoekers van 18 jaar en ouder.</p>
  <h2>Informatie op deze website</h2>
  <p>We stellen de informatie op escortkeurmerk.nl met zorg samen. De uitleg over wetten en gemeentelijke regels is algemeen van aard en geen juridisch advies. Regels kunnen wijzigen. Kijk voor de actuele regels altijd bij de gemeente zelf.</p>
  <h2>Aangesloten bureaus</h2>
  <p>Escort Keurmerk bemiddelt niet in afspraken en is geen partij bij de overeenkomst tussen een klant en een bureau. Elk bureau is zelf verantwoordelijk voor zijn dienstverlening, zijn vergunning en de informatie op zijn profielpagina.</p>
  <h2>Links naar andere websites</h2>
  <p>Deze website bevat links naar websites van bureaus en van overheden. Voor de inhoud van die websites zijn wij niet verantwoordelijk.</p>
  <h2>Een fout gezien of een klacht?</h2>
  <p>Laat het ons weten via de <a href="/contact/">contactpagina</a>.</p>
</div></div></section>
""")



# ---------- Tarieven ----------
V = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#E4577B" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
vragen_tarieven = [
 ("Wat kost een vermelding bij Escort Keurmerk?", "Een vermelding kost € 25 per maand, exclusief btw."),
 ("Hoe betaal ik?", "Je ontvangt een factuur."),
 ("Wat krijg ik voor € 25 per maand?", "Een eigen profielpagina, een vermelding op de stadspagina's van de plaatsen waar je bureau werkt en het recht om het Escort Keurmerk te voeren."),
 ("Is de keurmerkbanner verplicht?", 'Ja. Aangesloten bureaus plaatsen de keurmerkbanner op hun eigen website. De code staat op de pagina <a href="/voor-escort-bureaus/">Voor escortbureaus</a>.'),
 ("Welke bureaus kunnen zich aanmelden?", "Bureaus die in Nederland met een geldige vergunning werken en de uitgangspunten van het keurmerk onderschrijven."),
]
PAGINAS["/tarieven/"] = pagina(
 "/tarieven/",
 "Tarieven Escort Keurmerk: € 25 per maand",
 "Een vermelding bij Escort Keurmerk kost € 25 per maand, exclusief btw. Lees wat je daarvoor krijgt en aan welke voorwaarden je bureau moet voldoen.",
 "Tarieven",
 "Eén tarief voor elk bureau met vergunning.",
 f"""
<section class="band"><div class="wrap">
  <div class="tarief">
    <h2>Vermelding met keurmerk</h2>
    <p class="prijs">€ 25<small>per maand, exclusief btw</small></p>
    <ul>
      <li>{V}<span>Een eigen profielpagina met je werkgebied, openingstijden en een link naar je website</span></li>
      <li>{V}<span>Vermelding op de stadspagina's van de plaatsen waar je bureau werkt</span></li>
      <li>{V}<span>Vermelding in het landelijke bureau-overzicht</span></li>
      <li>{V}<span>Het Escort Keurmerk voor je eigen website</span></li>
    </ul>
    <a class="knop" href="/aanmelden/">Bureau aanmelden</a>
  </div>
  <div class="tekst" style="margin-top:36px">
    <h2>Voorwaarden</h2>
    <ul>
      <li>Je bureau heeft een geldige vergunning van de gemeente.</li>
      <li>Je onderschrijft de uitgangspunten van het keurmerk: vrijwillig werk, eigen inkomsten voor de escort, veilig werken en duidelijke afspraken.</li>
      <li>Je plaatst de <a href="/voor-escort-bureaus/#banner">keurmerkbanner</a> op je eigen website.</li>
    </ul>
    <h2>Betalen</h2>
    <p>Het tarief is € 25 per maand, exclusief btw. Je betaalt per factuur.</p>
  </div>
</div></section>
""", vragen_tarieven,
 {"@type": "Offer", "name": "Vermelding met Escort Keurmerk", "price": "25.00", "priceCurrency": "EUR",
  "url": BASIS + "/tarieven/", "seller": {"@id": BASIS + "/#organisatie"},
  "priceSpecification": {"@type": "UnitPriceSpecification", "price": "25.00", "priceCurrency": "EUR", "unitCode": "MON"}})


# ---------- Contact en aanmelden (formulieren) ----------
FOUT = '<p class="formfout" id="formfout" hidden>Het versturen is niet gelukt. Controleer de verplichte velden en probeer het opnieuw.</p>'
FOUTJS = '<script>if(location.search.indexOf("fout")>-1)document.getElementById("formfout").hidden=false;</script>'
def veld(naam, label, soort="text", verplicht=True, hulp="", auto=""):
    v = " required" if verplicht else ""
    a = f' autocomplete="{auto}"' if auto else ""
    h = f'<small id="h-{naam}">{hulp}</small>' if hulp else ""
    d = f' aria-describedby="h-{naam}"' if hulp else ""
    kern = (f'<textarea id="{naam}" name="{naam}" rows="6"{v}{d}></textarea>' if soort == "textarea"
            else f'<input id="{naam}" name="{naam}" type="{soort}"{v}{a}{d}>')
    return f'<p class="veld"><label for="{naam}">{label}{"" if verplicht else " <span>(niet verplicht)</span>"}</label>{kern}{h}</p>'
def formulier(soort, velden, knop):
    return (f'<form class="formulier" id="formulier" action="/verstuur.php" method="post">{FOUT}'
            f'<input type="hidden" name="soort" value="{soort}">'
            '<p class="valkuil" aria-hidden="true"><label>Laat dit veld leeg <input name="bedrijfswebsite" tabindex="-1" autocomplete="off"></label></p>'
            + "".join(velden) +
            f'<p><button class="knop" type="submit">{knop}</button></p>'
            '<p class="klein">We gebruiken je gegevens alleen om je bericht te behandelen.</p></form>' + FOUTJS)

PAGINAS["/contact/"] = pagina(
 "/contact/",
 "Contact met Escort Keurmerk",
 "Neem contact op met Escort Keurmerk via het contactformulier: voor vragen over het keurmerk, een aangesloten bureau of een klacht.",
 "Contact",
 "Stuur ons een bericht met het formulier op deze pagina.",
 f"""
<section class="band"><div class="wrap"><div class="tekst">
  <p class="kern">Heb je een vraag over het keurmerk, over een aangesloten bureau of wil je een slechte ervaring melden? Vul het formulier in, dan nemen we per e-mail contact met je op.</p>
  {formulier("contact", [veld("naam", "Je naam", auto="name"), veld("email", "Je e-mailadres", "email", auto="email"),
     veld("onderwerp", "Onderwerp", verplicht=False), veld("bericht", "Je bericht", "textarea")], "Verstuur bericht")}
  <h2>Je bureau aanmelden?</h2>
  <p>Gebruik daarvoor het <a href="/aanmelden/">aanmeldformulier</a>.</p>
  <h2>Een afspraak maken met een escort?</h2>
  <p>Escort Keurmerk bemiddelt niet in afspraken. Neem daarvoor rechtstreeks contact op met een bureau uit het <a href="/overzicht/">bureau-overzicht</a>.</p>
  <h2>Vermoed je uitbuiting?</h2>
  <p>Meld het anoniem bij Meld Misdaad Anoniem via 0800-7000. Bel bij direct gevaar 112.</p>
</div></div></section>
""")

PAGINAS["/aanmelden/"] = pagina(
 "/aanmelden/",
 "Je escortbureau aanmelden bij Escort Keurmerk",
 "Meld je escortbureau met vergunning aan voor het Escort Keurmerk met het aanmeldformulier. Een vermelding kost € 25 per maand, exclusief btw.",
 "Bureau aanmelden",
 "Vul het formulier in. Houd het nummer van je vergunning bij de hand.",
 f"""
<section class="band"><div class="wrap"><div class="tekst">
  <p class="kern">Een vermelding met het Escort Keurmerk kost € 25 per maand, exclusief btw. Je betaalt per factuur. Na je aanmelding nemen we per e-mail contact met je op.</p>
  {formulier("aanmelden", [veld("bureau", "Naam van je bureau", auto="organization"), veld("site", "Website van je bureau", hulp="Bijvoorbeeld www.jouwbureau.nl"),
     veld("gemeente", "Gemeente waar je bureau gevestigd is"), veld("vergunning", "Nummer van je vergunning"),
     veld("steden", "Steden waar je bureau werkt", verplicht=False), veld("naam", "Contactpersoon", auto="name"),
     veld("email", "E-mailadres", "email", auto="email"), veld("telefoon", "Telefoonnummer", "tel", verplicht=False, auto="tel"),
     veld("bericht", "Toelichting", "textarea", verplicht=False, hulp="Bijvoorbeeld je openingstijden en een korte omschrijving van je bureau.")], "Verstuur aanmelding")}
  <h2>Daarna</h2>
  <ol>
    <li>Wij controleren je gegevens en sturen je de factuur.</li>
    <li>Wij zetten je profielpagina online en vermelden je bureau in de steden waar je werkt.</li>
    <li>Jij plaatst de <a href="/voor-escort-bureaus/#banner">keurmerkbanner</a> op je eigen website.</li>
  </ol>
  <p>Lees eerst de <a href="/tarieven/">voorwaarden</a> als je dat nog niet hebt gedaan.</p>
</div></div></section>
""")

PAGINAS["/bedankt/"] = pagina("/bedankt/", "Bericht verstuurd | Escort Keurmerk", "Je bericht aan Escort Keurmerk is verstuurd.",
 "Bedankt, je bericht is verstuurd", "We nemen per e-mail contact met je op.",
 '<section class="band"><div class="wrap"><div class="tekst"><p><a class="tekstlink" href="/">Terug naar de homepage</a></p></div></div></section>')


# ---------- Bureauprofielen ----------
VERGUNNING = "D18.000305"
EXTRA = {
 "Erotic Massage Amsterdam": dict(
   site=("eroticmassageamsterdam.com", "https://www.eroticmassageamsterdam.com/"),
   regels=["Massage aan huis en in je hotel; het bureau ontvangt geen klanten op een eigen adres.",
           "Geopend van 16.00 tot 05.00 uur, op vrijdag en zaterdag tot 06.00 uur.",
           "In Amsterdam is de masseuse er binnen 45 minuten, daarbuiten binnen ongeveer een uur.",
           "Ook massages voor vrouwen en voor stellen."]),
}
for n, u, t, s, k, l in BUREAUS:
    andere = [x[0] for x in BUREAUS if x[0] != n]
    e = EXTRA.get(n, {})
    site = f'<tr><th scope="row">Website</th><td><a href="{e["site"][1]}" rel="noopener">{e["site"][0]}</a></td></tr>' if e.get("site") else ""
    diensten = ('<h2>Over dit bureau</h2><ul>' + "".join(f"<li>{r}</li>" for r in e["regels"]) + "</ul>") if e.get("regels") else ""
    stadpad = "/amsterdam/" if s == "Amsterdam" else "/rotterdam/"
    inhoud = f"""
<section class="band"><div class="wrap"><div class="tekst">
  <p class="kern">{n} is een {t.lower()} uit {s} en voert het Escort Keurmerk.</p>
  {f'<img class="profielbeeld" src="/assets/bureaus/{u.strip("/")}.webp" alt="Schermafbeelding van de website van {n}" width="900" height="540">' if (ROOT / "bureaus" / (u.strip("/") + ".webp")).exists() else ""}
  <h2>Gegevens</h2>
  <table class="gegevens">
    <tr><th scope="row">Soort bureau</th><td>{t}</td></tr>
    <tr><th scope="row">Standplaats</th><td><a href="{stadpad}">{s}</a></td></tr>
    <tr><th scope="row">Vergunningnummer</th><td>{VERGUNNING}</td></tr>
    {site}
  </table>
  <p>Onder dezelfde vergunning werken ook {" en ".join(andere)}.</p>
  {diensten}
  <h2>De regels in {s}</h2>
  <p>Wat de gemeente van een escortbedrijf vraagt, lees je op de pagina <a href="{stadpad}">Escortbureaus in {s}</a>.</p>
</div></div></section>
"""
    PAGINAS[u] = pagina(u, f"{n}: {t.lower()} in {s}" if len(f"{n}: {t.lower()} in {s}") <= 60 else f"{n} | Escort Keurmerk",
        f"{n} is een {t.lower()} uit {s} met het Escort Keurmerk. Bekijk de gegevens en het vergunningnummer.",
        n, f"{t} in {s}, aangesloten bij het Escort Keurmerk.", inhoud, None,
        {"@type": "Organization", "name": n, "url": BASIS + u, "areaServed": s,
         "identifier": {"@type": "PropertyValue", "name": "Vergunningnummer", "value": VERGUNNING}})

# ---------- Stadspagina's ----------
from steden import STEDEN
BUREAU_OP_NAAM = {b[0]: b for b in BUREAUS}
PROV_VAN = {s[1]: (naam, steden) for naam, steden in PROVINCIES for s in steden}
for pad, s in STEDEN.items():
    n = s["naam"]
    if s["bureaus"]:
        kaarten = "\n".join(
          kaart(*x)
          for x in (BUREAU_OP_NAAM[b] for b in s["bureaus"]))
        blok_bureaus = f'<div class="intro"><h2>Bureaus met het keurmerk in {n}</h2></div><div class="bureaus">{kaarten}</div>'
    else:
        blok_bureaus = (f'<div class="intro"><h2>Bureaus met het keurmerk in {n}</h2>'
          f'<p>Er is nog geen bureau met het Escort Keurmerk in {n} gevestigd. Vraag bij de bureaus in het '
          f'<a class="tekstlink" href="/overzicht/">bureau-overzicht</a> of ze ook naar {n} komen.</p>'
          f'<p>Heb je zelf een bureau met vergunning dat in {n} werkt? <a class="tekstlink" href="/aanmelden/">Meld je bureau aan</a>.</p></div>')
    prov, buren = PROV_VAN[pad]
    buren_html = "".join(f'<a href="{x[1]}">{x[0]}</a>' for x in buren if x[1] != pad)
    regels = "".join(f"<li>{r}</li>" for r in s["regels"])
    bronnen = "".join(f'<li><a href="{u}" rel="noopener">{l}</a></li>' for l, u in s["bronnen"])
    inhoud = f"""
<section class="band wit"><div class="wrap">{blok_bureaus}</div></section>
<section class="band"><div class="wrap"><div class="tekst">
  <p class="kern">{s["kern"]}</p>
  <h2>De regels in de gemeente {s["gemeente"]}</h2>
  <ul>{regels}</ul>
  <h2>Wat dit voor jou als klant betekent</h2>
  <p>{s["duiding"]}</p>
  <p>Waar je verder op kunt letten, lees je op de pagina over <a href="/het-escort-keurmerk/">het Escort Keurmerk</a>.</p>
  <h2>Bronnen</h2>
  <ul class="bron">{bronnen}</ul>
  <p class="bron">De regels zijn nagezocht op 25 november 2026. Gemeenten passen hun beleid regelmatig aan. Kijk voor de actuele tekst bij de gemeente {s["gemeente"]}.</p>
</div></div></section>
<section class="band wit"><div class="wrap">
  <div class="intro"><h2>Andere steden in {prov}</h2></div>
  <div class="stedenrij">{buren_html}</div>
</div></section>
"""
    aantal = len(s["bureaus"])
    beschrijving = (f"Escortbureaus in {n}: " +
        (f"{aantal} {'bureau' if aantal == 1 else 'bureaus'} met het Escort Keurmerk" if aantal else "bureaus met het Escort Keurmerk") +
        f" en de regels van de gemeente {s['gemeente']} voor escortbedrijven.")
    PAGINAS[pad] = pagina(pad, f"Escortbureaus in {n}: vergunning en regels", beschrijving,
        f"Escortbureaus in {n}", f"Bureaus met het Escort Keurmerk in {n} en de regels die de gemeente {s['gemeente']} aan escortbedrijven stelt.", inhoud, s["vragen"])

# ---------- Homepage: statische lijsten, extern stylesheet ----------

# ---------- Blog ----------
import datetime
from blog import ARTIKELEN
MAANDEN = "januari februari maart april mei juni juli augustus september oktober november december".split()
def datum_nl(iso):
    j, m, d = map(int, iso.split("-")); return f"{d} {MAANDEN[m-1]} {j}"
VANDAAG = datetime.date.today().isoformat()
LIVE = sorted([a for a in ARTIKELEN if a["datum"] <= VANDAAG], key=lambda a: a["datum"], reverse=True)

def bloglijst(artikelen, kop="h3"):
    return '<div class="blog">' + "".join(
        f'<a href="{a["pad"]}"><time datetime="{a["datum"]}">{datum_nl(a["datum"])}</time><{kop}>{a["titel"]}</{kop}><p>{a["samenvatting"]}</p></a>'
        for a in artikelen) + "</div>"

for i, a in enumerate(LIVE):
    andere = [x for x in LIVE if x is not a][:3]
    bronnen = "".join(f'<li><a href="{u}" rel="noopener">{l}</a></li>' for l, u in a["bronnen"])
    inhoud = f"""
<section class="band"><div class="wrap"><div class="tekst">
  <p class="bijgewerkt">Gepubliceerd op <time datetime="{a["datum"]}">{datum_nl(a["datum"])}</time> door de redactie van Escort Keurmerk</p>
{a["inhoud"]}
  <h2>Bronnen</h2>
  <ul class="bronnen">{bronnen}</ul>
</div></div></section>
<section class="band wit"><div class="wrap"><div class="intro"><h2>Lees ook</h2></div>{bloglijst(andere)}<p class="onder"><a class="tekstlink" href="/blog/">Alle artikelen</a></p></div></section>
"""
    schema = {"@type": "BlogPosting", "headline": a["titel"], "description": a["beschrijving"],
              "datePublished": a["datum"], "dateModified": "@@ISO@@",
              "inLanguage": "nl-NL", "mainEntityOfPage": BASIS + a["pad"],
              "author": {"@id": BASIS + "/#organisatie"}, "publisher": {"@id": BASIS + "/#organisatie"}}
    PAGINAS[a["pad"]] = pagina(a["pad"], a["titel"] + " | Escort Keurmerk", a["beschrijving"], a["titel"], a["samenvatting"],
                               inhoud, a["vragen"], schema, a.get("bijgewerkt") or datum_nl(a["datum"]))

PAGINAS["/blog/"] = pagina("/blog/", "Blog: nieuws en uitleg over escort en vergunningen | Escort Keurmerk",
    "Artikelen van Escort Keurmerk over de regels voor escortbureaus, je rechten als klant en het herkennen van betrouwbare bureaus.",
    "Blog", "Nieuws en uitleg over de regels voor escortbureaus, en over hoe je een betrouwbaar bureau herkent.",
    f'<section class="band wit"><div class="wrap">{bloglijst(LIVE, "h2")}</div></section>',
    extra_schema={"@type": "Blog", "name": "Escort Keurmerk blog", "url": BASIS + "/blog/",
                  "blogPost": [{"@type": "BlogPosting", "headline": a["titel"], "url": BASIS + a["pad"], "datePublished": a["datum"]} for a in LIVE]},
    bijgewerkt=datum_nl(max(LIVE[0]["datum"], "2026-11-25")))

home = re.sub(r"<style>.*?</style>", '<link rel="stylesheet" href="/assets/site.css">', bron, flags=re.S)
home = home.replace("<title>Escort Keurmerk homepage</title>", "<title>Escort Keurmerk: escortbureaus met vergunning in Nederland</title>")
home = home.replace('<div class="provincies" id="provincies"></div>', f'<div class="provincies">{provincies_html()}</div>')
home = home.replace('<option value="/overzicht/">Kies je stad</option>', '<option value="/overzicht/">Kies je stad</option>' + opties_html())
home = re.sub(r"// Steden met hun oude URL's.*?// Guilloche-ringen", 'var keuze = document.getElementById("stad");\n  // Guilloche-ringen', home, flags=re.S)
home = re.sub(r'(<div class="bureaus">).*?(</div>\s*<p class="onder"><a class="tekstlink" href="/overzicht/">)', lambda m: m.group(1) + bureaus_html() + m.group(2), home, flags=re.S)
home = re.sub(r'<div class="blog">.*?</div>\s*(?=<p class="onder">)', lambda m: bloglijst(LIVE[:3]) + "\n    ", home, flags=re.S)
PAGINAS["/"] = home

# ---------- wegschrijven ----------
if UIT.exists(): shutil.rmtree(UIT)
(UIT / "assets").mkdir(parents=True)
(UIT / "assets" / "site.css").write_text(css.strip() + "\n", encoding="utf-8")
shutil.copy(ROOT / "keurmerk.svg", UIT / "assets" / "keurmerk.svg")
shutil.copytree(ROOT / "bureaus", UIT / "assets" / "bureaus")
shutil.copytree(ROOT / "banners", UIT / "assets" / "banners")
shutil.copy(ROOT / "banner.js", UIT / "assets" / "banner.js")
if not VOORBEELD: shutil.copy(ROOT / "verstuur.php", UIT / "verstuur.php")

def relatief(tekst, pad):
    diepte = "" if pad == "/" else "../"
    def vervang(m):
        doel = m.group(2)
        if doel == "/assets/site.css": return f'{m.group(1)}="{diepte}assets/site.css"'
        if doel in PAGINAS: return f'{m.group(1)}="{diepte}{doel.strip("/") + "/" if doel != "/" else ""}index.html"'
        return m.group(0)
    tekst = re.sub(r'(href)="(/[^"#]*)"', vervang, tekst)
    tekst = tekst.replace('src="/assets/', f'src="{diepte}assets/').replace('href="/voor-escort-bureaus/#banner"', f'href="{diepte}voor-escort-bureaus/index.html#banner"')
    return tekst.replace("</body>", WACHT + "\n</body>") if pad != "/" else tekst

import hashlib
CSSV = hashlib.md5(css.encode()).hexdigest()[:8]
# Datum per pagina: verandert alleen als de inhoud van die pagina verandert.
import json as _json
_dbpad = ROOT / "datums.json"
DATUMS = _json.loads(_dbpad.read_text()) if _dbpad.exists() else {}
for pad, tekst in list(PAGINAS.items()):
    h = hashlib.md5(tekst.encode()).hexdigest()
    oud = DATUMS.get(pad)
    if not oud or oud["hash"] != h:
        DATUMS[pad] = {"hash": h, "datum": VANDAAG}
    iso = DATUMS[pad]["datum"]
    PAGINAS[pad] = tekst.replace("@@ISO@@", iso).replace("@@NL@@", datum_nl(iso))
if not VOORBEELD:
    _dbpad.write_text(_json.dumps({p: DATUMS[p] for p in sorted(PAGINAS)}, indent=0), encoding="utf-8")
for pad, tekst in PAGINAS.items():
    doel = UIT / pad.strip("/") / "index.html"
    doel.parent.mkdir(parents=True, exist_ok=True)
    doel.write_text(relatief(tekst, pad) if VOORBEELD else tekst.replace('/assets/site.css"', f'/assets/site.css?v={CSSV}"'), encoding="utf-8")

if not VOORBEELD:
    urls = "".join(f"<url><loc>{BASIS}{p}</loc><lastmod>{DATUMS[p]["datum"]}</lastmod></url>\n" for p in PAGINAS if p != "/bedankt/")
    (UIT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n", encoding="utf-8")
    regels = ("RewriteEngine On\n# Eén adres: www en het tijdelijke Hostinger-adres gaan naar escortkeurmerk.nl\n"
              "RewriteCond %{HTTP_HOST} ^www\\. [NC,OR]\nRewriteCond %{HTTP_HOST} hostingersite\\.com$ [NC]\n"
              "RewriteRule ^ https://escortkeurmerk.nl%{REQUEST_URI} [R=301,L]\n")
    regels += "".join(f"Redirect 301 /plaats/{p.strip('/').lower()}/ {p}\n" for p in STEDEN)
    regels += "".join(f"Redirect 302 {p} /overzicht/\n" for p in OVERGESLAGEN)
    regels += "Redirect 302 /escorts-in-rotterdam/ /overzicht/\n"
    # Adressen van de oude site die niet meer bestaan
    for oud, nieuw in (("/onze-partners", "/overzicht/"), ("/nieuw-bureau-aanmelden", "/aanmelden/"), ("/mijn-account", "/"),
                       ("/winkel", "/"), ("/winkelwagen", "/"), ("/afrekenen", "/"), ("/checkout", "/"), ("/categorie", "/"),
                       ("/het-nieuwe-escort-keurmerk", "/het-escort-keurmerk/"), ("/escort-dames-kiezen-bewust-voor-legale-bureaus", "/blog/")):
        regels += f"RedirectMatch 301 ^{oud}(/.*)?$ {nieuw}\n"
    regels += "RedirectMatch 404 ^/(_bron|README\\.md)\n"
    # Tijdelijk Hostinger-adres (…hostingersite.com) toont dezelfde site: buiten zoekmachines houden.
    regels += 'SetEnvIfNoCase Host hostingersite\\.com VOORBEELDADRES\n<IfModule mod_headers.c>\nHeader set X-Robots-Tag "noindex, nofollow" env=VOORBEELDADRES\n</IfModule>\n'
    (UIT / ".htaccess").write_text(regels, encoding="utf-8")
    (UIT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASIS}/sitemap.xml\n", encoding="utf-8")

print(len(PAGINAS), "pagina's ->", UIT)
