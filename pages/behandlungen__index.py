P = "../"
TITLE = "Behandlungen – Zahnstudio Frankfurt"
DESC = "Alle Behandlungen der Zahnarztpraxis Zahnstudio in Frankfurt: Vorsorge, Zahnerhalt, Zahnersatz, Ästhetik, Funktion. Entwurf."
ACTIVE = "beh"
INFO = {
 "kontrolle-und-beratung":"Halbjährliche Untersuchung, Befund in Ruhe erklärt.",
 "zahnreinigung":"Beläge und Verfärbungen entfernen, Pflege für zu Hause.",
 "parodontitis":"Entzündetes Zahnfleisch behandeln, bevor Zähne locker werden.",
 "nachsorge":"Regelmäßige Kontrolle nach einer Parodontitis-Behandlung.",
 "fuellungen":"Kunststoff, Keramik oder Kassenfüllung im Vergleich.",
 "inlays":"Laborgefertigte Füllungen aus Keramik für größere Defekte.",
 "schmerzbehandlung":"Ursache finden, Schmerz lindern, Termin am selben Tag.",
 "wurzelbehandlung":"Einen entzündeten Zahn erhalten statt entfernen.",
 "kronen":"Einen geschwächten Zahn schützen, mit Pass zur Herkunft.",
 "bruecken":"Eine Lücke schließen, gestützt auf Nachbarzähne.",
 "implantate":"Ein Zahn ersetzt, ohne Nachbarzähne zu beschleifen.",
 "prothesen":"Herausnehmbarer Zahnersatz, teilweise oder vollständig.",
 "3d-roentgen":"Dreidimensionales Bild für Planung und unklare Befunde.",
 "veneers":"Dünne Keramikschalen für Form und Farbe einzelner Zähne.",
 "bonding":"Kleine Korrekturen mit Kunststoff, ohne Beschleifen.",
 "aufhellung":"Hellere Zähne in der Praxis oder mit Schiene zu Hause.",
 "aligner":"Zahnfehlstellungen mit durchsichtigen Schienen korrigieren.",
 "aufbissschiene":"Schutz bei Knirschen und Pressen in der Nacht.",
 "kiefergelenk":"Schmerz, Knacken oder eingeschränkte Mundöffnung abklären.",
 "zahnentfernung":"Schonend, mit Nachsorge und Hinweisen für danach.",
 "mundgeruch":"Ursachen finden, meist im Mund, manchmal nicht.",
}
groups = ""
for g,a,items in GROUPS:
    rows = "".join(
      f'<li id="b-{s}"><a class="svc" href="{tlink(P,s)}"><strong>{n}</strong><span>{INFO[s]}</span><em>{"Zur Seite" if s in BUILT else "Seite folgt"}</em></a></li>'
      for n,s in items)
    groups += f'<section class="pgroup" id="{a}" aria-labelledby="g-{a}"><h3 id="g-{a}">{g}</h3><ul class="services" style="list-style:none;padding:0;margin:20px 0 0">{rows}</ul></section>'
BODY = f'''
<div class="localnav"><div class="wrap"><strong>Behandlungen</strong>{"".join(f'<a href="#{a}">{g}</a>' for g,a,_ in GROUPS)}<a class="btn dark" href="../besuch.html#termin">Termin buchen</a></div></div>
<nav class="wrap crumbs" aria-label="Brotkrumen"><ol><li><a href="../index.html">Start</a></li><li aria-current="page">Behandlungen</li></ol></nav>
<section class="wrap phero" aria-labelledby="h1">
  <h1 id="h1">Alle Behandlungen</h1>
  <p class="lead" style="margin-top:24px">21 Behandlungen in fünf Bereichen. Jede Seite erklärt Ablauf, Dauer, Alternativen und Kosten, und was die Kasse übernimmt.</p>
</section>
<div class="wrap" style="padding-bottom:clamp(64px,8vw,120px)">{groups}
  <div class="notice" style="margin-top:40px"><strong>Kinder und Kieferorthopädie</strong><span>Kinder behandeln wir im Notfall und in der Grundversorgung. Für umfassende Kinderbehandlung und Kieferorthopädie empfehlen wir im Einzelfall Partnerpraxen.</span></div>
</div>
'''
