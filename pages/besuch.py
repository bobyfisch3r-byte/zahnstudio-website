P = ""
TITLE = "Ihr Besuch: Termin, Online-Rezeption, Anfahrt – Zahnstudio Frankfurt"
DESC = "Termin buchen, Anamnesebogen ausfüllen, Röntgenbilder anfordern, Anfahrt und Öffnungszeiten der Zahnarztpraxis Zahnstudio in Frankfurt. Entwurf."
ACTIVE = "besuch"
SVC = [
 ("Termin buchen","Neuer Termin online, rund um die Uhr.","#termin"),
 ("Termin verschieben","Absagen oder verlegen, bis 24 Stunden vorher.","#"),
 ("Anamnesebogen","Vorab am Handy ausfüllen, verschlüsselt übertragen.","#"),
 ("Befunde und Röntgenbilder","Für Sie, Ihre Versicherung oder eine andere Praxis.","#"),
 ("Rechnungsfrage","Zu einer Rechnung oder einem Kostenplan.","#"),
 ("Bescheinigung","Arbeitsunfähigkeit, Bonusheft, Schulbescheinigung.","#"),
 ("Nachricht an die Praxis","Wir antworten am selben Werktag.","#"),
 ("Lob und Kritik","Geht direkt an die Praxisleitung.","#"),
]
svc = "".join(f'<a class="svc" href="{h}"><strong>{t}</strong><span>{d}</span><em>{"Formular folgt" if h=="#" else "Zur Buchung"}</em></a>' for t,d,h in SVC)
BODY = f'''
<div class="localnav"><div class="wrap"><strong>Ihr Besuch</strong>
  <a href="#termin">Termin</a><a href="#rezeption">Online-Rezeption</a><a class="opt" href="#erster-termin">Erster Termin</a><a class="opt" href="#angst">Angst</a><a href="#anfahrt">Anfahrt</a></div></div>
<nav class="wrap crumbs" aria-label="Brotkrumen"><ol><li><a href="index.html">Start</a></li><li aria-current="page">Ihr Besuch</li></ol></nav>

<section class="wrap phero" aria-labelledby="h1">
  <h1 id="h1">Ihr Besuch</h1>
  <p class="lead" style="margin-top:24px">Termin buchen, Unterlagen schicken, Fragen stellen: Was Sie sonst am Telefon erledigen, geht hier auch online.</p>
</section>

<section class="band" id="termin" aria-labelledby="h-termin" style="padding-top:0">
  <div class="wrap cost">
    <div>
      <h2 id="h-termin">Termin buchen</h2>
      <p class="lead" style="margin-top:20px">Vier Schritte, etwa zwei Minuten. Sie bekommen eine Bestätigung per E-Mail und eine Erinnerung am Vortag.</p>
      <p>Lieber am Telefon? <a href="tel:+496900000000">069&nbsp;0000&nbsp;0000</a></p>
      <p class="muted" style="font-size:17px">Bei Schmerzen rufen Sie bitte an, dann finden wir einen Termin am selben Tag. <a href="notfall.html">Notfall</a></p>
    </div>
    <div class="sheet">
      <ol class="steps" style="margin:0">
        <li><div><strong>Worum geht es?</strong>
          <span class="chips" role="group" aria-label="Besuchsgrund">
            <button type="button" data-grund="kontrolle" aria-pressed="false">Kontrolle</button>
            <button type="button" data-grund="zahnreinigung" aria-pressed="false">Zahnreinigung</button>
            <button type="button" data-grund="beratung" aria-pressed="false">Beratung</button>
            <button type="button" data-grund="beschwerden" aria-pressed="false">Beschwerden</button>
            <button type="button" data-grund="kennenlernen" aria-pressed="false">Kennenlernen ohne Behandlung</button>
          </span></div></li>
        <li><div><strong>Sind Sie neu bei uns, und wie sind Sie versichert?</strong>
          <span class="chips" data-choice role="group" aria-label="Neu oder bekannt"><button type="button" aria-pressed="false">Neu</button><button type="button" aria-pressed="false">Schon Patient</button></span>
          <span class="chips" data-choice role="group" aria-label="Versicherung"><button type="button" aria-pressed="false">Gesetzlich</button><button type="button" aria-pressed="false">Privat</button><button type="button" aria-pressed="false">Selbst zahlend</button></span></div></li>
        <li><div><strong>Wann passt es Ihnen?</strong><span>Freie Zeiten der nächsten Wochen, auch Donnerstagabend.</span></div></li>
        <li><div><strong>Ihre Angaben</strong><span>Name, Telefon, E-Mail. Nur was wir für den Termin brauchen, ohne Konto.</span>
          <label class="opt-l" for="wissen">Was sollen wir wissen? <span class="muted">(freiwillig, zum Beispiel Angst oder lange Pause)</span></label><textarea id="wissen" rows="3"></textarea></div></li>
      </ol>
      <p class="foot">Platzhalter. Das Buchungssystem wird nach Auswahl des Anbieters eingebunden, mit Serverstandort in der EU.</p>
    </div>
  </div>
</section>

<section class="band" id="rezeption" aria-labelledby="h-rez" style="background:var(--stein)">
  <div class="wrap">
    <div class="head"><h2 id="h-rez">Online-Rezeption</h2><p class="lead">Alles, wofür Sie sonst anrufen müssten. Ihre Angaben werden verschlüsselt übertragen.</p></div>
    <div class="services">{svc}</div>
  </div>
</section>

<div class="wrap">
  <section class="prose" id="erster-termin" aria-labelledby="h-erst">
    <h2 id="h-erst">Ihr erster Termin</h2>
    <div>
      <p class="lead">Rechnen Sie mit etwa einer Stunde. Wir nehmen uns Zeit, Sie und Ihre Zähne kennenzulernen.</p>
      <ol class="steps">
        <li><div><strong>Fragebogen vorab</strong><span>Sie füllen ihn zu Hause am Handy aus, auf Wunsch auch bei uns.</span></div></li>
        <li><div><strong>Untersuchung</strong><span>Zähne, Zahnfleisch, Kiefergelenke. Röntgen nur, wenn es nötig ist.</span></div></li>
        <li><div><strong>Gespräch</strong><span>Wir zeigen Ihnen, was wir sehen, und erklären, was wir empfehlen.</span></div></li>
        <li><div><strong>Ihr Plan, schriftlich</strong><span>Größere Behandlungen beginnen frühestens beim nächsten Termin.</span></div></li>
      </ol>
      <h3 style="margin-top:32px">Bitte mitbringen</h3>
      <ul class="check" style="margin-top:12px">
        <li>Versichertenkarte und, falls vorhanden, Bonusheft</li>
        <li>Liste Ihrer Medikamente</li>
        <li>Röntgenbilder oder Befunde der letzten Jahre, wenn Sie sie haben</li>
        <li>Implantatpass oder Allergiepass</li>
      </ul>
    </div>
  </section>

  <section class="prose" id="angst" aria-labelledby="h-angst">
    <h2 id="h-angst">Angst vor dem Zahnarzt</h2>
    <div>
      <p class="lead">Viele Menschen gehen ungern zum Zahnarzt, manche seit Jahren nicht mehr. Sagen Sie es uns bei der Buchung, dann planen wir anders.</p>
      <ul class="check">
        <li>Ein erster Termin nur zum Kennenlernen, ohne Behandlung</li>
        <li>Sie bestimmen das Tempo und können jederzeit ein Handzeichen geben</li>
        <li>Wir sagen vorher, was wir tun und wie lange es dauert</li>
        <li>Längere Termine, damit nichts in Eile geschieht</li>
      </ul>
      <p class="muted" style="font-size:17px">Eine Behandlung mit Lachgas zur Beruhigung ist geplant. Bis dahin nehmen wir uns mehr Zeit und gehen in kleinen Schritten vor. <span class="ph-tag">Lachgas geplant</span></p>
    </div>
  </section>

  <section class="prose" id="zugang" aria-labelledby="h-zug">
    <h2 id="h-zug">Barrierefreiheit und Sprachen</h2>
    <div>
      <dl class="facts" style="font-size:18px">
        <dt>Zugang</dt><dd>Stufenlos, Aufzug, breite Türen <span class="ph-tag">Platzhalter</span></dd>
        <dt>Rollstuhl</dt><dd>Behandlungszimmer mit Platz zum Umsetzen</dd>
        <dt>Hören</dt><dd>Termine auch per E-Mail und Nachricht, ohne Telefonat</dd>
        <dt>Sprachen</dt><dd>Deutsch, Englisch, Polnisch, Türkisch <span class="ph-tag">Platzhalter</span></dd>
        <dt>Begleitung</dt><dd>Angehörige und Dolmetschende sind willkommen</dd>
      </dl>
      <p style="margin-top:20px"><a href="#">Erklärung zur Barrierefreiheit dieser Website</a> · <a href="#">Leichte Sprache</a></p>
    </div>
  </section>
</div>

<section class="dark band" id="anfahrt" aria-labelledby="h-an">
  <div class="wrap contact">
    <div>
      <h2 id="h-an">Anfahrt und Öffnungszeiten</h2>
      <a class="big" href="tel:+496900000000">069&nbsp;0000&nbsp;0000</a>
      <div class="map" role="img" aria-label="Karte folgt">Karte lädt erst nach Zustimmung, ohne Tracking</div>
    </div>
    <div>
      <dl class="facts">
        <dt>Adresse</dt><dd>Straße und Hausnummer<br>60000 Frankfurt am Main</dd>
        <dt>Bahn</dt><dd>U-Bahn und S-Bahn: Haltestelle folgt, 3 Minuten zu Fuß</dd>
        <dt>Auto</dt><dd>Parkhaus in der Nähe, folgt</dd>
        <dt>Fahrrad</dt><dd>Stellplätze vor dem Haus</dd>
      </dl>
      <table class="hours" style="margin-top:32px" aria-label="Öffnungszeiten">
        <tbody>
          <tr data-d="1"><td>Montag</td><td class="num">8–18 Uhr</td></tr>
          <tr data-d="2"><td>Dienstag</td><td class="num">8–18 Uhr</td></tr>
          <tr data-d="3"><td>Mittwoch</td><td class="num">8–18 Uhr</td></tr>
          <tr data-d="4"><td>Donnerstag</td><td class="num">8–20 Uhr</td></tr>
          <tr data-d="5"><td>Freitag</td><td class="num">8–14 Uhr</td></tr>
          <tr data-d="6"><td>Samstag, Sonntag</td><td class="num">geschlossen</td></tr>
        </tbody>
      </table>
      <ul class="pay"><li>girocard</li><li>Visa</li><li>Mastercard</li><li>Apple Pay</li><li>Google Pay</li></ul>
    </div>
  </div>
</section>
'''
