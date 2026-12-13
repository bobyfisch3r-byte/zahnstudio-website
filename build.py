# Baut die v5-Seiten mit gemeinsamem Kopf und Fuß.
import pathlib
ROOT = pathlib.Path(__file__).parent
TEL = '<a href="tel:+496900000000">069&nbsp;0000&nbsp;0000</a>'

GROUPS = [
  ("Vorsorge", "vorsorge", [("Kontrolle und Beratung","kontrolle-und-beratung"),("Professionelle Zahnreinigung","zahnreinigung"),("Parodontitis-Behandlung","parodontitis"),("Nachsorge (UPT)","nachsorge")]),
  ("Zahnerhalt", "zahnerhalt", [("Füllungen","fuellungen"),("Inlays und Onlays","inlays"),("Schmerzbehandlung","schmerzbehandlung"),("Wurzelbehandlung","wurzelbehandlung")]),
  ("Zahnersatz", "zahnersatz", [("Kronen","kronen"),("Brücken","bruecken"),("Implantate","implantate"),("Prothesen","prothesen"),("3D-Röntgen","3d-roentgen")]),
  ("Ästhetik", "aesthetik", [("Veneers","veneers"),("Bonding","bonding"),("Aufhellung","aufhellung"),("Aligner","aligner")]),
  ("Funktion", "funktion", [("Aufbissschiene","aufbissschiene"),("Kiefergelenk","kiefergelenk"),("Zahnentfernung","zahnentfernung"),("Mundgeruch","mundgeruch")]),
]
BUILT = {s for _,_,items in GROUPS for _,s in items}

def tlink(p, slug):
    return f'{p}behandlungen/{slug}.html' if slug in BUILT else f'{p}behandlungen/index.html#{slug}'

def head(p, title, desc, active="", canon=""):
    mega = "".join(
        f'<div><p class="fh">{g}</p><ul>' + "".join(f'<li><a href="{tlink(p,s)}">{n}</a></li>' for n,s in items) + '</ul></div>'
        for g,_,items in GROUPS)
    cur = lambda k: ' aria-current="page"' if k==active else ''
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex,nofollow">
<link rel="canonical" href="https://example.invalid/{canon}">
<meta property="og:type" content="website"><meta property="og:locale" content="de_DE"><meta property="og:site_name" content="Zahnstudio">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://example.invalid/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{p}favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{p}apple-touch-icon.png"><link rel="manifest" href="{p}site.webmanifest">
<meta name="theme-color" content="#F2EFE8">
<link rel="preload" href="{p}fonts/eb-garamond-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{p}fonts/instrument-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}css/site.css"><link rel="stylesheet" href="{p}css/gen.css">
</head>
<body>
<script>document.documentElement.classList.add("js")</script>
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<p class="draft">Entwurf v25 · Alle Namen, Adressen, Zeiten und Beträge sind Platzhalter.</p>
<aside class="util" aria-label="Praxisinfo"><div class="wrap">
  <span class="status"><span class="dot" aria-hidden="true"></span><span id="open-status">Öffnungszeiten</span></span>
  <a class="u-nf" href="{p}notfall.html">Notfall</a>
  <a class="tel" href="tel:+496900000000">069&nbsp;0000&nbsp;0000</a>
  <a href="{p}konto.html"{cur('konto')}>Anmelden</a>
  <span class="lang">Leichte Sprache <span class="ph-tag">folgt</span></span>
  <span class="lang"><strong>DE</strong> · <span lang="en">EN</span> <span class="ph-tag">folgt</span></span>
</div></aside>
<header class="top"><div class="wrap">
  <a class="mark" href="{p}index.html" aria-label="Zahnstudio, Startseite">ZAHNSTUDIO</a>
  <nav class="nav" aria-label="Hauptnavigation">
    <details class="mega"><summary{cur('beh')}>Behandlungen</summary>
      <div class="mega-panel"><div class="wrap">{mega}
        <div class="aside"><strong>Nicht sicher, was Sie brauchen?</strong>Beschreiben Sie am Telefon, was Sie bemerken. Wir finden den passenden Termin.<br><br><a href="{p}behandlungen/index.html">Alle Behandlungen</a></div>
      </div></div>
    </details>
    <a class="hide" href="{p}kosten.html"{cur('kosten')}>Kosten</a>
    <a class="hide" href="{p}besuch.html"{cur('besuch')}>Ihr Besuch</a>
    <a class="hide" href="{p}praxis.html">Praxis</a>
    <a class="hide" href="{p}notfall.html"{cur('notfall')}>Notfall</a>
    <a class="btn dark" href="{p}besuch.html#termin">Termin buchen</a>
    <details class="menu"><summary aria-label="Menü öffnen">Menü</summary>
      <div class="drop"><a href="{p}behandlungen/index.html">Behandlungen</a><a href="{p}kosten.html">Kosten</a><a href="{p}besuch.html">Ihr Besuch</a><a href="{p}praxis.html">Praxis und Team</a><a href="{p}notfall.html">Notfall</a><a href="{p}konto.html">Patientenkonto</a><span class="drop-note">English und Leichte Sprache folgen</span><a href="{p}besuch.html#termin">Termin buchen</a></div>
    </details>
  </nav>
</div></header>
'''

def foot(p):
    return f'''
<footer>
  <div class="wrap cols">
    <div><div class="fmark">ZAHNSTUDIO</div><p>Zahnarztpraxis · Frankfurt am Main<br>Gesetzlich und privat Versicherte</p>
      <p class="f-cta"><a class="btn light" href="{p}besuch.html#termin">Termin buchen</a></p></div>
    <div><p class="fh">Behandlungen</p><ul>{"".join(f'<li><a href="{p}behandlungen/index.html#{a}">{g}</a></li>' for g,a,_ in GROUPS)}<li><a href="{p}behandlungen/index.html">Alle Behandlungen</a></li></ul></div>
    <div><p class="fh">Ihr Besuch</p><ul><li><a href="{p}besuch.html#erster-termin">Erster Termin</a></li><li><a href="{p}besuch.html#rezeption">Online-Rezeption</a></li><li><a href="{p}besuch.html#angst">Angst vor dem Zahnarzt</a></li><li><a href="{p}besuch.html#zugang">Barrierefreiheit und Sprachen</a></li><li><a href="{p}konto.html">Patientenkonto und App</a></li><li><a href="{p}notfall.html">Notfall</a></li></ul></div>
    <div><p class="fh">Kosten</p><ul><li><a href="{p}kosten.html#preise">Preisorientierung</a></li><li><a href="{p}kosten.html#kasse">Gesetzlich versichert</a></li><li><a href="{p}kosten.html#privat">Privat versichert</a></li><li><a href="{p}kosten.html#bonusheft">Bonusheft</a></li><li><a href="{p}kosten.html#zahlung">Bezahlen</a></li></ul></div>
    <div><p class="fh">Praxis</p><ul><li><a href="{p}praxis.html">Wie wir arbeiten</a></li><li><a href="{p}index.html#team">Team</a></li><li><a href="{p}index.html#schichten">Vom Schmelz bis zur Wurzel</a></li><li><a href="{p}konto.html">Patientenkonto</a></li><li><a href="{p}index.html#kontakt">Öffnungszeiten und Anfahrt</a></li></ul></div>
  </div>
  <div class="wrap legal"><span>© Zahnstudio · Entwurf · Kammer: LZK Hessen · KZV Hessen</span><span class="legal-links"><a href="{p}impressum.html">Impressum</a><a href="{p}datenschutz.html">Datenschutz</a><a href="{p}barrierefreiheit.html">Erklärung zur Barrierefreiheit</a></span></div>
  <div class="wrap giant" aria-hidden="true">ZAHNSTUDIO</div>
</footer>
<nav class="actionbar" aria-label="Schnellzugriff">
  <a href="{p}besuch.html#termin">Termin</a><a class="ab-call" href="tel:+496900000000">Anrufen</a><a class="ab-nd" href="{p}notfall.html#notdienst">Notdienst</a><a href="{p}besuch.html#anfahrt">Anfahrt</a><a href="{p}notfall.html">Notfall</a>
</nav>
<script src="{p}js/vendor/lenis.min.js"></script>
<script src="{p}js/site.js"></script>
</body>
</html>
'''

import hashlib
STYLES={}
def destyle(html):
    def rep(m):
        tag,before,style,after=m.group(1),m.group(2),m.group(3),m.group(4)
        cls="s-"+hashlib.md5(style.encode()).hexdigest()[:6]; STYLES[cls]=style
        if 'class="' in before+after:
            whole=(before+after).replace('class="','class="'+cls+' ',1)
            return f"<{tag}{whole}"
        return f'<{tag} class="{cls}"{before}{after}'
    return re.sub(r'<(\w+)([^<>]*?) style="([^"]*)"([^<>]*)', rep, html)
import re
def page(path, p, title, desc, active, body):
    (ROOT/path).write_text(destyle(head(p,title,desc,active,path.replace("index.html","")) + '<main id="inhalt">\n' + body + '\n</main>' + foot(p)), encoding="utf-8")

for name in ["index","behandlungen/index","kosten","notfall","besuch","konto","praxis","impressum","datenschutz","barrierefreiheit"]:
    mod = (ROOT/"pages"/(name.replace("/","__")+".py")).read_text(encoding="utf-8")
    ns = {"GROUPS":GROUPS,"BUILT":BUILT,"tlink":tlink,"TEL":TEL}
    exec(mod, ns)
    page(name+".html", ns["P"], ns["TITLE"], ns["DESC"], ns.get("ACTIVE",""), ns["BODY"])
ns = {"GROUPS":GROUPS}
exec((ROOT/"pages"/"_treat.py").read_text(encoding="utf-8"), ns)
exec((ROOT/"pages"/"_treat2.py").read_text(encoding="utf-8"), ns)
for slug in ns["TREAT"]:
    t,d,body = ns["render"](slug, tlink)
    page(f"behandlungen/{slug}.html","../",t,d,"beh",body)
(ROOT/"css"/"gen.css").write_text("".join(f".{k}{{{v}}}\n" for k,v in sorted(STYLES.items())),encoding="utf-8")
print("gebaut", len(STYLES), "Stilklassen")
