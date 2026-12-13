P = ""
TITLE = "Kosten und Preisorientierung – Zahnstudio Frankfurt"
DESC = "Was eine Zahnbehandlung im Zahnstudio kostet: Kassenleistung, Eigenanteil, Gebührenordnung, Bonusheft und Bezahlung. Entwurf."
ACTIVE = "kosten"
S = "Spanne folgt"
TABLES = [
 ("vorsorge","Vorsorge","Untersuchung und Reinigung.",[
   ("Untersuchung","gesetzlich versichert","BEMA 01","über die Kasse",""),
   ("Untersuchung","privat versichert","GOZ 0010",S,"1"),
   ("Professionelle Zahnreinigung","je nach Zahnzahl und Aufwand","GOZ 1040",S,"1,3"),
 ]),
 ("fuellungen","Füllungen","Pro Zahn. Die Kasse zahlt eine plastische Füllung; wählen Sie ein aufwendigeres Verfahren, tragen Sie die Mehrkosten.",[
   ("Kassenfüllung","Regelversorgung","BEMA 13","über die Kasse",""),
   ("Kunststofffüllung in Schichttechnik","Mehrkosten gegenüber der Kassenfüllung","GOZ 2060–2120",S,"1,2"),
   ("Keramik-Inlay","Laborgefertigt","GOZ 2150–2170",S,"1,2,4"),
 ]),
 ("wurzel","Wurzelbehandlung","Ist der Zahn erhaltungswürdig, übernimmt die Kasse die Behandlung. Zusätzliche Verfahren werden privat berechnet.",[
   ("Wurzelbehandlung","Kassenleistung bei erhaltungswürdigem Zahn","BEMA","über die Kasse",""),
   ("Zusatzleistungen je Kanal","z. B. elektronische Längenmessung, maschinelle Aufbereitung","GOZ 2400 u. a.",S,"1,3"),
 ]),
 ("zahnersatz","Zahnersatz","Gesetzlich Versicherte erhalten einen Festzuschuss, der vom Befund abhängt, nicht von der gewählten Versorgung.",[
   ("Krone, Regelversorgung","Metall, im sichtbaren Bereich verblendet","Festzuschuss",S,"1,2,4,5"),
   ("Vollkeramische Krone","Eigenanteil nach Festzuschuss","GOZ 2210",S,"1,2,4,5"),
   ("Brücke, drei Glieder","Eigenanteil nach Festzuschuss","GOZ 5010 ff.",S,"1,2,4,5"),
   ("Implantat mit Krone","Einzelzahn, ohne Knochenaufbau","GOZ 9010 ff.",S,"1,3,4"),
   ("Teilprothese","Eigenanteil nach Festzuschuss","GOZ 5200 ff.",S,"1,2,4,5"),
 ]),
 ("paro","Parodontitis","Die systematische Behandlung ist für gesetzlich Versicherte eine Kassenleistung nach Antrag.",[
   ("Parodontitis-Behandlung","gesetzlich versichert, nach Genehmigung","BEMA (PAR)","über die Kasse",""),
   ("Nachsorge (UPT)","gesetzlich versichert, im Rahmen der Richtlinie","BEMA (UPT)","über die Kasse",""),
   ("Parodontitis-Behandlung","privat versichert","GOZ 4000 ff.",S,"1,3"),
 ]),
 ("aesthetik","Ästhetik","Keine Kassenleistung. Wir beraten Sie auch, wenn wir abraten.",[
   ("Aufhellung in der Praxis","nach professioneller Zahnreinigung","GOZ",S,"1,3"),
   ("Veneer","je Zahn, Keramik","GOZ 2220",S,"1,4"),
   ("Aligner","je nach Umfang der Korrektur","GOZ",S,"1,3"),
 ]),
 ("diagnostik","Diagnostik und Funktion","",[
   ("3D-Röntgen (DVT)","nur nach Untersuchung und bei Indikation","GOÄ 5370",S,"1"),
   ("Aufbissschiene","gesetzlich versichert, bei Indikation","BEMA K1","über die Kasse",""),
   ("Funktionsanalyse","bei Kiefergelenkbeschwerden","GOZ 8000 ff.",S,"1,3"),
 ]),
]
def fn(s):
    return "".join(f'<sup><a href="#fn{n}" aria-label="Fußnote {n}">{n}</a></sup>' for n in s.split(",") if n)
tables = "".join(
 f'<section class="pgroup" id="{a}" aria-labelledby="t-{a}"><h3 id="t-{a}">{t}</h3>' + (f'<p>{d}</p>' if d else '') +
 '<div class="sheet" style="padding:clamp(16px,2.4vw,32px)"><table class="ptable"><thead><tr><th scope="col">Leistung</th><th scope="col" class="code">Abrechnung</th><th scope="col" class="num">Ihr Anteil</th></tr></thead><tbody>' +
 "".join(f'<tr><td>{l}<small>{v}</small></td><td class="code">{c}</td><td class="num">{p}{fn(f)}</td></tr>' for l,v,c,p,f in rows) +
 '</tbody></table></div></section>' for a,t,d,rows in TABLES)
BODY = f'''
<div class="localnav"><div class="wrap"><strong>Kosten</strong>
  <a href="#preise">Preise</a><a href="#kasse">Gesetzlich</a><a class="opt" href="#privat">Privat</a><a class="opt" href="#bonusheft">Bonusheft</a><a href="#zahlung">Bezahlen</a>
  <a class="btn dark" href="besuch.html#termin">Termin buchen</a></div></div>
<nav class="wrap crumbs" aria-label="Brotkrumen"><ol><li><a href="index.html">Start</a></li><li aria-current="page">Kosten</li></ol></nav>

<section class="wrap phero" aria-labelledby="h1">
  <h1 id="h1">Kosten, bevor etwas beginnt</h1>
  <div class="hero-row">
    <p class="lead">Hier sehen Sie, wie wir abrechnen und in welcher Spanne Ihr Anteil üblicherweise liegt. Verbindlich ist nur Ihr persönlicher Kostenplan, den Sie nach der Untersuchung schriftlich bekommen, kostenlos und ohne Verpflichtung.</p>
    <div class="acts"><a class="btn dark" href="#preise">Zur Preisliste</a><a class="btn line" href="besuch.html#rezeption">Kostenfrage stellen</a></div>
  </div>
  <dl class="facts-row">
    <div class="fact"><dt>Kassenleistungen</dt><dd>Direkt mit der Kasse<small>Sie zahlen nichts dazu</small></dd></div>
    <div class="fact"><dt>Eigenanteil</dt><dd>Vorher schriftlich<small>Spanne mit Gründen</small></dd></div>
    <div class="fact"><dt>Bedenkzeit</dt><dd>Immer<small>Größere Behandlungen nie am selben Tag</small></dd></div>
    <div class="fact"><dt>Zweite Meinung</dt><dd>Willkommen<small>Wir geben Ihnen Plan und Bilder mit</small></dd></div>
  </dl>
</section>

<div class="wrap">
  <section class="prose" id="preise" aria-labelledby="h-preise">
    <div><h2 id="h-preise">Preisorientierung</h2><p class="muted" style="margin-top:16px;font-size:17px">Was Sie selbst zahlen, hängt vom Befund ab: wie viele Zähne, in welchem Zustand, welche Versorgung Sie wählen. Deshalb nennen wir Spannen und keine Festpreise.</p></div>
    <div>
      <div class="notice" style="margin-bottom:32px"><strong>Entwurf</strong><span>Die Spannen werden aus der Kalkulation der Praxis übernommen und vor Veröffentlichung rechtlich geprüft. Gebührennummern sind zur Orientierung angegeben.</span></div>
      <ul class="ptoc">{"".join(f'<li><a href="#{a}">{t}</a></li>' for a,t,_,_ in TABLES)}</ul>
      {tables}
      <h3 style="margin:40px 0 12px">Hinweise</h3>
      <ol class="notes">
        <li id="fn1">Orientierung, kein Angebot. Ihr Anteil hängt vom Befund ab und wird nach der Untersuchung in einem schriftlichen Kostenplan festgehalten.</li>
        <li id="fn2">Für gesetzlich Versicherte gibt es häufig eine Versorgung ohne oder mit geringerem Eigenanteil. Wir zeigen sie Ihnen immer mit.</li>
        <li id="fn3">Abrechnung nach der Gebührenordnung für Zahnärzte (GOZ). Der Steigerungssatz richtet sich nach Schwierigkeit und Zeitaufwand und wird vorher vereinbart.</li>
        <li id="fn4">Enthält Material- und Laborkosten. Der Zahnersatzpass nennt Labor, Material und die beteiligten Personen.</li>
        <li id="fn5">Der Festzuschuss der Kasse wird abgezogen. Mit lückenlosem Bonusheft fällt er höher aus.</li>
      </ol>
    </div>
  </section>

  <section class="prose" id="kasse" aria-labelledby="h-kasse">
    <h2 id="h-kasse">Gesetzlich versichert</h2>
    <div>
      <p class="lead">Kontrolle, Röntgen, Kassenfüllungen, Wurzelbehandlung erhaltungswürdiger Zähne und die Parodontitis-Behandlung zahlt die Krankenkasse. Wir rechnen direkt mit ihr ab.</p>
      <p>Beim <strong>Zahnersatz</strong> zahlt die Kasse einen Festzuschuss. Vorher erstellen wir einen Heil- und Kostenplan, den Sie bei Ihrer Kasse einreichen. Erst wenn er genehmigt ist, beginnen wir.</p>
      <ol class="steps">
        <li><div><strong>Untersuchung und Gespräch</strong><span>Sie sehen alle Möglichkeiten, auch die Regelversorgung.</span></div></li>
        <li><div><strong>Heil- und Kostenplan</strong><span>Wir erklären jede Zeile und geben Ihnen den Plan mit.</span></div></li>
        <li><div><strong>Genehmigung durch die Kasse</strong><span>Meist innerhalb weniger Wochen.</span></div></li>
        <li><div><strong>Behandlung und Rechnung</strong><span>Ihr Anteil entspricht dem Plan. Ändert sich etwas, sprechen wir vorher mit Ihnen.</span></div></li>
      </ol>
      <h3 style="margin-top:32px">Bei geringem Einkommen</h3>
      <p>Wer ein geringes Einkommen hat, kann bei der Kasse die Härtefallregelung beantragen. Dann übernimmt sie die Regelversorgung beim Zahnersatz in voller Höhe. Wir helfen Ihnen beim Antrag.</p>
    </div>
  </section>

  <section class="prose" id="privat" aria-labelledby="h-privat">
    <h2 id="h-privat">Privat versichert und Zusatzversicherung</h2>
    <div>
      <p>Sie erhalten eine Rechnung nach der Gebührenordnung für Zahnärzte und reichen sie bei Ihrer Versicherung oder Beihilfe ein. Vor größeren Behandlungen bekommen Sie einen Kostenplan, den Sie vorab zur Prüfung einreichen können.</p>
      <p>Haben Sie eine Zahnzusatzversicherung, prüfen wir gern mit Ihnen, welche Leistungen sie abdeckt. Welche Versicherung Sie abschließen, entscheiden Sie selbst; wir empfehlen keine Anbieter.</p>
      <p class="muted" style="font-size:17px">Zahnbehandlungen, die Sie selbst zahlen, können steuerlich als außergewöhnliche Belastung zählen. Fragen Sie dazu Ihre Steuerberatung.</p>
    </div>
  </section>

  <section class="prose" id="bonusheft" aria-labelledby="h-bonus">
    <h2 id="h-bonus">Bonusheft</h2>
    <div>
      <p class="lead">Je länger Sie regelmäßig zur Kontrolle gehen, desto höher ist der Zuschuss der Kasse beim Zahnersatz.</p>
      <div class="sheet"><table>
        <thead><tr><th scope="col">Nachweis im Bonusheft</th><th scope="col" class="num">Festzuschuss</th></tr></thead>
        <tbody>
          <tr><td>Ohne lückenlosen Nachweis</td><td class="num">60 %</td></tr>
          <tr><td>Fünf Jahre lückenlos</td><td class="num">70 %</td></tr>
          <tr><td>Zehn Jahre lückenlos</td><td class="num">75 %</td></tr>
        </tbody></table>
        <p class="foot">Prozent der Kosten der Regelversorgung. Vor Livegang mit aktuellem Stand abgleichen.</p></div>
    </div>
  </section>

  <section class="prose" id="zahlung" aria-labelledby="h-zahl">
    <h2 id="h-zahl">Bezahlen</h2>
    <div>
      <p>Sie können in der Praxis mit Karte zahlen oder die Rechnung überweisen. Für größere Beträge ist eine Zahlung in Raten über einen Abrechnungspartner geplant. <span class="ph-tag">Partner folgt</span></p>
      <ul class="pay"><li>girocard</li><li>Visa</li><li>Mastercard</li><li>Apple Pay</li><li>Google Pay</li><li>Überweisung</li></ul>
    </div>
  </section>

  <section class="prose" aria-labelledby="h-faq">
    <h2 id="h-faq">Häufige Fragen</h2>
    <div class="faq">
      <details><summary>Warum nennen Sie keine Festpreise?</summary><div><p>Weil zwei Kronen selten gleich sind. Der Preis hängt davon ab, wie der Zahn aussieht, welches Material Sie wählen und wie aufwendig die Behandlung ist. Eine Zahl ohne Befund wäre geraten.</p></div></details>
      <details><summary>Kostet der Kostenplan etwas?</summary><div><p>Nein. Der Heil- und Kostenplan für gesetzlich Versicherte und der Kostenplan für Privatleistungen sind für Sie kostenlos.</p></div></details>
      <details><summary>Kann ich mit meinem Plan eine zweite Meinung einholen?</summary><div><p>Ja. Sie bekommen den Plan und auf Wunsch Ihre Röntgenbilder mit. Wir nehmen Ihnen das nicht übel.</p></div></details>
      <details><summary>Gibt es eine Garantie auf Zahnersatz?</summary><div><p>Für Zahnersatz gilt die gesetzliche Gewährleistung von zwei Jahren. Ob und in welchem Umfang darüber hinaus eine Garantie gilt, richtet sich nach unserem Partnerlabor. Die Bedingungen nennen wir Ihnen schriftlich, bevor die Behandlung beginnt. <span class="ph-tag">Partnerlabor folgt</span></p></div></details>
      <details><summary>Kann ich in Raten zahlen?</summary><div><p>Geplant ist eine Ratenzahlung über einen Abrechnungspartner. Die Bedingungen stehen dann in Ihrem Kostenplan. <span class="ph-tag">Partner folgt</span></p></div></details>
      <details><summary>Was passiert, wenn die Behandlung teurer wird?</summary><div><p>Zeigt sich während der Behandlung etwas Unerwartetes, unterbrechen wir und sprechen mit Ihnen, bevor zusätzliche Kosten entstehen.</p></div></details>
    </div>
  </section>
</div>
<section class="dark band" style="padding-block:clamp(56px,7vw,96px)" aria-labelledby="h-cta">
  <div class="wrap jobs">
    <div><h2 id="h-cta">Ihr persönlicher Kostenplan</h2><p class="lead" style="margin-top:16px">Kommen Sie zur Untersuchung. Den Plan nehmen Sie mit nach Hause und entscheiden in Ruhe.</p></div>
    <div class="acts"><a class="btn light" href="besuch.html#termin">Termin buchen</a></div>
  </div>
</section>
'''
