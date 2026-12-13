P = ""
TITLE = "Patientenkonto und App – Zahnstudio Frankfurt"
DESC = "Mein Zahnstudio: Termine, Kostenpläne, Rechnungen, Befunde, Bonusheft und Zahnersatzpass an einem Ort. Im Browser und als App. Entwurf."
ACTIVE = "konto"
FEAT = [
 ("Termine","Buchen, verschieben, absagen. Erinnerung am Vortag und Hinweis, wann die nächste Kontrolle fällig ist."),
 ("Vor dem Termin","Anamnesebogen und Aufklärungen in Ruhe zu Hause lesen und ausfüllen. Ändert sich etwas, aktualisieren Sie es selbst."),
 ("Kostenpläne","Heil- und Kostenplan und Privatkostenplan mit Erklärung jeder Position. Zustimmen per digitaler Unterschrift, wenn Sie so weit sind."),
 ("Rechnungen","Alle Rechnungen als PDF zum Einreichen bei Versicherung oder Beihilfe. Bezahlen per Karte oder Überweisung."),
 ("Befunde und Bilder","Röntgenbilder, Fotos und Befunde, die wir mit Ihnen besprochen haben. Mit einem Klick an eine andere Praxis weitergeben."),
 ("Bonusheft digital","Jede Kontrolle wird eingetragen. Sie sehen, wie viele Jahre lückenlos sind und was das für den Festzuschuss bedeutet."),
 ("Zahnersatzpass","Zu jeder Krone, Brücke und jedem Implantat: Material, Labor, Datum und die Menschen, die daran gearbeitet haben."),
 ("Nachrichten","Fragen an die Praxis, Antwort am selben Werktag. Für Gesundheitsdaten statt E-Mail."),
]
feat = "".join(f'<div class="kf"><h3>{a}</h3><p>{b}</p></div>' for a,b in FEAT)
BODY = f'''
<div class="localnav"><div class="wrap"><strong>Patientenkonto</strong>
  <a href="#funktionen">Funktionen</a><a href="#sicherheit">Sicherheit</a><a href="#app">App</a><a href="#anmelden">Anmelden</a></div></div>
<nav class="wrap crumbs" aria-label="Brotkrumen"><ol><li><a href="index.html">Start</a></li><li aria-current="page">Patientenkonto und App</li></ol></nav>

<section class="wrap phero konto-hero" aria-labelledby="h1">
  <div>
    <h1 id="h1">Ihre Zähne, Ihre Unterlagen, an einem Ort.</h1>
    <p class="lead" style="margin-top:24px">Mit dem Patientenkonto <span class="name">Mein Zahnstudio</span> haben Sie Termine, Kostenpläne, Rechnungen und Befunde jederzeit dabei, im Browser und als App auf Ihrem Handy.</p>
    <div class="acts" style="margin-top:28px"><a class="btn dark" href="#anmelden">Anmelden</a><a class="btn line" href="#funktionen">Was das Konto kann</a></div>
    <p class="credit" style="margin-top:16px">Kostenlos für alle Patientinnen und Patienten. Freiwillig: Alles geht auch weiterhin am Telefon und auf Papier.</p>
  </div>
  <div class="phone" aria-label="Beispielansicht des Patientenkontos" role="img">
    <div class="ph-screen">
      <div class="ph-top"><span>Mein Zahnstudio</span><span class="ph-av" aria-hidden="true">AM</span></div>
      <p class="ph-hi">Guten Morgen, Anna</p>
      <div class="ph-card dark"><small>Nächster Termin</small><strong>Do, 12. Dezember · 17:30</strong><span>Kontrolle und Zahnreinigung</span></div>
      <div class="ph-card"><small>Wartet auf Sie</small><strong>Kostenplan Krone 36</strong><span>Erklärt, mit Bedenkzeit</span><em>Ansehen</em></div>
      <div class="ph-row">
        <div class="ph-card"><small>Bonusheft</small><strong>6 Jahre</strong><span>lückenlos</span></div>
        <div class="ph-card"><small>Rechnungen</small><strong>2</strong><span>als PDF</span></div>
      </div>
      <div class="ph-card"><small>Zahnersatzpass</small><strong>Krone 21, Vollkeramik</strong><span>Labor Vorname Nachname</span></div>
    </div>
  </div>
</section>

<section class="band" id="funktionen" aria-labelledby="h-fun" style="padding-top:0">
  <div class="wrap">
    <div class="head"><h2 id="h-fun">Was das Konto kann</h2><p class="lead">Acht Dinge, für die Sie sonst anrufen, Papier sammeln oder warten müssten.</p></div>
    <div class="kfeat">{feat}</div>
  </div>
</section>

<section class="dark band" id="sicherheit" aria-labelledby="h-sich">
  <div class="wrap">
    <div class="head"><h2 id="h-sich">Gesundheitsdaten verdienen mehr Schutz</h2><p class="lead">Ihre Daten unterliegen der ärztlichen Schweigepflicht. Daran ändert das Konto nichts.</p></div>
    <div class="stand">
      <div><h3>Server in Deutschland</h3><p>Gespeichert in einem zertifizierten Rechenzentrum in Deutschland, verschlüsselt bei der Übertragung und im Speicher.</p></div>
      <div><h3>Zwei Faktoren</h3><p>Anmeldung mit Passwort und einem zweiten Faktor, etwa einem Code auf Ihrem Handy.</p></div>
      <div><h3>Nur mit Ihrer Einwilligung</h3><p>Das Konto ist freiwillig. Sie können es jederzeit löschen lassen; die gesetzliche Dokumentation bleibt in der Praxis.</p></div>
      <div><h3>Sie sehen, wer zugreift</h3><p>Jeder Zugriff auf Ihre Unterlagen wird protokolliert. Das Protokoll können Sie einsehen.</p></div>
      <div><h3>Keine Werbung</h3><p>Keine Tracker, kein Verkauf von Daten, keine Werbung von Dritten.</p></div>
      <div><h3>Ihre Daten zum Mitnehmen</h3><p>Befunde, Bilder und Rechnungen können Sie jederzeit herunterladen oder an eine andere Praxis geben.</p></div>
    </div>
  </div>
</section>

<div class="wrap">
  <section class="prose" id="app" aria-labelledby="h-app">
    <h2 id="h-app">Als App auf Ihrem Handy</h2>
    <div>
      <p class="lead">Öffnen Sie <span class="name">Mein Zahnstudio</span> im Browser Ihres Handys und legen Sie es auf den Startbildschirm. Es verhält sich dann wie eine App, mit eigenem Symbol und Erinnerungen, ohne Download aus einem Store.</p>
      <ol class="steps">
        <li><div><strong>Im Browser öffnen</strong><span>konto.zahnstudio.de <span class="ph-tag">Adresse folgt</span></span></div></li>
        <li><div><strong>Teilen oder Menü antippen</strong><span>Auf dem iPhone das Teilen-Symbol, bei Android das Menü mit drei Punkten.</span></div></li>
        <li><div><strong>„Zum Home-Bildschirm“</strong><span>Das Symbol erscheint neben Ihren anderen Apps.</span></div></li>
      </ol>
      <p class="muted" style="font-size:17px">Eine App in App Store und Google Play prüfen wir, wenn sich das Konto im Alltag bewährt hat. <span class="ph-tag">Entscheidung offen</span></p>
    </div>
  </section>

  <section class="prose" id="anmelden" aria-labelledby="h-login">
    <h2 id="h-login">Anmelden</h2>
    <div class="sheet login">
      <form onsubmit="return false" aria-describedby="login-note">
        <label for="em">E-Mail-Adresse</label><input id="em" type="email" autocomplete="username" disabled>
        <label for="pw">Passwort</label><input id="pw" type="password" autocomplete="current-password" disabled>
        <button class="btn dark" type="submit" disabled>Anmelden</button>
      </form>
      <p class="foot" id="login-note">Platzhalter. Die Anmeldung wird mit der Praxissoftware angebunden. Ihr Konto erhalten Sie nach dem ersten Termin per Einladung; ein Passwort schicken wir nie per E-Mail.</p>
    </div>
  </section>

  <section class="prose" aria-labelledby="h-faq">
    <h2 id="h-faq">Häufige Fragen</h2>
    <div class="faq">
      <details><summary>Muss ich das Konto nutzen?</summary><div><p>Nein. Termine, Unterlagen und Rechnungen bekommen Sie weiterhin auch am Telefon, am Empfang und auf Papier.</p></div></details>
      <details><summary>Wie bekomme ich Zugang?</summary><div><p>Nach Ihrem ersten Termin schicken wir Ihnen eine Einladung per E-Mail. Sie legen dann selbst ein Passwort und den zweiten Faktor fest.</p></div></details>
      <details><summary>Kann ich Unterlagen an eine andere Praxis geben?</summary><div><p>Ja. Sie wählen Befunde oder Röntgenbilder aus und erzeugen einen zeitlich begrenzten Link oder ein PDF.</p></div></details>
      <details><summary>Was passiert, wenn ich mein Handy verliere?</summary><div><p>Rufen Sie uns an. Wir sperren den Zugang sofort; danach richten Sie ihn auf einem neuen Gerät wieder ein.</p></div></details>
    </div>
  </section>
</div>
'''
