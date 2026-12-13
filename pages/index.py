P = ""
TITLE = "Zahnarzt in Frankfurt am Main – Zahnstudio"
DESC = "Zahnarztpraxis in Frankfurt am Main für gesetzlich und privat Versicherte. Wir erklären jeden Befund und begründen jede Kostenposition, bevor etwas beginnt."
B = "behandlungen/"
TEL = '<a class="tel" href="tel:+496900000000">069&nbsp;0000&nbsp;0000</a>'
def L(items): return "".join(f'<li><a href="{B}{s}.html">{n}</a></li>' for n,s in items)

# Schichten: Schlüssel, Name, von, bis (mm), Leitsatz, Text, Behandlungen, Praxis, Anordnung
LAYERS = [
 ("schmelz","Schmelz",0,2.5,"Die härteste Substanz des Körpers.","Hier beginnt alles: Beläge, erste Karies, Verfärbungen. Was wir am Schmelz früh erkennen, bleibt meist klein.",
  [("Kontrolle und Beratung","kontrolle-und-beratung"),("Zahnreinigung","zahnreinigung"),("Aufhellung","aufhellung"),("Bonding","bonding"),("Veneers","veneers"),("Aligner","aligner")],
  "Verlorenen Schmelz ersetzen wir mit Keramik oder Komposit, abgestimmt auf Farbe und Lichtdurchlässigkeit Ihres Zahns.","a"),
 ("dentin","Dentin",2.5,6,"Lebendig – und deshalb empfindlich.","Unter dem Schmelz liegt das Dentin, das Zahnbein. Es ist weicher und von feinen Kanälchen durchzogen, die bis zur Pulpa reichen. Karies kommt hier schneller voran als im Schmelz.",
  [("Füllungen","fuellungen"),("Inlays und Onlays","inlays"),("Kronen","kronen")],
  "Dentin ist elastischer als Schmelz. Wir bauen es mit Komposit nach und verkleben die Füllung mit dem Zahn, statt gesunde Substanz für mechanischen Halt abzutragen.","b"),
 ("pulpa","Pulpa",6,9,"Nerv und Gefäße im Inneren.","Die Pulpa, das Zahnmark, nennen viele einfach „Nerv“. Sie reicht bis in die Wurzelspitzen. Entzündet sie sich, tut es meist weh. Stirbt sie ab, kann der Schmerz nachlassen, die Entzündung aber bleibt. Wir klären die Ursache und versuchen zuerst, den Zahn zu erhalten.",
  [("Schmerzbehandlung","schmerzbehandlung"),("Wurzelbehandlung","wurzelbehandlung")],
  "Wo es möglich ist, halten wir die Pulpa lebendig, etwa mit einer schützenden Abdeckung bei tiefer Karies. Erst wenn das nicht reicht, behandeln wir die Wurzelkanäle.","c"),
 ("wurzel","Wurzel",9,20,"Der Halt im Knochen.","Die Wurzel steckt im Kieferknochen, gehalten von feinen Fasern und abgedichtet vom Zahnfleisch. Bleibt dieser Zahnhalteapparat lange entzündet, kann Knochen verloren gehen und der Zahn locker werden. Fehlt ein Zahn, kann ein Implantat seine Wurzel ersetzen, wenn Knochen und Gesundheit es zulassen. Implantate setzt der Praxisinhaber selbst.",
  [("Parodontitis","parodontitis"),("Nachsorge bei Parodontitis","nachsorge"),("Implantate","implantate"),("Brücken","bruecken"),("Prothesen","prothesen"),("Zahnentfernung","zahnentfernung")],
  "Wir erhalten den eigenen Zahnhalteapparat, solange es geht. Ein Implantat ersetzt die Wurzel erst, wenn der Zahn nicht zu halten ist.","b"),
 ("kiefer","Kiefer",20,20,"Wo Zähne zusammenarbeiten.","Kieferknochen, Kaumuskeln und Kiefergelenke tragen jeden Biss. Knacken oder Schmerzen vor dem Ohr kommen oft von hier. Fachleute sprechen dann von CMD.",
  [("Aufbissschiene","aufbissschiene"),("Kiefergelenk","kiefergelenk"),("Mundgeruch","mundgeruch"),("3D-Röntgen","3d-roentgen")],
  "Jede Versorgung prüfen wir im Biss, denn ein Zahn arbeitet nie allein.","a"),
]
FACTS = {
 "schmelz":("Meist gar nicht.","Karies im Schmelz tut nicht weh. Deshalb lohnt die Kontrolle zweimal im Jahr."),
 "dentin":("Ein Ziehen bei Kälte oder Süßem.","Jetzt reicht oft noch eine Füllung. Früh ist die Behandlung meist kleiner."),
 "pulpa":("Pochender Schmerz, oft nachts.","Rufen Sie an. Bei Schmerzen bekommen Sie in der Regel noch am selben Tag einen Termin."),
 "wurzel":("Blutendes Zahnfleisch, später lockere Zähne.","Das kann eine Parodontitis sein, eine chronische Entzündung des Zahnhalteapparats. Sie tut oft lange nicht weh. Früh behandelt, haben die Zähne bessere Chancen."),
 "kiefer":("Knacken, Kieferschmerz, Kopfweh am Morgen.","Häufig steckt nächtliches Knirschen dahinter. Eine Schiene kann entlasten."),
}
NB = "&#8239;"  # schmales geschütztes Leerzeichen
fmt = lambda x: (f"{x:.1f}".replace(".",",")).replace(",0","")
def depth(k,a,b):
    if k=="kiefer": return "Jenseits des Zahns"
    return f'{fmt(a)}–{fmt(b)}{NB}mm<sup><a href="#fn-mm" aria-label="Fußnote 1">1</a></sup>'
FN = '<p class="foot-note" id="fn-mm"><sup>1</sup> Richtwerte ab der Höckerspitze eines gesunden Backenzahns bei jungen Erwachsenen. Je nach Alter, Abnutzung und Zahn weichen sie teils um mehrere Millimeter ab. Die Grenzen sind vereinfacht: Die Wurzel beginnt schon am Zahnhals, die Pulpa reicht bis in die Wurzelspitzen.</p>'
EXIT = {k:(f'<a href="tel:+496900000000">{txt}</a>' if g is None else f'<a href="besuch.html?grund={g}#termin">{txt}</a>') for k,(g,txt) in {'schmelz': ('kontrolle', 'Das trifft auf mich zu: Termin buchen'), 'dentin': ('beratung', 'Das trifft auf mich zu: Termin buchen'), 'pulpa': (None, 'Das&nbsp;trifft&nbsp;auf&nbsp;mich&nbsp;zu:&nbsp;jetzt&nbsp;anrufen'), 'wurzel': ('beratung', 'Das trifft auf mich zu: Termin buchen'), 'kiefer': ('beratung', 'Das trifft auf mich zu: Termin buchen')}.items()}
EXIT['pulpa']='<a data-if-open href="tel:+496900000000">Das&nbsp;trifft&nbsp;auf&nbsp;mich&nbsp;zu:&nbsp;jetzt&nbsp;anrufen</a><a data-if-closed hidden href="notfall.html#notdienst">Das trifft auf mich zu: Zahnärztlicher Notdienst</a>'
layers = "".join(f'''
  <article class="layer l-{k} lay-{lay}" id="s-{k}" data-from="{a}" data-to="{b}" aria-labelledby="t-{k}">
    <div class="layer-in">
      <p class="depth"><span class="vh">Tiefe etwa </span>{depth(k,a,b)}</p>
      <h3 id="t-{k}"><span class="lname">{n}</span><span class="claim">{c}</span></h3>
      <p class="ltext">{t}</p>
      <p class="lfact"><small>Woran Sie es merken</small><strong>{FACTS[k][0]}</strong><span>{FACTS[k][1]}</span></p>
      <ul class="lt">{L(items)}</ul>
      <p class="lexit">{EXIT[k]}</p>
      <p class="tech"><span>Nach dem Vorbild</span>{tech}</p>{FN if k=="kiefer" else ""}
    </div>
  </article>''' for k,n,a,b,c,t,items,tech,lay in LAYERS)
labels = "".join(f'<li data-k="{k}">{n}</li>' for k,n,a,*_ in LAYERS)

# Skizzierter Querschnitt eines Backenzahns, Maßstab 20 Einheiten = 1 mm (0 = Höckerspitze)
TOOTH = '''<svg class="tooth" viewBox="-20 -10 340 420" role="presentation" focusable="false">
  <defs>
    <radialGradient id="z-fade" gradientUnits="userSpaceOnUse" cx="100" cy="260" r="150"><stop class="zs" offset="0"/><stop class="zs" offset=".45"/><stop class="zs zs0" offset="1"/></radialGradient>
    <clipPath id="z-bone-clip"><path d="M-20 178 C-6 176 2 179 6 186 C6 250 18 345 42 398 C48 408 66 409 72 400 C76 340 77 290 84 252 C90 244 96 242 100 242 C104 242 110 244 117 252 C132 290 142 340 144 398 C148 408 166 408 174 396 C190 320 196 230 193 186 C197 179 206 176 220 178 L220 410 L-20 410 Z"/></clipPath>
  </defs>
  <g class="drops"><circle cx="-4" cy="380" r="2"/><circle cx="206" cy="330" r="1.6"/><circle cx="12" cy="250" r="1.2"/><circle cx="196" cy="200" r="2.2"/><circle cx="-8" cy="120" r="1.4"/><circle cx="210" cy="60" r="1.8"/><circle cx="4" cy="300" r="1.1"/><circle cx="200" cy="400" r="1.5"/></g>
  <g class="z-jaw">
    <path class="z-bone" d="M-20 178 C-6 176 2 179 6 186 C6 250 18 345 42 398 C48 408 66 409 72 400 C76 340 77 290 84 252 C90 244 96 242 100 242 C104 242 110 244 117 252 C132 290 142 340 144 398 C148 408 166 408 174 396 C190 320 196 230 193 186 C197 179 206 176 220 178 L220 410 L-20 410 Z"/>
    <path class="z-bone-line" d="M-20 178 C-6 176 2 179 6 186 C6 250 18 345 42 398 C48 408 66 409 72 400 C76 340 77 290 84 252 C90 244 96 242 100 242 C104 242 110 244 117 252 C132 290 142 340 144 398 C148 408 166 408 174 396 C190 320 196 230 193 186 C197 179 206 176 220 178"/>
    <path class="z-bone-hatch" clip-path="url(#z-bone-clip)" d="M-280 410L-30 160M-267 410L-17 160M-254 410L-4 160M-241 410L9 160M-228 410L22 160M-215 410L35 160M-202 410L48 160M-189 410L61 160M-176 410L74 160M-163 410L87 160M-150 410L100 160M-137 410L113 160M-124 410L126 160M-111 410L139 160M-98 410L152 160M-85 410L165 160M-72 410L178 160M-59 410L191 160M-46 410L204 160M-33 410L217 160M-20 410L230 160M-7 410L243 160M6 410L256 160M19 410L269 160M32 410L282 160M45 410L295 160M58 410L308 160M71 410L321 160M84 410L334 160M97 410L347 160M110 410L360 160M123 410L373 160M136 410L386 160M149 410L399 160M162 410L412 160M175 410L425 160M188 410L438 160M201 410L451 160M214 410L464 160M227 410L477 160"/>
  </g>
  <path class="z-gum" d="M-20 120 C-8 119 2 124 8 133 C9 135 10 136 11 136 M220 120 C208 119 198 124 192 133 C191 135 190 136 189 136"/>
  <g class="z-tooth">
  <path class="z-dentin" d="M14 150 C9 128 -2 96 -2 64 C-2 44 2 28 10 22 C14 19 18 18 24 16 C34 13 42 1 54 0 C68 0 80 12 88 22 C93 27 97 32 99 37 C99.6 38.6 100.6 38.6 101 37 C103 32 106 26 112 20 C122 10 134 1 146 2 C158 3 166 14 176 17 C182 18 186 20 190 23 C198 30 202 46 202 66 C202 100 192 128 186 150 C190 230 184 320 168 390 C164 398 154 401 150 394 C148 330 130 262 116 222 C110 211 90 211 84 222 C72 270 70 340 66 396 C62 403 52 402 48 394 C24 340 12 240 14 150 Z"/>
  <path class="z-root" d="M14 150 L186 150 C190 230 184 320 168 390 C164 398 154 401 150 394 C148 330 130 262 116 222 C110 211 90 211 84 222 C72 270 70 340 66 396 C62 403 52 402 48 394 C24 340 12 240 14 150 Z"/>
  <path class="z-enamel" d="M14 150 C9 128 -2 96 -2 64 C-2 44 2 28 10 22 C14 19 18 18 24 16 C34 13 42 1 54 0 C68 0 80 12 88 22 C93 27 97 32 99 37 C99.6 38.6 100.6 38.6 101 37 C103 32 106 26 112 20 C122 10 134 1 146 2 C158 3 166 14 176 17 C182 18 186 20 190 23 C198 30 202 46 202 66 C202 100 192 128 186 150 C184 120 178 90 174 62 C170 50 158 44 146 44 C132 44 116 54 100 54 C84 54 68 44 56 44 C44 44 30 50 26 62 C22 90 16 120 14 150 Z"/>
  <path class="z-tubules" d="M27.9 61.8C39.8 78.5 39 100.7 50.8 117.4M38 52.5C48.3 68.6 45.3 90 55.6 106.1M51.4 48.3C59.7 64.8 53.9 86.9 62.2 103.4M65.7 49.6C71.5 67.3 62.5 91 68.2 108.8M82.2 54.8C85.9 74.1 74.3 99.8 78 119M100 58C105 77.4 95 103.3 100 122.8M112 56.4C118.7 75.7 110.9 101.4 117.6 120.6M129.5 51.2C134.7 69.4 125 93.7 130.3 111.9M146 48C148.4 65.5 135 88.8 137.5 106.3M159.1 50.5C160.2 67.4 145 89.9 146.1 106.7M169.6 58.1C169.4 76 152.4 99.8 152.1 117.7M23 78C29 80 33 84 46 88M179 78C173 80 169 84 156 88M27 98C33 100 37 104 46 108M175 98C169 100 165 104 156 108M31 118C37 120 41 124 46 128M171 118C165 120 161 124 156 128M33 140C39 142 43 146 46 150M169 140C163 142 159 146 156 150M19 210Q33 207 42 208M185 210Q170 207 160 208M17 250Q33 247 42 248M186 250Q170 247 161 248M21 290Q33 287 44 288M185 290Q170 287 162 288M27 330Q33 327 47 328M180 330Q170 327 163 328"/>
  <path class="z-cem" d="M15.5 156 C14 240 26 338 50 392 M184.5 156 C188 232 182 320 166 388 M80 228 C70 272 68 340 64 394 M120 228 C132 266 146 330 152 392"/>
  <path class="z-pdl" d="M12.8 191L8.8 188.9M13.7 214L9.6 212M15.1 236.8L10.9 234.9M17 259.3L12.8 257.5M19.5 281.3L15.2 279.7M22.5 302.6L18.2 301.1M26.1 323L21.8 321.6M30.2 342.3L25.8 341.1M34.9 360.3L30.4 359.3M40 376.9L35.5 376.1M68 384.7L71.8 387.2M68.9 370.1L72.8 372.5M69.8 355L73.7 357.5M70.8 339.8L74.6 342.3M71.8 324.5L75.6 326.9M72.9 309.1L76.8 311.7M74.3 294L78 296.5M75.8 279.1L79.5 281.7M77.5 264.6L81.2 267.3M79.5 250.6L83.1 253.4M81.9 237.3L85.4 240.2M117.7 230.7L113.2 229.9M121.4 242.1L116.9 241.2M125 254.5L120.6 253.5M128.7 267.7L124.3 266.6M132.3 281.7L127.9 280.5M135.7 296.3L131.3 295M138.8 311.4L134.5 310M141.7 326.9L137.4 325.4M144.2 342.7L139.9 341.1M146.2 358.7L142 357M147.7 374.8L143.6 372.9M188.4 207.3L192.4 205.1M188 228.1L192.1 226M187.2 248.9L191.3 246.9M186 269.7L190.1 267.8M184.4 290.3L188.5 288.4M182.3 310.6L186.5 308.8M179.9 330.5L184.1 328.8M177 349.9L181.3 348.3M173.7 368.7L178 367.2"/>
  <path class="z-pulp" d="M55 388 C48 330 44 250 45 180 C44 160 46 140 50 126 C52 116 56 108 60 108 C66 108 70 118 78 124 C88 129 112 129 122 124 C130 118 136 110 142 110 C148 110 152 120 154 130 C157 146 158 162 157 180 C158 250 160 330 159 386 L157 387 C155 330 152 260 145 184 C143 176 137 172 130 170 C114 163 86 163 70 170 C64 172 60 176 58 184 C54 250 53 330 57 388 Z"/>
  <path class="z-nerve" pathLength="1" d="M57 392 C53 330 50 250 51 182 C52 160 55 136 60 114 M52 160 C58 146 66 132 74 124 M53 140 C50 132 50 124 52 118 M158 390 C157 330 153 260 150 182 C149 160 147 136 142 116 M149 160 C142 146 132 134 124 126 M148 140 C151 132 151 124 150 118 M62 150 C78 144 92 136 100 130 M139 150 C122 144 108 136 100 130"/>
  <path class="z-vessel" d="M54 386 C48 330 46 250 47 186 C50 170 54 150 56 128 M155 386 C155 330 155 262 154 186 C152 168 148 148 146 128"/>
  </g>
  <g class="g-labs"><g class="g-lab" data-k="schmelz"><line x1="226" x2="236" y1="0" y2="0"/><text x="244" y="0" dy=".35em">Schmelz</text></g><g class="g-lab" data-k="dentin"><line x1="226" x2="236" y1="50.0" y2="50.0"/><text x="244" y="50.0" dy=".35em">Dentin</text></g><g class="g-lab" data-k="pulpa"><line x1="226" x2="236" y1="120" y2="120"/><text x="244" y="120" dy=".35em">Pulpa</text></g><g class="g-lab" data-k="wurzel"><line x1="226" x2="236" y1="180" y2="180"/><text x="244" y="180" dy=".35em">Wurzel</text></g><g class="g-lab" data-k="kiefer"><line x1="226" x2="236" y1="400" y2="400"/><text x="244" y="400" dy=".35em">Kiefer</text></g></g>
</svg>'''

# Anliegen, geordnet nach Tiefe im Zahn: Titel, Beschreibung, Ziel, Schicht-Anker, Schichtname, Besuchsgrund, Aktion
ANL = [("Kontrolle und Reinigung","Untersuchung, Reinigung, Erinnerung an den nächsten Termin.","behandlungen/kontrolle-und-beratung.html","s-schmelz","Schmelz","kontrolle","Termin buchen"),
 ("Farbe und Form","Aufhellung, Bonding, Veneers. Wir sagen auch, wann wir abraten.","behandlungen/aufhellung.html","s-schmelz","Schmelz","beratung","Termin buchen"),
 ("Lange nicht da oder Angst","Ein erster Termin nur zum Kennenlernen, ohne Behandlung.","besuch.html#angst","schichten","Von vorn","kennenlernen","Kennenlernen buchen"),
 ("Zahnfleisch blutet","Oft ein frühes Zeichen für Parodontitis.","behandlungen/parodontitis.html","s-wurzel","Wurzel","beratung","Termin buchen"),
 ("Zähne fehlen, Prothese drückt","Krone, Brücke, Implantat oder Prothese im Vergleich.","behandlungen/prothesen.html","s-wurzel","Wurzel","beratung","Termin buchen"),
 ("Knirschen, Kiefer schmerzt","Wir untersuchen die Gelenke. Oft hilft eine Schiene für die Nacht.","behandlungen/aufbissschiene.html","s-kiefer","Kiefer","beratung","Termin buchen")]
HINT = {'Kontrolle und Reinigung': 'Die äußere Schicht. Hier entsteht Karies zuerst.', 'Farbe und Form': 'Die Farbe kommt vor allem aus dem Dentin darunter. Der Schmelz lässt sie durchscheinen.', 'Zahnfleisch blutet': 'Hier beginnt Parodontitis oft, lange bevor es wehtut.', 'Zähne fehlen, Prothese drückt': 'Hier sitzt die Wurzel im Knochen. Hier arbeitet auch ein Implantat.', 'Knirschen, Kiefer schmerzt': 'Hier kommen die Kräfte beim Kauen und Knirschen an.'}
def anl_row(t,d,href,anc,ln,g,cta):
    lay = anc[2:] if anc.startswith("s-") else ""
    chip = (f'<a class="an-layer" tabindex="-1" href="#{anc}" data-layer="{lay}" data-hint="{HINT.get(t,"")}">{ln}<span class="an-go" aria-hidden="true">Im Zahn ansehen</span><span class="vh"> – im Zahn ansehen: {t}</span></a>' if lay else '<span class="an-layer an-none" aria-hidden="true"></span>')
    return (f'<li><div class="an-left">{chip}'
            f'<a class="an-main" href="{href}"><span class="an-t">{t}</span></a></div>'
            f'<div class="an-right"><span class="an-d">{d}</span><span class="an-meta"><a href="besuch.html?grund={g}#termin">{cta}<span class="vh">: {t}</span></a></span></div></li>')
anl = "".join(anl_row(*x) for x in ANL)
PAIN = """<div class="anl-pain" aria-labelledby="h-pain">
      <h3 id="h-pain">Ein Zahn tut weh?</h3>
      <p><span data-if-open>Rufen Sie an. Wir sehen Sie in der Regel noch am selben Tag.</span><span data-if-closed hidden>Die Praxis ist jetzt geschlossen. Der zahnärztliche Notdienst hilft Ihnen.</span> Schwellung mit Atem- oder Schluckbeschwerden: sofort 112.</p>
      <div class="pain-acts"><a class="btn dark" data-if-open href="tel:+496900000000">Anrufen</a><a class="btn line" href="notfall.html#notdienst">Zahnärztlicher Notdienst</a><a class="pain-where" href="#s-pulpa" data-layer="pulpa" data-hint="Hier liegt die Pulpa, das Zahnmark. Von hier kommen viele Zahnschmerzen.">Wo der Schmerz entsteht</a></div>
    </div>"""

HOURS = [(1,"Montag","8 bis 18 Uhr"),(2,"Dienstag","8 bis 18 Uhr"),(3,"Mittwoch","8 bis 18 Uhr"),(4,"Donnerstag","8 bis 20 Uhr"),(5,"Freitag","8 bis 14 Uhr"),(6,"Samstag und Sonntag","geschlossen")]
hours = "".join(f'<tr data-d="{d}"><th scope="row">{n}<span class="vh today-t"> (heute)</span></th><td class="num">{h.replace(" Uhr","&nbsp;Uhr")}</td></tr>' for d,n,h in HOURS)

LD = '''<script type="application/ld+json">{"@context":"https://schema.org","@type":"Dentist","@id":"https://example.invalid/#praxis","name":"Zahnstudio","url":"https://example.invalid/","logo":"https://example.invalid/favicon.svg","image":"https://example.invalid/icon-512.png","telephone":"+49 69 0000 0000","medicalSpecialty":"Dentistry","areaServed":{"@type":"City","name":"Frankfurt am Main"},"address":{"@type":"PostalAddress","streetAddress":"Straße und Hausnummer","postalCode":"60000","addressLocality":"Frankfurt am Main","addressCountry":"DE"},"geo":{"@type":"GeoCoordinates","latitude":50.1109,"longitude":8.6821},"hasMap":"https://example.invalid/anfahrt","isAcceptingNewPatients":true,"openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday"],"opens":"08:00","closes":"18:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Thursday","opens":"08:00","closes":"20:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Friday","opens":"08:00","closes":"14:00"}]}</script>'''

BODY = f'''
<div class="zs-intro" aria-hidden="true"><div class="intro-in"><p class="intro-mm"><b>20</b><small> mm</small></p><svg class="intro-tooth" viewBox="-20 -10 240 420"><path class="ip" d="M55 388 C48 330 44 250 45 180 C44 160 46 140 50 126 C52 116 56 108 60 108 C66 108 70 118 78 124 C88 129 112 129 122 124 C130 118 136 110 142 110 C148 110 152 120 154 130 C157 146 158 162 157 180 C158 250 160 330 159 386 L157 387 C155 330 152 260 145 184 C143 176 137 172 130 170 C114 163 86 163 70 170 C64 172 60 176 58 184 C54 250 53 330 57 388 Z"/><path d="M14 150 C9 128 -2 96 -2 64 C-2 44 2 28 10 22 C14 19 18 18 24 16 C34 13 42 1 54 0 C68 0 80 12 88 22 C93 27 97 32 99 37 C99.6 38.6 100.6 38.6 101 37 C103 32 106 26 112 20 C122 10 134 1 146 2 C158 3 166 14 176 17 C182 18 186 20 190 23 C198 30 202 46 202 66 C202 100 192 128 186 150 C190 230 184 320 168 390 C164 398 154 401 150 394 C148 330 130 262 116 222 C110 211 90 211 84 222 C72 270 70 340 66 396 C62 403 52 402 48 394 C24 340 12 240 14 150 Z"/></svg><i class="intro-gum"></i></div></div>
<section class="hero wrap" aria-labelledby="h1">
  <p class="hero-meta"><span>Zahnarztpraxis in Frankfurt am Main</span><span class="hm-status"><span class="dot" aria-hidden="true"></span><span data-open-status>Öffnungszeiten</span></span><span class="hero-nd2" data-if-closed hidden>Jetzt geschlossen: <a href="notfall.html#notdienst">Zahnärztlicher Notdienst</a></span></p>
  <h1 id="h1" class="intro"><span>Zahnmedizin,</span> <span>die Sie verstehen.</span></h1>
  <div class="hero-row">
    <p class="lead">Für gesetzlich und privat Versicherte. Wir erklären jeden Befund, besprechen die Wege, die für Sie in Frage kommen, und begründen die Kosten, bevor etwas beginnt.</p>
    <div class="acts"><a class="btn dark" href="besuch.html#termin">Termin buchen</a><a class="btn line tel-btn" href="tel:+496900000000">069&nbsp;0000&nbsp;0000</a></div>
    <p class="hero-note">Ersttermine meist innerhalb einer Woche.</p>
  </div>
  <div class="hero-zero" aria-hidden="true"><span>0{NB}mm</span></div>
  <svg class="hero-tooth" viewBox="-30 -20 260 440" aria-hidden="true" focusable="false"><path class="ht-pulp" d="M55 388 C48 330 44 250 45 180 C44 160 46 140 50 126 C52 116 56 108 60 108 C66 108 70 118 78 124 C88 129 112 129 122 124 C130 118 136 110 142 110 C148 110 152 120 154 130 C157 146 158 162 157 180 C158 250 160 330 159 386 L157 387 C155 330 152 260 145 184 C143 176 137 172 130 170 C114 163 86 163 70 170 C64 172 60 176 58 184 C54 250 53 330 57 388 Z"/><path class="ht-line" pathLength="1" d="M14 150 C9 128 -2 96 -2 64 C-2 44 2 28 10 22 C14 19 18 18 24 16 C34 13 42 1 54 0 C68 0 80 12 88 22 C93 27 97 32 99 37 C99.6 38.6 100.6 38.6 101 37 C103 32 106 26 112 20 C122 10 134 1 146 2 C158 3 166 14 176 17 C182 18 186 20 190 23 C198 30 202 46 202 66 C202 100 192 128 186 150 C190 230 184 320 168 390 C164 398 154 401 150 394 C148 330 130 262 116 222 C110 211 90 211 84 222 C72 270 70 340 66 396 C62 403 52 402 48 394 C24 340 12 240 14 150 Z"/><line class="ht-gum" x1="-30" y1="150" x2="230" y2="150"/></svg>
</section>

<section class="anl-band" aria-labelledby="h-anl">
  <div class="wrap">
    <div class="head"><h2 id="h-anl">Was führt Sie zu uns?</h2><p class="lead">Sie müssen den Fachbegriff nicht kennen.</p></div>
    {PAIN}
    <ul class="anl">{anl}</ul>
  </div>
</section>

<section class="layers" id="schichten" aria-labelledby="h-sch">
<div class="l-atmo" aria-hidden="true"><p class="l-ghost"></p></div>
  <div class="wrap layers-head">
    <h2 id="h-sch">Vom Schmelz bis zur Wurzel</h2>
    <p class="lead">Ein Zahn hat Schichten. Jede braucht eine andere Behandlung, und jede bauen wir nach ihrem eigenen Vorbild nach. Scrollen Sie hinein.</p>
  </div>
  <div class="wrap threshold" aria-hidden="true"><span>0{NB}mm</span></div>
  <div class="layers-grid wrap">
    <div class="gauge">
      <div class="g-num" aria-hidden="true"><span id="g-mm">0</span><small>mm</small></div>
      <div class="g-fig"><div class="g-svg" aria-hidden="true">{TOOTH}<i class="g-mark"></i></div><p class="g-hint" aria-live="polite"></p></div>
      <div class="g-bar" aria-hidden="true"><i></i></div>
    </div>
    <div class="layer-stack">{layers}</div>
  </div>
  <div class="surface" id="oberflaeche"><div class="wrap surface-in"><div class="surf-text"><p>Der Zahn ist das Vorbild.</p><p class="surf-sub">Wir erhalten, was gesund ist, und bauen nur nach, was fehlt: in dem Aufbau, den die Natur angelegt hat.</p><a class="btn dark" href="besuch.html#termin">Termin buchen</a><p class="surf-more"><a href="praxis.html">Wie wir arbeiten</a><a href="praxis.html#ablauf">Ihr erster Termin</a><a href="praxis.html#team">Das Team</a></p></div><svg class="tooth-out" viewBox="-20 -10 240 420" aria-hidden="true" focusable="false"><path class="o-pulp" d="M55 388 C48 330 44 250 45 180 C44 160 46 140 50 126 C52 116 56 108 60 108 C66 108 70 118 78 124 C88 129 112 129 122 124 C130 118 136 110 142 110 C148 110 152 120 154 130 C157 146 158 162 157 180 C158 250 160 330 159 386 L157 387 C155 330 152 260 145 184 C143 176 137 172 130 170 C114 163 86 163 70 170 C64 172 60 176 58 184 C54 250 53 330 57 388 Z"/><path d="M14 150 C9 128 -2 96 -2 64 C-2 44 2 28 10 22 C14 19 18 18 24 16 C34 13 42 1 54 0 C68 0 80 12 88 22 C93 27 97 32 99 37 C99.6 38.6 100.6 38.6 101 37 C103 32 106 26 112 20 C122 10 134 1 146 2 C158 3 166 14 176 17 C182 18 186 20 190 23 C198 30 202 46 202 66 C202 100 192 128 186 150 C190 230 184 320 168 390 C164 398 154 401 150 394 C148 330 130 262 116 222 C110 211 90 211 84 222 C72 270 70 340 66 396 C62 403 52 402 48 394 C24 340 12 240 14 150 Z"/><path class="o-gum" d="M-20 120 C-8 119 2 124 8 133 C9 135 10 136 11 136 M220 120 C208 119 198 124 192 133 C191 135 190 136 189 136"/></svg></div></div>
</section>










<section class="sec-m dark" id="kontakt" aria-labelledby="h-kontakt">
  <div class="wrap contact">
    <div>
      <h2 id="h-kontakt">Termin und Anfahrt</h2>
      <p class="lead">Am Telefon meldet sich ein Mensch mit Namen. Ist die Leitung besetzt, rufen wir Sie in der Regel am selben Werktag zurück.</p>
      <a class="big" href="tel:+496900000000">069&nbsp;0000&nbsp;0000</a>
      <div class="acts"><a class="btn dark" href="besuch.html#termin">Termin buchen</a><a class="btn line" href="notfall.html">Notfall</a></div>
    </div>
    <div>
      <dl class="facts">
        <dt>Adresse</dt><dd>Straße und Hausnummer<br>60000 Frankfurt am Main</dd>
        <dt>Bahn</dt><dd>Haltestelle folgt</dd>
        <dt>Zugang</dt><dd>Stufenlos, Aufzug</dd>
        <dt>Sprachen</dt><dd>Deutsch, Englisch, Polnisch, Türkisch</dd>
        <dt>Karriere</dt><dd>Ab Eröffnung suchen wir Zahnmedizinische Fachangestellte (ZFA) und Fachkräfte für Prophylaxe.</dd>
      </dl>
      <h3 class="hours-h" id="h-hours">Öffnungszeiten</h3>
      <table class="hours" aria-labelledby="h-hours"><tbody>{hours}</tbody></table>
    </div>
  </div>
</section>
{LD}
'''
