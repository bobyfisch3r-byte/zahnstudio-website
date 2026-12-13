P = ""
TITLE = "Zahnärztlicher Notfall in Frankfurt – Zahnstudio"
DESC = "Zahnschmerzen, ausgeschlagener Zahn, Schwellung: was Sie jetzt tun können, wann Sie uns erreichen und wer außerhalb der Sprechzeiten hilft. Entwurf."
ACTIVE = "notfall"
HELP = [
 ("Zahnschmerzen","Nicht auf der Seite kauen, sehr heiße und kalte Speisen meiden. Schmerzmittel nur nach Packungsbeilage; bei Unsicherheit fragen Sie in der Apotheke. Wärme vermeiden."),
 ("Zahn ausgeschlagen","Den Zahn an der Krone anfassen, nicht an der Wurzel. Nicht abwischen oder trocknen. In einer Zahnrettungsbox aus der Apotheke oder in kalter H-Milch aufbewahren und sofort kommen. Je schneller, desto besser."),
 ("Zahn abgebrochen","Bruchstück aufbewahren, feucht halten. Scharfe Kanten mit Zahnwachs oder zuckerfreiem Kaugummi abdecken."),
 ("Schwellung im Gesicht","Von außen kühlen, mit einem Tuch zwischen Haut und Kühlpack. Keine Wärme. Wird das Schlucken oder Atmen schwer: 112."),
 ("Blutung nach Zahnentfernung","Eine saubere Mullkompresse 20 bis 30 Minuten fest aufbeißen. Nicht spülen, Kopf hoch lagern. Hört es nicht auf, melden Sie sich."),
 ("Krone oder Füllung verloren","Krone aufbewahren und mitbringen. Nicht mit Klebstoff aus dem Haushalt einsetzen. Die Stelle sauber halten."),
]
helps = "".join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t,d in HELP)
BODY = f'''
<nav class="wrap crumbs" aria-label="Brotkrumen"><ol><li><a href="index.html">Start</a></li><li aria-current="page">Notfall</li></ol></nav>
<section class="wrap phero" aria-labelledby="h1" style="padding-bottom:40px">
  <h1 id="h1">Notfall</h1>
  <p class="lead" style="margin-top:24px">Bei Zahnschmerzen, Unfällen und Schwellungen bekommen Sie während unserer Sprechzeiten einen Termin am selben Tag. Außerhalb hilft der zahnärztliche Notdienst.</p>
  <p class="meta"><span><span class="dot" aria-hidden="true"></span><span data-open-status>Öffnungszeiten</span></span></p>
  <p class="hero-nd" data-if-closed hidden>Die Praxis ist jetzt geschlossen. <a href="#notdienst">Zum zahnärztlichen Notdienst</a></p>
</section>

<div class="wrap">
  <div class="triage">
    <div class="tri a"><h3>Lebensgefahr</h3><p>Starke Schwellung mit Atemnot oder Schluckbeschwerden, hohes Fieber, starke Blutung nach einem Unfall, Bewusstlosigkeit.</p><a class="big" href="tel:112">112</a></div>
    <div class="tri b"><h3 data-if-open>Wir sind jetzt da</h3><h3 data-if-closed hidden>Während der Sprechzeiten</h3><p>Rufen Sie an und sagen Sie, dass es ein Notfall ist. Sie bekommen einen Termin am selben Tag, auch als neue Patientin oder neuer Patient.</p><a class="big" href="tel:+496900000000">069&nbsp;0000&nbsp;0000</a></div>
    <div class="tri c" id="notdienst"><h3>Abends, am Wochenende, an Feiertagen</h3><p>Der zahnärztliche Notdienst in Frankfurt und Hessen nennt die diensthabende Praxis.</p><p style="margin-top:8px"><strong>Notdienstnummer</strong> <span class="ph-tag">wird vor Livegang geprüft</span></p><p class="muted">Apotheken-Notdienst: <a href="https://www.aponet.de/apotheke/notdienstsuche">aponet.de</a></p></div>
  </div>

  <section class="prose" style="margin-top:clamp(56px,7vw,96px)" aria-labelledby="h-selbst">
    <div><h2 id="h-selbst">Was Sie jetzt selbst tun können</h2><p class="muted" style="margin-top:16px;font-size:17px">Diese Hinweise ersetzen keine Untersuchung. Sie helfen, die Zeit bis zum Termin zu überbrücken.</p></div>
    <div class="selfhelp" style="grid-template-columns:repeat(2,minmax(0,1fr))">{helps}</div>
  </section>

  <section class="prose" aria-labelledby="h-mit">
    <h2 id="h-mit">Was Sie mitbringen</h2>
    <ul class="check">
      <li>Versichertenkarte oder Nachweis Ihrer Versicherung, dazu einen Ausweis</li>
      <li>Liste Ihrer Medikamente, besonders Blutverdünner</li>
      <li>Ausgeschlagenen Zahn, Bruchstück oder Krone, wenn vorhanden</li>
    </ul>
  </section>

  <section class="prose" aria-labelledby="h-ablauf">
    <h2 id="h-ablauf">So läuft der Notfalltermin</h2>
    <div>
      <p>Im Notfall behandeln wir das, was jetzt nötig ist: Schmerzen lindern, eine Entzündung versorgen, einen Zahn sichern. Für alles Weitere vereinbaren wir einen eigenen Termin, damit Sie in Ruhe entscheiden können.</p>
      <p>Sind Sie bei einer anderen Praxis in Behandlung, schicken wir dorthin auf Wunsch einen kurzen Bericht und die Röntgenbilder.</p>
    </div>
  </section>

  <section class="prose" aria-labelledby="h-faq">
    <h2 id="h-faq">Häufige Fragen</h2>
    <div class="faq">
      <details><summary>Behandeln Sie auch, wenn ich noch nicht Patient bin?</summary><div><p>Ja. Im Notfall bekommen Sie während der Sprechzeiten einen Termin am selben Tag.</p></div></details>
      <details><summary>Was kostet ein Notfalltermin?</summary><div><p>Für gesetzlich Versicherte ist die Notfallbehandlung eine Kassenleistung. Privat Versicherte erhalten eine Rechnung nach der Gebührenordnung. Wird mehr als die Notversorgung nötig, sprechen wir vorher über die Kosten.</p></div></details>
      <details><summary>Muss ich lange warten?</summary><div><p>Wir planen täglich feste Zeiten für Notfälle ein. Die Wartezeit hängt davon ab, wie viele Notfälle an dem Tag kommen; am Telefon sagen wir Ihnen, wann Sie kommen können.</p></div></details>
    </div>
  </section>
</div>
'''
