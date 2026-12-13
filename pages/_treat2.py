# Leistungsseiten, Teil 2 (W7.7)
S = "Spanne folgt"
K = "über die Kasse"
UST = '<p class="muted" style="font-size:17px">Rein kosmetische Behandlungen sind umsatzsteuerpflichtig. Ihr Kostenplan weist die Umsatzsteuer gesondert aus.</p>'
def T(slug, **kw): TREAT[slug] = kw

T("parodontitis", name="Parodontitis-Behandlung", group=("Vorsorge","vorsorge"), seo="Parodontitis-Behandlung in Frankfurt",
 lead="Blutendes Zahnfleisch, Mundgeruch oder Zähne, die länger wirken: Oft steckt eine Parodontitis dahinter, eine chronische Entzündung des Zahnhalteapparats. Früh erkannt, lässt sie sich gut aufhalten.",
 facts=[("Behandlung","2 Sitzungen","Meist innerhalb von zwei Wochen"),("Nachsorge","2 Jahre","Regelmäßig, je nach Schweregrad"),("Gesetzlich versichert","Kassenleistung","Nach Antrag und Genehmigung"),("Privat versichert","Nach GOZ","Kostenplan vorab")],
 why=("Warum sie behandelt werden sollte","Bakterien unter dem Zahnfleischrand lösen eine Entzündung aus, die Knochen um die Zähne abbaut. Das tut lange nicht weh. Unbehandelt können Zähne locker werden und verloren gehen.",
   ["Entzündung stoppen und Knochenabbau aufhalten","Zähne möglichst lange erhalten","Ausgangslage für Zahnersatz und Implantate verbessern"]),
 steps=("So läuft die Behandlung ab",[("Befund","Wir messen die Zahnfleischtaschen an jedem Zahn und röntgen bei Bedarf."),("Antrag","Gesetzlich Versicherte: Wir stellen den Antrag bei Ihrer Kasse."),("Aufklärung und Mundhygiene","Gespräch über Ursachen und Risiken, Übungen für die Pflege zu Hause."),("Tiefenreinigung","Unter örtlicher Betäubung reinigen wir die Wurzeloberflächen in den Taschen."),("Kontrolle nach einigen Monaten","Wir messen erneut und planen die Nachsorge.")]),
 extra=("Was Sie selbst beitragen",'<p>Der Erfolg hängt stark von der Pflege zu Hause und der regelmäßigen Nachsorge ab. Rauchen verschlechtert die Heilung deutlich. Haben Sie Diabetes, sagen Sie es uns: Beide Erkrankungen beeinflussen sich gegenseitig.</p><p>Nach der Behandlung folgt die <a href="nachsorge.html">unterstützende Parodontitistherapie</a>, bei gesetzlich Versicherten zwei Jahre lang als Kassenleistung.</p>'),
 costs=[("Behandlung nach PAR-Richtlinie, gesetzlich versichert","BEMA",K),("Unterstützende Therapie (UPT), 2 Jahre","BEMA",K),("Parodontitis-Behandlung, privat versichert","GOZ 4000 ff.",S)], bonus=False,
 faq=[("Woran erkenne ich eine Parodontitis?","Häufige Zeichen sind Zahnfleischbluten beim Putzen, gerötetes oder zurückgehendes Zahnfleisch, Mundgeruch und Zähne, die sich lockern oder verschieben. Oft gibt es aber lange keine Beschwerden; deshalb messen wir bei der Kontrolle regelmäßig."),
   ("Ist Parodontitis heilbar?","Verlorener Knochen wächst in der Regel nicht nach. Die Entzündung lässt sich aber zum Stillstand bringen, und mit guter Nachsorge bleibt sie es oft über lange Zeit."),
   ("Tut die Behandlung weh?","Die Tiefenreinigung machen wir unter örtlicher Betäubung. Danach können Zähne einige Tage temperaturempfindlich sein."),
   ("Ist Parodontitis ansteckend?","Die beteiligten Bakterien können übertragen werden, etwa zwischen Partnern. Ob eine Erkrankung entsteht, hängt aber vor allem von Abwehr, Pflege und Risikofaktoren ab.")],
 related=["nachsorge","zahnreinigung","mundgeruch"])

T("nachsorge", name="Nachsorge (UPT)", group=("Vorsorge","vorsorge"), seo="Unterstützende Parodontitistherapie (UPT) in Frankfurt",
 lead="Nach einer Parodontitis-Behandlung entscheidet die Nachsorge, ob das Zahnfleisch gesund bleibt. In festen Abständen kontrollieren wir die Taschen und reinigen dort, wo Sie zu Hause nicht hinkommen.",
 facts=[("Dauer","45–60 Minuten","Je Termin"),("Abstand","1- bis 3-mal im Jahr","Nach Schweregrad"),("Gesetzlich versichert","2 Jahre Kasse","Danach privat oder Verlängerung"),("Privat versichert","Nach GOZ","Erstattung nach Tarif")],
 why=("Warum Nachsorge zählt","Parodontitis ist eine chronische Erkrankung. Ohne regelmäßige Kontrolle kehrt die Entzündung häufig zurück.",["Rückfälle früh erkennen","Taschen gezielt reinigen","Pflege anpassen, wenn sich etwas verändert"]),
 steps=("Ein Nachsorgetermin",[("Befund","Messung ausgewählter Taschen und Blutungsstellen."),("Reinigung","Beläge über und unter dem Zahnfleischrand entfernen."),("Pflege","Rückmeldung zu Ihrer Pflege, neue Hilfsmittel bei Bedarf."),("Nächster Termin","Wir legen den Abstand nach dem Befund fest und erinnern Sie im Patientenkonto.")]),
 extra=("Nach den zwei Jahren",'<p>Die gesetzliche Kasse übernimmt die Nachsorge für zwei Jahre; in begründeten Fällen kann sie verlängert werden. Danach empfehlen wir, die Termine als <a href="zahnreinigung.html">professionelle Zahnreinigung</a> fortzuführen.</p>'),
 costs=[("UPT, gesetzlich versichert, 2 Jahre","BEMA",K),("Nachsorge, privat oder nach den 2 Jahren","GOZ 1040, 4070 ff.",S)], bonus=False,
 faq=[("Muss ich wirklich so oft kommen?","Der Abstand richtet sich nach Ihrem Risiko. Bei stabilen Befunden kann er größer werden."),("Was passiert, wenn ich Termine auslasse?","Rückfälle bleiben länger unbemerkt. Bei gesetzlich Versicherten kann eine abgebrochene Nachsorge zudem Folgen für künftige Anträge haben.")],
 related=["parodontitis","zahnreinigung","kontrolle-und-beratung"])

T("fuellungen", name="Füllungen", group=("Zahnerhalt","zahnerhalt"), seo="Zahnfüllungen in Frankfurt: Materialien und Kosten",
 lead="Ist ein Zahn durch Karies beschädigt, entfernen wir das kranke Gewebe und verschließen den Zahn. Welches Material passt, hängt von Größe und Lage des Defekts ab. Wir zeigen Ihnen die Kassenfüllung und die Alternativen.",
 facts=[("Dauer","20–45 Minuten","Je nach Größe"),("Betäubung","Bei Bedarf","Meist örtlich"),("Gesetzlich versichert","Kassenfüllung","Mehrkosten nur, wenn Sie mehr wählen"),("Haltbarkeit","Viele Jahre","Abhängig von Größe, Pflege, Knirschen")],
 why=("Wann eine Füllung nötig ist","Karies schreitet ohne Behandlung fort und erreicht irgendwann den Nerv. Je früher wir füllen, desto kleiner bleibt der Eingriff.",["Karies stoppen","Zahnform und Kaufunktion wiederherstellen","Eine spätere Wurzelbehandlung oder Krone vermeiden"]),
 steps=("So läuft es ab",[("Befund","Untersuchung, bei Bedarf Röntgenbild."),("Betäubung","Örtlich, wenn es nötig ist."),("Karies entfernen","Nur so viel wie nötig."),("Füllen und formen","Schicht für Schicht, dann Biss prüfen und polieren.")]),
 table=("Materialien im Vergleich",["Material","Aussehen","Geeignet für","Kosten"],[
   ("Einfache Kunststofffüllung","zahnfarben","Seiten- und Frontzähne","Kassenleistung"),
   ("Kunststoff in Schichttechnik","zahnfarben, sehr naturnah","kleine bis mittlere Defekte","Mehrkosten als Eigenanteil"),
   ("Keramik-Inlay","zahnfarben, sehr stabil","größere Defekte","Mehrkosten, siehe Inlays")]),
 costs=[("Kassenfüllung","BEMA 13",K),("Kunststofffüllung in Schichttechnik, Mehrkosten","GOZ 2060–2120",S)], bonus=False,
 faq=[("Gibt es noch Amalgam?","In der EU ist Amalgam seit 2025 weitgehend nicht mehr erlaubt. Wir verwenden es nicht."),("Was bedeutet Mehrkostenvereinbarung?","Wählen Sie eine aufwendigere Füllung als die Kassenfüllung, zahlt die Kasse ihren Anteil und Sie die Differenz. Das vereinbaren wir vorher schriftlich."),("Ist der Zahn danach empfindlich?","Einige Tage kann er auf Kälte oder Druck reagieren. Hält das an, melden Sie sich.")],
 related=["inlays","kontrolle-und-beratung","wurzelbehandlung"])

T("inlays", name="Inlays und Onlays", group=("Zahnerhalt","zahnerhalt"), seo="Inlays und Onlays aus Keramik in Frankfurt",
 lead="Bei größeren Defekten hält eine im Labor gefertigte Füllung aus Keramik oft besser als Kunststoff. Ein Onlay ersetzt zusätzlich Höcker und schont dabei mehr Zahn als eine Krone.",
 facts=[("Termine","2","Dazwischen etwa 1 bis 2 Wochen"),("Material","Keramik oder Gold","Nach Lage und Wunsch"),("Gesetzlich versichert","Mehrkosten","Kasse zahlt den Anteil einer Füllung"),("Zahnersatzpass","Inklusive","Labor und Material")],
 why=("Wann ein Inlay sinnvoll ist","Wenn ein Defekt zu groß für eine haltbare Kunststofffüllung ist, aber noch keine Krone nötig ist.",["Passgenau aus dem Labor","Stabil auch bei großen Defekten","Mehr gesunde Zahnsubstanz bleibt erhalten als bei einer Krone"]),
 steps=("So entsteht Ihr Inlay",[("Vorbereitung","Karies und alte Füllung entfernen, Zahn formen, digital scannen."),("Provisorium","Ein vorläufiger Verschluss bis zum nächsten Termin."),("Im Labor","Fertigung aus Keramik in Ihrer Zahnfarbe."),("Einsetzen","Fest verkleben, Biss prüfen, polieren.")]),
 extra=("Inlay, Onlay, Teilkrone","<p>Die Grenzen sind fließend. Ein Inlay liegt innerhalb des Zahns, ein Onlay deckt einen oder mehrere Höcker ab, eine Teilkrone große Teile der Kaufläche. Welche Form Ihr Zahn braucht, sehen wir erst nach dem Entfernen der alten Füllung sicher.</p>"),
 costs=[("Keramik-Inlay, Eigenanteil","GOZ 2150–2170 + Labor",S),("Anteil der Kasse","entspricht einer Füllung","wird abgezogen")], bonus=False,
 faq=[("Wie lange hält ein Keramik-Inlay?","Bei guter Pflege oft viele Jahre. Knirschen und neue Karies am Rand sind die häufigsten Ursachen für Probleme."),("Geht es auch in einer Sitzung?","Das hängt von der Ausstattung ab. Wir sagen Ihnen vorher, wie viele Termine Sie brauchen. <span class=\"ph-tag\">Entscheidung offen</span>")],
 related=["fuellungen","kronen","wurzelbehandlung"])

T("schmerzbehandlung", name="Schmerzbehandlung", group=("Zahnerhalt","zahnerhalt"), seo="Zahnschmerzen: Termin am selben Tag in Frankfurt",
 lead="Bei Zahnschmerzen bekommen Sie während unserer Sprechzeiten noch am selben Tag einen Termin, auch als neue Patientin oder neuer Patient. Zuerst finden wir die Ursache und lindern den Schmerz, dann planen wir in Ruhe.",
 facts=[("Termin","Am selben Tag","Während der Sprechzeiten"),("Dauer","30–60 Minuten","Je nach Ursache"),("Gesetzlich versichert","Kassenleistung","Notfallbehandlung"),("Außerhalb der Zeiten","Notdienst","Siehe Notfallseite")],
 why=("Häufige Ursachen","Hinter Zahnschmerzen stecken meist eine tiefe Karies, ein entzündeter Nerv, eine Entzündung an der Wurzelspitze, ein Riss oder entzündetes Zahnfleisch. Manchmal kommt der Schmerz von der Kiefermuskulatur oder den Nasennebenhöhlen.",["Ursache finden statt nur betäuben","Schmerz lindern","Den weiteren Weg mit Ihnen planen"]),
 steps=("So läuft der Termin ab",[("Anruf","Sagen Sie, dass Sie Schmerzen haben. Wir geben Ihnen eine Uhrzeit am selben Tag."),("Gespräch und Untersuchung","Seit wann, wie stark, wodurch ausgelöst? Dazu Tests und meist ein Röntgenbild."),("Erstversorgung","Zum Beispiel den Zahn öffnen und entlasten oder provisorisch verschließen."),("Plan","Was weiter nötig ist, besprechen wir in einem eigenen Termin.")]),
 extra=("Bis zum Termin",'<p>Hinweise, was Sie bis dahin tun können, finden Sie auf der <a href="../notfall.html">Notfallseite</a>. Bei Schwellung mit Atem- oder Schluckbeschwerden rufen Sie 112.</p>'),
 costs=[("Notfallbehandlung, gesetzlich versichert","BEMA",K),("Notfallbehandlung, privat versichert","GOZ",S)], bonus=False,
 faq=[("Ich bin noch nicht Patient. Bekomme ich trotzdem einen Termin?","Ja, bei Schmerzen am selben Tag während der Sprechzeiten."),("Der Schmerz ist weg. Muss ich trotzdem kommen?","Ja. Ein entzündeter Nerv kann absterben; dann lässt der Schmerz nach, die Entzündung bleibt aber.")],
 related=["wurzelbehandlung","zahnentfernung","fuellungen"])

T("bruecken", name="Brücken", group=("Zahnersatz","zahnersatz"), seo="Zahnbrücken in Frankfurt: Ablauf, Materialien, Kosten",
 lead="Eine Brücke schließt eine Lücke, indem sie sich auf die Nachbarzähne stützt. Sie ist fest eingesetzt und in wenigen Wochen fertig. Wir vergleichen sie mit Ihnen offen mit Implantat und Prothese.",
 facts=[("Termine","2–3","Über etwa 2 bis 3 Wochen"),("Eingriff","Keiner","Nur Beschleifen der Pfeilerzähne"),("Gesetzlich versichert","Festzuschuss","Nach genehmigtem Heil- und Kostenplan"),("Zahnersatzpass","Inklusive","Material, Labor, Personen")],
 why=("Wann eine Brücke passt","Bei einer Lücke von einem oder wenigen Zähnen, wenn die Nachbarzähne stabil sind und vielleicht ohnehin eine Krone brauchen.",["Feste Versorgung ohne Operation","Kurze Behandlungsdauer","Kassenleistung als Regelversorgung"]),
 steps=("So entsteht Ihre Brücke",[("Beratung und Plan","Vergleich der Möglichkeiten, Heil- und Kostenplan."),("Vorbereitung","Pfeilerzähne unter Betäubung formen, digital scannen, Provisorium."),("Labor","Fertigung im Meisterlabor."),("Einsetzen","Passform und Biss prüfen, fest einsetzen, Pass übergeben.")]),
 extra=("Klebebrücke für Frontzähne","<p>Fehlt ein Schneidezahn, kann eine Klebebrücke infrage kommen. Sie wird an der Rückseite der Nachbarzähne befestigt, die dafür kaum beschliffen werden. Ob sie bei Ihnen möglich ist, sehen wir bei der Untersuchung.</p>"),
 costs=[("Brücke, Regelversorgung","Festzuschuss",S),("Vollkeramische Brücke","GOZ 5000 ff. + Labor",S)], bonus=True,
 faq=[("Brücke oder Implantat?","Sind die Nachbarzähne gesund, spricht viel für ein Implantat, weil sie unberührt bleiben. Brauchen sie ohnehin Kronen, ist die Brücke oft die einfachere Lösung. Wir zeigen Ihnen beide Wege mit Kosten."),("Wie pflege ich eine Brücke?","Unter dem Brückenglied mit Zahnseide mit verstärktem Ende oder Zwischenraumbürsten. Wir zeigen es Ihnen."),("Wie lange hält eine Brücke?","Oft viele Jahre. Für Zahnersatz gilt eine gesetzliche Gewährleistung von zwei Jahren.")],
 related=["implantate","kronen","prothesen"])

T("prothesen", name="Prothesen", group=("Zahnersatz","zahnersatz"), seo="Zahnprothesen in Frankfurt: Teil- und Vollprothese",
 lead="Fehlen mehrere oder alle Zähne, ersetzt eine herausnehmbare Prothese Kaufunktion und Aussehen. Sie kann an eigenen Zähnen oder an Implantaten befestigt werden. Wir planen sie so, dass sie sitzt und sich natürlich anfühlt.",
 facts=[("Termine","4–6","Über einige Wochen"),("Arten","Teil-, Voll-, Teleskopprothese","Auch auf Implantaten"),("Gesetzlich versichert","Festzuschuss","Nach genehmigtem Heil- und Kostenplan"),("Nachsorge","Inklusive","Druckstellen und Anpassungen")],
 why=("Wann eine Prothese passt","Wenn viele Zähne fehlen und eine feste Versorgung nicht möglich oder nicht gewünscht ist.",["Kauen und Sprechen wieder sicher","Gesichtsform wird gestützt","Erweiterbar, wenn weitere Zähne verloren gehen"]),
 steps=("So entsteht Ihre Prothese",[("Planung","Befund, Möglichkeiten, Kostenplan."),("Abformung und Bissnahme","Genaue Abdrücke und Registrierung des Bisses."),("Anprobe","Aufstellung der Zähne in Wachs: Sie sehen Form und Farbe vorher."),("Eingliederung","Fertige Prothese einsetzen, Handhabung üben."),("Nachsorge","Kontrolle nach einigen Tagen, Druckstellen beseitigen.")]),
 table=("Prothesenarten",["Art","Halt","Geeignet bei"],[("Teilprothese mit Klammern","Metallklammern an eigenen Zähnen","einigen fehlenden Zähnen"),("Teleskopprothese","Doppelkronen auf eigenen Zähnen","wenigen Restzähnen, unauffälliger Halt"),("Vollprothese","Saugwirkung am Kiefer","zahnlosem Kiefer"),("Auf Implantaten","Druckknöpfe oder Steg","zahnlosem Kiefer, fester Sitz gewünscht")]),
 costs=[("Teilprothese, Regelversorgung","Festzuschuss",S),("Vollprothese","GOZ 5220 ff. + Labor",S),("Prothese auf Implantaten","GOZ 9000 ff. + Labor",S)], bonus=True,
 faq=[("Wie lange dauert die Eingewöhnung?","Meist einige Tage bis Wochen. Sprechen und Kauen üben sich schnell ein; Druckstellen beseitigen wir in der Nachsorge."),("Muss ich die Prothese nachts herausnehmen?","Das hängt von der Art ab. Wir besprechen es bei der Eingliederung."),("Kann eine alte Prothese angepasst werden?","Oft ja, etwa durch Unterfüttern, wenn sich der Kiefer verändert hat.")],
 related=["implantate","bruecken","kronen"])

T("3d-roentgen", name="3D-Röntgen (DVT)", group=("Zahnersatz","zahnersatz"), seo="3D-Röntgen (DVT) beim Zahnarzt in Frankfurt",
 lead="Die digitale Volumentomographie zeigt Kiefer, Zähne und Nerven in drei Dimensionen. Wir setzen sie nur ein, wenn ein normales Röntgenbild für eine sichere Entscheidung nicht reicht.",
 facts=[("Aufnahme","Unter 1 Minute","Im Stehen oder Sitzen"),("Strahlung","Gering","Mehr als ein Einzelbild, deutlich weniger als ein CT"),("Gesetzlich versichert","In der Regel privat","Ausnahmen nach Indikation"),("Ergebnis","Sofort","Wir besprechen es am Bildschirm")],
 why=("Wann ein 3D-Bild nötig ist","Bei der Planung von Implantaten, bei Weisheitszähnen nahe am Nerv, bei unklaren Entzündungen an der Wurzel oder vor einem Knochenaufbau.",["Knochenangebot genau messen","Nerven und Kieferhöhle sicher darstellen","Risiken vor einem Eingriff erkennen"]),
 steps=("So läuft die Aufnahme ab",[("Indikation","Wir entscheiden nach dem Befund, ob das Bild nötig ist."),("Aufnahme","Sie stehen oder sitzen ruhig, das Gerät dreht sich um Ihren Kopf."),("Auswertung","Wir sehen uns das Volumen am Bildschirm mit Ihnen an."),("Bericht","Befund und Bilder auch in Ihrem Patientenkonto.")]),
 extra=("Strahlenschutz","<p>Jede Aufnahme muss medizinisch begründet sein. Wir wählen den kleinsten Bildausschnitt, der die Frage beantwortet, und nutzen vorhandene Bilder anderer Praxen, wenn sie aktuell genug sind. <span class=\"ph-tag\">Gerät in der Praxis: Platzhalter</span></p>"),
 costs=[("DVT-Aufnahme","GOÄ 5370",S),("Auswertung und Befund","GOÄ 5377",S)], bonus=False,
 faq=[("Ist ein DVT in der Schwangerschaft möglich?","Nur in Ausnahmefällen. Sagen Sie uns vorher, wenn Sie schwanger sind oder es sein könnten."),("Bekomme ich die Bilder?","Ja, im Patientenkonto oder auf einem Datenträger.")],
 related=["implantate","zahnentfernung","wurzelbehandlung"])

T("veneers", name="Veneers", group=("Ästhetik","aesthetik"), seo="Veneers aus Keramik in Frankfurt",
 lead="Veneers sind hauchdünne Schalen aus Keramik, die auf die Vorderseite der Zähne geklebt werden. Sie verändern Farbe, Form und Stellung einzelner Zähne. Weil dafür meist etwas Schmelz entfernt wird, beraten wir besonders sorgfältig, auch mit einem Probelauf.",
 facts=[("Termine","3–4","Inklusive Probelauf"),("Dicke","Wenige Zehntelmillimeter","Je nach Ausgangslage"),("Kasse","Keine Leistung","Rein ästhetisch"),("Vorher sehen","Probelauf im Mund","Bevor etwas beschliffen wird")],
 why=("Wann Veneers infrage kommen","Bei Verfärbungen, die sich nicht aufhellen lassen, bei kleinen Fehlstellungen, Lücken oder abgenutzten Kanten.",["Farbe und Form dauerhaft verändern","Sehr natürliche Lichtwirkung der Keramik","Oft weniger Abtrag als bei einer Krone"]),
 steps=("So läuft es ab",[("Gespräch","Was stört Sie? Wir prüfen auch einfachere Wege wie Aufhellung oder Bonding."),("Planung und Probelauf","Digitale Planung, dann ein Modell aus Kunststoff direkt auf Ihren Zähnen."),("Vorbereitung","Minimaler Abtrag am Schmelz, Scan, Provisorium."),("Labor und Einsetzen","Fertigung, Anprobe, Befestigung.")]),
 extra=("Bevor Sie sich entscheiden",'<p>Veneers sind eine bleibende Entscheidung: Entfernter Schmelz wächst nicht nach. Wir raten ab, wenn das Zahnfleisch entzündet ist, Sie stark knirschen oder ein schonenderer Weg dasselbe erreicht.</p>'+UST),
 costs=[("Veneer aus Keramik, je Zahn","GOZ 2220 + Labor",S),("Probelauf (Mock-up)","GOZ",S)], bonus=False,
 faq=[("Wie lange halten Veneers?","Bei guter Pflege oft viele Jahre. Knirschen und Bisse auf harte Gegenstände sind die häufigsten Ursachen für Brüche."),("Sieht man, dass es Veneers sind?","Gut geplante Veneers fügen sich in Farbe und Form ein. Den Probelauf sehen Sie vorher in Ihrem eigenen Gesicht."),("Geht es auch ohne Beschleifen?","In manchen Fällen, etwa bei Lücken oder kleinen Zähnen. Das prüfen wir bei der Planung.")],
 related=["bonding","aufhellung","aligner"])

T("bonding", name="Bonding", group=("Ästhetik","aesthetik"), seo="Bonding: Zahnkorrektur mit Kunststoff in Frankfurt",
 lead="Beim Bonding formen wir kleine Korrekturen direkt am Zahn mit zahnfarbenem Kunststoff: eine abgebrochene Ecke, eine kleine Lücke, eine unebene Kante. Meist in einem Termin und ohne Beschleifen.",
 facts=[("Termine","Meist 1","30–90 Minuten je nach Umfang"),("Beschleifen","Nicht nötig","Gesunder Schmelz bleibt erhalten"),("Kasse","Keine Leistung","Wenn rein ästhetisch"),("Korrigierbar","Ja","Nachpolieren oder ergänzen")],
 why=("Wofür Bonding geeignet ist","Für kleine Veränderungen an Form und Farbe einzelner Zähne, besonders im Frontzahnbereich.",["Schonend, ohne Abtrag","Ergebnis am selben Tag","Später erweiterbar oder umkehrbar"]),
 steps=("So läuft es ab",[("Planung","Wir besprechen das Ziel und wählen die Farbe."),("Vorbereitung","Reinigen und Anrauen der Oberfläche."),("Aufbau","Schicht für Schicht modellieren und aushärten."),("Politur","Form feinarbeiten, Biss prüfen, auf Hochglanz polieren.")]),
 extra=("Bonding oder Veneer?",'<p>Kunststoff ist schonender und günstiger, verfärbt sich aber mit den Jahren leichter und braucht gelegentlich eine Nachpolitur. Keramik-Veneers sind farbstabiler, erfordern aber meist etwas Abtrag. Wir zeigen Ihnen beides.</p>'+UST),
 costs=[("Bonding, je Zahn","GOZ 2060–2120 / analog",S)], bonus=False,
 faq=[("Wie lange hält Bonding?","Mehrere Jahre, abhängig von Größe und Belastung. Kleine Ausbesserungen sind jederzeit möglich."),("Verfärbt sich der Kunststoff?","Mit der Zeit etwas, besonders bei Kaffee, Tee und Rauchen. Eine Politur bei der Zahnreinigung hilft.")],
 related=["veneers","aufhellung","fuellungen"])

T("aufhellung", name="Aufhellung", group=("Ästhetik","aesthetik"), seo="Zahnaufhellung (Bleaching) beim Zahnarzt in Frankfurt",
 lead="Zähne dunkeln mit den Jahren nach, durch Kaffee, Tee oder Rauchen auch schneller. Mit einer zahnärztlichen Aufhellung werden sie wieder heller, in der Praxis oder mit Schienen zu Hause. Vorher prüfen wir, ob es für Ihre Zähne sinnvoll ist.",
 facts=[("Varianten","Praxis oder zu Hause","Oder kombiniert"),("Voraussetzung","Gesunde Zähne","Zahnreinigung vorab"),("Kasse","Keine Leistung","Rein kosmetisch"),("Ab","18 Jahren","Nach EU-Kosmetikrecht")],
 why=("Was Aufhellung kann und was nicht","Sie hellt den natürlichen Zahnschmelz auf. Füllungen, Kronen und Veneers verändern ihre Farbe nicht; sie können danach dunkler wirken als die Zähne daneben.",["Natürliche Verfärbungen aufhellen","Einzelne dunkle Zähne nach Wurzelbehandlung von innen aufhellen","Ergebnis, das zum Gesicht passt"]),
 steps=("So läuft es ab",[("Untersuchung","Karies, undichte Füllungen und freiliegende Zahnhälse vorher behandeln."),("Zahnreinigung","Oberflächliche Verfärbungen entfernen, Ausgangsfarbe festhalten."),("Aufhellung","In der Praxis mit Schutz für das Zahnfleisch, oder Schienen und Gel für zu Hause nach der ersten Anwendung bei uns."),("Kontrolle","Farbe vergleichen, Pflegehinweise.")]),
 extra=("Gut zu wissen",'<p>Vorübergehende Empfindlichkeit auf Kälte ist häufig und klingt meist nach wenigen Tagen ab. Das Ergebnis hält je nach Ernährung und Gewohnheiten unterschiedlich lange. Produkte mit höherer Konzentration dürfen in der EU nur über Zahnärzte abgegeben werden; die erste Anwendung erfolgt in der Praxis.</p>'+UST),
 costs=[("Aufhellung in der Praxis","GOZ analog",S),("Schienen und Gel für zu Hause","GOZ analog + Labor",S),("Professionelle Zahnreinigung vorab","GOZ 1040",S)], bonus=False,
 faq=[("Schadet Aufhellung den Zähnen?","Zahnärztlich angewendet und bei gesunden Zähnen gilt sie als verträglich. Wir behandeln vorher alles, was dagegen spricht."),("Wie hell wird es?","Das hängt von Ihrer Ausgangsfarbe ab und lässt sich nicht vorhersagen. Wir halten die Farbe vorher und nachher fest."),("Darf ich während der Aufhellung Kaffee trinken?","Während der Behandlungstage besser wenig färbende Getränke und Speisen.")],
 related=["zahnreinigung","bonding","veneers"])

T("aligner", name="Aligner", group=("Ästhetik","aesthetik"), seo="Aligner in Frankfurt: Zähne mit Schienen korrigieren",
 lead="Mit einer Reihe durchsichtiger Schienen lassen sich viele Zahnfehlstellungen bei Erwachsenen korrigieren. Wir planen die Bewegung digital, Sie sehen das geplante Ergebnis vorher. Komplexe Fälle überweisen wir an eine kieferorthopädische Praxis.",
 facts=[("Dauer","Meist 6–18 Monate","Je nach Ausgangslage"),("Tragezeit","Etwa 22 Stunden","Am Tag, nur zum Essen heraus"),("Gesetzlich versichert","Meist privat","Für Erwachsene in der Regel keine Kassenleistung"),("Danach","Retainer","Damit die Zähne in Position bleiben")],
 why=("Wann Aligner infrage kommen","Bei leichten bis mittleren Engständen, Lücken oder gedrehten Zähnen, wenn Zähne und Zahnfleisch gesund sind.",["Kaum sichtbar","Herausnehmbar zum Essen und Putzen","Geplantes Ergebnis vorher am Bildschirm"]),
 steps=("So läuft die Behandlung ab",[("Beratung","Untersuchung, Fotos, Scan. Wir sagen Ihnen, ob Aligner geeignet sind oder eine Überweisung besser ist."),("Planung","Digitale Simulation der Zahnbewegung, Kostenplan."),("Schienen","Wechsel nach Plan, Kontrollen alle paar Wochen."),("Halten","Retainer, festgeklebt oder als Schiene für die Nacht.")]),
 extra=("Ehrlich zu den Grenzen",'<p>Starke Fehlstellungen, Probleme der Kieferlage oder Behandlungen bei Kindern gehören in eine kieferorthopädische Fachpraxis. Mit welcher Fachpraxis wir dafür zusammenarbeiten, legen wir bei der Gründung fest. <span class="ph-tag">Partner folgt</span></p>'+UST),
 costs=[("Aligner-Behandlung","GOZ 6000 ff. + Material",S),("Retainer","GOZ",S)], bonus=False,
 faq=[("Tut das weh?","Nach jedem Schienenwechsel ist ein Druckgefühl für ein bis zwei Tage normal."),("Was passiert, wenn ich die Schienen zu wenig trage?","Die Zähne bewegen sich nicht wie geplant, und die Behandlung dauert länger."),("Brauche ich danach dauerhaft einen Retainer?","Zähne neigen dazu, zurückzuwandern. Deshalb empfehlen wir einen Retainer auf Dauer, meist nur nachts.")],
 related=["veneers","bonding","zahnreinigung"])

T("aufbissschiene", name="Aufbissschiene", group=("Funktion","funktion"), seo="Aufbissschiene bei Knirschen und Pressen in Frankfurt",
 lead="Wer nachts knirscht oder presst, belastet Zähne, Muskeln und Kiefergelenke stark. Eine individuell angepasste Schiene schützt die Zähne und entlastet die Muskulatur.",
 facts=[("Termine","2","Abdruck und Eingliederung"),("Tragezeit","Meist nachts","Nach Anweisung"),("Gesetzlich versichert","Kassenleistung","Bei entsprechender Indikation"),("Kontrolle","Nach einigen Wochen","Einschleifen bei Bedarf")],
 why=("Anzeichen für Knirschen","Abgeriebene Zahnkanten, Risse im Schmelz, empfindliche Zahnhälse, verspannte Kaumuskeln oder Kopfschmerzen am Morgen.",["Zähne vor Abrieb und Brüchen schützen","Muskulatur entlasten","Kronen und Veneers schützen"]),
 steps=("So entsteht Ihre Schiene",[("Untersuchung","Zähne, Muskeln und Gelenke, bei Bedarf Funktionsanalyse."),("Scan","Digitale Abformung beider Kiefer und des Bisses."),("Eingliederung","Anpassen und einschleifen, damit der Biss gleichmäßig ist."),("Kontrolle","Nachjustieren nach einigen Wochen.")]),
 extra=("Ursachen mitdenken",'<p>Knirschen hängt oft mit Stress und Schlaf zusammen. Die Schiene schützt, beseitigt aber nicht die Ursache. Bei Beschwerden der Kiefergelenke sehen Sie auch die Seite <a href="kiefergelenk.html">Kiefergelenk</a>.</p>'),
 costs=[("Aufbissschiene, gesetzlich versichert, bei Indikation","BEMA K1",K),("Aufbissschiene, privat","GOZ 7000 ff. + Labor",S)], bonus=False,
 faq=[("Wie reinige ich die Schiene?","Morgens mit Wasser und einer weichen Bürste, ohne Zahnpasta. Trocken in der Box aufbewahren."),("Wie lange hält eine Schiene?","Mehrere Jahre, wenn sie nicht durchgeknirscht wird. Wir prüfen sie bei der Kontrolle.")],
 related=["kiefergelenk","kronen","veneers"])

T("kiefergelenk", name="Kiefergelenk", group=("Funktion","funktion"), seo="Kiefergelenkbeschwerden (CMD) in Frankfurt",
 lead="Schmerzen vor dem Ohr, Knacken, ein Kiefer, der sich nicht ganz öffnen lässt: Beschwerden der Kiefergelenke und Kaumuskeln haben oft mehrere Ursachen. Wir untersuchen gründlich und behandeln zuerst schonend.",
 facts=[("Untersuchung","45–60 Minuten","Gelenke, Muskeln, Biss"),("Behandlung","Meist schonend","Schiene, Übungen, Physiotherapie"),("Gesetzlich versichert","Teilweise","Funktionsanalyse meist privat"),("Zusammenarbeit","Physiotherapie","Auf zahnärztliche Verordnung")],
 why=("Typische Beschwerden","Schmerzen im Gesicht oder vor dem Ohr, Knacken oder Reiben im Gelenk, eingeschränkte Mundöffnung, verspannte Kaumuskeln, manchmal Kopf- oder Nackenschmerzen.",["Ursache eingrenzen","Schmerzen lindern","Gelenke und Zähne entlasten"]),
 steps=("So gehen wir vor",[("Gespräch","Wann, wie oft, wodurch ausgelöst?"),("Untersuchung","Tasten der Muskeln und Gelenke, Bewegung, Bisslage."),("Funktionsanalyse","Bei Bedarf genaue Vermessung der Kieferbewegung."),("Behandlung","Schiene, Übungen für zu Hause, Physiotherapie, bei Bedarf weitere Fachrichtungen.")]),
 extra=("Was Sie selbst tun können","<p>Weiche Kost in akuten Phasen, Wärme auf die Muskulatur, bewusst die Zähne locker auseinander halten. Weites Gähnen und Kaugummi vermeiden, solange es schmerzt.</p>"),
 costs=[("Untersuchung, gesetzlich versichert","BEMA",K),("Funktionsanalyse","GOZ 8000 ff.",S),("Aufbissschiene bei Indikation","BEMA K1 / GOZ 7000 ff.","siehe Aufbissschiene")], bonus=False,
 faq=[("Muss Knacken behandelt werden?","Knacken ohne Schmerzen und ohne Einschränkung ist häufig und meist harmlos. Wir behandeln, wenn es Beschwerden macht."),("Wer zahlt die Physiotherapie?","Zahnärzte können Physiotherapie verordnen. Für gesetzlich Versicherte übernimmt die Kasse sie nach den üblichen Regeln.")],
 related=["aufbissschiene","schmerzbehandlung","kontrolle-und-beratung"])

T("zahnentfernung", name="Zahnentfernung", group=("Funktion","funktion"), seo="Zahnentfernung und Weisheitszähne in Frankfurt",
 lead="Manchmal lässt sich ein Zahn nicht mehr erhalten, oder ein Weisheitszahn macht Probleme. Wir entfernen ihn so schonend wie möglich und sagen Ihnen genau, worauf Sie danach achten sollten.",
 facts=[("Dauer","15–60 Minuten","Je nach Zahn und Lage"),("Betäubung","Örtlich","Bei Bedarf mehr Zeit und Pausen"),("Gesetzlich versichert","Kassenleistung","Bei medizinischer Notwendigkeit"),("Nachkontrolle","Nach einigen Tagen","Fäden nach etwa einer Woche")],
 why=("Wann ein Zahn entfernt wird","Wenn er so zerstört oder gelockert ist, dass er nicht erhalten werden kann, bei wiederkehrenden Entzündungen um Weisheitszähne oder aus Platzgründen.",["Entzündungsherde beseitigen","Schmerzen beenden","Platz für Zahnersatz oder Korrektur schaffen"]),
 steps=("So läuft es ab",[("Planung","Röntgenbild, bei Weisheitszähnen nahe am Nerv auch 3D-Bild. Wir fragen nach Medikamenten, besonders Blutverdünnern."),("Betäubung","Örtlich. Wir beginnen erst, wenn Sie nichts mehr spüren."),("Entfernung","Schonend, bei Bedarf wird der Zahn geteilt."),("Versorgung","Wunde verschließen, Hinweise und Notfallnummer mitgeben.")]),
 extra=("Nach der Entfernung","<ul class=\"check\"><li>Eine Mullkompresse 20 bis 30 Minuten fest aufbeißen</li><li>Von außen kühlen, mit Tuch zwischen Haut und Kühlpack</li><li>Am ersten Tag nicht spülen, nicht rauchen, keinen Alkohol</li><li>Weiche, nicht zu heiße Kost; auf der anderen Seite kauen</li><li>Kopf beim Schlafen etwas höher lagern</li></ul><p>Starke Nachblutung, zunehmende Schwellung nach dem dritten Tag oder Fieber: bitte melden.</p>"),
 costs=[("Zahnentfernung, gesetzlich versichert","BEMA",K),("Zahnentfernung, privat versichert","GOZ 3000 ff.",S)], bonus=False,
 faq=[("Müssen Weisheitszähne immer raus?","Nein. Gesunde, gut durchgebrochene Weisheitszähne können bleiben. Wir raten zur Entfernung bei Entzündungen, Karies oder Schäden an Nachbarzähnen."),("Bekomme ich eine Krankschreibung?","Ja, wenn es nötig ist. Wir stellen die Arbeitsunfähigkeitsbescheinigung digital aus."),("Ich nehme Blutverdünner. Was nun?","Setzen Sie nichts eigenmächtig ab. Sagen Sie es uns vorher; wir stimmen das Vorgehen bei Bedarf mit Ihrer Hausarztpraxis ab.")],
 related=["implantate","3d-roentgen","schmerzbehandlung"])

T("mundgeruch", name="Mundgeruch", group=("Funktion","funktion"), seo="Mundgeruch: Ursachen und Behandlung in Frankfurt",
 lead="Mundgeruch ist unangenehm und wird selten angesprochen. Meist liegt die Ursache im Mund: Belag auf der Zunge, entzündetes Zahnfleisch, undichte Füllungen. Wir suchen sie diskret und behandeln gezielt.",
 facts=[("Termin","Etwa 45 Minuten","Diskret, ohne Zeitdruck"),("Häufigste Ursache","Im Mund","Zunge, Zahnfleisch, Karies"),("Gesetzlich versichert","Teilweise","Untersuchung ja, Reinigung meist privat"),("Kommt es nicht aus dem Mund","Überweisung","Etwa HNO oder Hausarztpraxis")],
 why=("Mögliche Ursachen","Bakterienbelag auf dem Zungenrücken, Parodontitis, Karies, Nischen unter Brücken oder Prothesen, ein trockener Mund. Seltener Nase, Rachen, Magen oder Stoffwechsel.",["Ursache finden statt überdecken","Gezielt behandeln","Pflege, die wirklich hilft"]),
 steps=("So gehen wir vor",[("Gespräch","Seit wann, wann besonders, Medikamente, Mundtrockenheit."),("Untersuchung","Zunge, Zahnfleisch, Füllungen, Zahnersatz."),("Behandlung","Zum Beispiel Reinigung, Parodontitis-Behandlung, Erneuerung undichter Füllungen."),("Pflege","Zungenreinigung und Zwischenraumpflege zeigen.")]),
 extra=("Was oft hilft","<p>Den Zungenrücken täglich mit einem Zungenreiniger säubern, Zwischenräume reinigen, ausreichend trinken. Mundspülungen überdecken den Geruch meist nur kurz.</p>"),
 costs=[("Untersuchung, gesetzlich versichert","BEMA 01",K),("Professionelle Zahnreinigung","GOZ 1040",S)], bonus=False,
 faq=[("Bemerke ich Mundgeruch selbst?","Oft nicht, weil man sich an den eigenen Geruch gewöhnt. Fragen Sie eine vertraute Person."),("Ist mir das peinlich zu sagen?","Sie können es bei der Buchung einfach als Beratung angeben. Wir sprechen es im Behandlungszimmer an.")],
 related=["parodontitis","zahnreinigung","kontrolle-und-beratung"])

# Entscheidung Bobby 24.11.2026: Implantate setzt der Praxisinhaber selbst
TREAT["implantate"]["faq"][-1] = ("Wer setzt das Implantat?","Planung, Eingriff und Krone liegen in einer Hand: Vorname Nachname, Zahnarzt und Praxisinhaber, setzt die Implantate selbst. Sie haben von der ersten Beratung bis zur Nachsorge denselben Ansprechpartner.")
TREAT["implantate"]["lead"] = TREAT["implantate"]["lead"].replace("Ob es für Sie", "Planung, Eingriff und Krone kommen bei uns aus einer Hand. Ob es für Sie")
INFO_SHORT.update({"nachsorge":"Gesund bleiben nach Parodontitis.","inlays":"Keramik aus dem Labor.","prothesen":"Teil-, Voll- und Implantatprothesen.","veneers":"Keramikschalen für Form und Farbe.","bonding":"Kleine Korrekturen, ohne Beschleifen.","aligner":"Durchsichtige Schienen.","aufbissschiene":"Schutz bei Knirschen.","kiefergelenk":"Schmerz, Knacken, Mundöffnung.","mundgeruch":"Ursachen finden, gezielt behandeln."})
