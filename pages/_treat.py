# Datengetriebene Vorlage für Leistungsseiten (13 Blöcke, W2)
import json
TREAT = {}

TREAT["kontrolle-und-beratung"] = dict(
 name="Kontrolle und Beratung", group=("Vorsorge","vorsorge"),
 seo="Kontrolle und Beratung beim Zahnarzt in Frankfurt",
 lead="Zweimal im Jahr schauen wir uns Zähne, Zahnfleisch und Kiefer genau an. Sie sehen, was wir sehen, und gehen mit einem klaren Befund nach Hause, auch wenn alles in Ordnung ist.",
 facts=[("Dauer","20–30 Minuten","Erster Besuch etwa eine Stunde"),("Abstand","Alle 6 Monate","Je nach Risiko auch länger oder kürzer"),("Gesetzlich versichert","Kassenleistung","Eine Untersuchung pro Kalenderhalbjahr"),("Privat versichert","Nach GOZ","Rechnung, Erstattung nach Ihrem Tarif")],
 why=("Warum regelmäßig","Die meisten Zahnerkrankungen tun lange nicht weh. Karies zwischen den Zähnen, entzündetes Zahnfleisch oder eine undichte Füllung fallen bei der Kontrolle auf, bevor sie größer werden.",
   ["Kleine Defekte bleiben klein und lassen sich oft mit einer Füllung statt einer Krone versorgen.","Zahnfleischentzündungen werden erkannt, bevor Knochen verloren geht.","Veränderungen der Mundschleimhaut fallen früh auf.","Sie bekommen Pflegehinweise, die zu Ihren Zähnen passen."]),
 steps=("So läuft die Kontrolle ab",[("Kurzes Gespräch","Hat sich etwas verändert? Beschwerden, neue Medikamente, Schwangerschaft?"),("Zähne und Füllungen","Wir prüfen jeden Zahn auf Karies, Risse und undichte Ränder."),("Zahnfleisch","Wir messen die Taschentiefe an ausgewählten Stellen und achten auf Blutungen."),("Kiefer und Schleimhaut","Kiefergelenke, Muskulatur, Zunge, Wangen und Gaumen."),("Befund und Empfehlung","Wir zeigen Ihnen die Stellen auf dem Bildschirm und sagen, was dringend ist und was warten kann.")]),
 extra=("Was oft dazukommt",'<p>Bei vielen Patientinnen und Patienten verbinden wir die Kontrolle mit der <a href="zahnreinigung.html">professionellen Zahnreinigung</a>. Das spart Ihnen einen Weg. Ob und wie oft sie sinnvoll ist, hängt von Ihrem Zahnfleisch ab.</p><p>Finden wir etwas, das behandelt werden sollte, bekommen Sie einen schriftlichen Plan mit allen Möglichkeiten. Größere Behandlungen beginnen frühestens beim nächsten Termin.</p>'),
 costs=[("Untersuchung, gesetzlich versichert","BEMA 01","über die Kasse"),("Röntgen bei Bedarf, gesetzlich versichert","BEMA","über die Kasse"),("Untersuchung, privat versichert","GOZ 0010","Spanne folgt"),("Professionelle Zahnreinigung (optional)","GOZ 1040","Spanne folgt")],
 bonus=True,
 faq=[("Wie oft sollte ich zur Kontrolle kommen?","Für die meisten Erwachsenen alle sechs Monate. Die gesetzliche Krankenkasse übernimmt eine Untersuchung pro Kalenderhalbjahr. Bei geringem Risiko kann ein längerer Abstand reichen, bei Parodontitis oder vielen Füllungen ein kürzerer. Wir legen den Abstand mit Ihnen fest."),
   ("Tut die Untersuchung weh?","In der Regel nicht. Wir schauen, tasten und messen. Ist eine Stelle empfindlich, sagen Sie es uns, dann gehen wir dort vorsichtiger vor."),
   ("Wie lange dauert die Kontrolle?","Etwa 20 bis 30 Minuten. Beim ersten Besuch planen wir eine Stunde ein, weil wir Ihre Vorgeschichte aufnehmen und den Befund ausführlicher besprechen."),
   ("Wird jedes Mal geröntgt?","Nein. Röntgenbilder machen wir nur, wenn sie für eine Entscheidung nötig sind, etwa bei Verdacht auf Karies zwischen den Zähnen. Vorhandene Bilder können Sie mitbringen oder uns schicken lassen."),
   ("Was kostet die Kontrolle?","Für gesetzlich Versicherte ist die halbjährliche Untersuchung eine Kassenleistung. Privat Versicherte erhalten eine Rechnung nach der Gebührenordnung für Zahnärzte. Zusätzliche Leistungen besprechen wir vorher mit Ihnen."),
   ("Wofür brauche ich das Bonusheft?","Wer seine jährliche Untersuchung lückenlos nachweist, bekommt beim Zahnersatz einen höheren Zuschuss der Kasse. Wir tragen jeden Termin ein, auf Wunsch auch digital in Ihrem Patientenkonto.")],
 related=["zahnreinigung","parodontitis","fuellungen"])

TREAT["zahnreinigung"] = dict(
 name="Professionelle Zahnreinigung", group=("Vorsorge","vorsorge"),
 seo="Professionelle Zahnreinigung (PZR) in Frankfurt",
 lead="Auch mit guter Pflege bleiben Beläge an Stellen, die Bürste und Zahnseide nicht erreichen. Bei der professionellen Zahnreinigung entfernen wir sie vollständig und zeigen Ihnen, worauf Sie zu Hause achten können.",
 facts=[("Dauer","45–60 Minuten","Je nach Zahnzahl und Belägen"),("Abstand","1- bis 2-mal im Jahr","Nach Zustand Ihres Zahnfleischs"),("Gesetzlich versichert","Privatleistung","Viele Kassen geben einen Zuschuss"),("Privat versichert","Nach GOZ","Erstattung nach Ihrem Tarif")],
 why=("Wofür sie gut ist","Beläge, die lange liegen, verhärten zu Zahnstein. Darunter entzündet sich das Zahnfleisch, und über Jahre kann Knochen verloren gehen. Die Reinigung unterbricht diesen Kreislauf.",
   ["Beläge und Zahnstein auch zwischen den Zähnen und unter dem Zahnfleischrand entfernen","Verfärbungen von Kaffee, Tee und Rauchen reduzieren","Zahnfleischentzündungen vorbeugen oder abklingen lassen","Glatte Oberflächen, an denen neue Beläge schlechter haften"]),
 steps=("So läuft die Reinigung ab",[("Befund","Wir schauen uns Zahnfleisch und Beläge an und machen sie bei Bedarf mit einer Färbelösung sichtbar."),("Harte Beläge","Zahnstein lösen wir mit Ultraschall und feinen Handinstrumenten."),("Weiche Beläge und Verfärbungen","Ein Pulverstrahl reinigt Flächen und Zwischenräume."),("Politur und Fluorid","Glatte Oberflächen, dazu ein Fluoridlack, der den Schmelz stärkt."),("Pflege für zu Hause","Wir zeigen Ihnen Bürste, Zahnseide oder Zwischenraumbürsten in der passenden Größe.")]),
 extra=("Zahnsteinentfernung oder Reinigung?",'<p>Die Kasse übernimmt einmal im Jahr das Entfernen von hartem Zahnstein. Die professionelle Zahnreinigung geht weiter: Sie reinigt alle Flächen und Zwischenräume, entfernt weiche Beläge und Verfärbungen und schließt mit Politur und Fluorid ab.</p><p>Fragen Sie Ihre Krankenkasse nach einem Zuschuss. Viele erstatten einen Teil der Kosten; die Rechnung bekommen Sie von uns zum Einreichen, auf Wunsch digital im Patientenkonto.</p>'),
 costs=[("Zahnsteinentfernung, gesetzlich versichert, einmal im Jahr","BEMA 107","über die Kasse"),("Professionelle Zahnreinigung","GOZ 1040, je Zahn","Spanne folgt"),("Fluoridierung","GOZ 1020","Spanne folgt")],
 bonus=False,
 faq=[("Tut die Zahnreinigung weh?","Meist nicht. An empfindlichen Zahnhälsen oder entzündetem Zahnfleisch kann es unangenehm sein. Sagen Sie es uns, dann arbeiten wir dort langsamer; bei Bedarf betäuben wir die Stelle."),
   ("Wie oft ist eine Reinigung sinnvoll?","Bei gesundem Zahnfleisch meist ein- bis zweimal im Jahr. Nach einer Parodontitis-Behandlung oder bei Implantaten auch häufiger. Wir legen den Abstand nach Ihrem Befund fest."),
   ("Zahlt meine Krankenkasse?","Die Reinigung ist keine Regelleistung der gesetzlichen Kasse, viele Kassen geben aber einen Zuschuss. Private Versicherungen und Zusatzversicherungen übernehmen sie häufig ganz oder teilweise."),
   ("Kann ich danach normal essen?","Nach dem Fluoridlack sollten Sie etwa eine halbe Stunde nichts essen. Danach ist alles wieder möglich."),
   ("Ist die Reinigung in der Schwangerschaft möglich?","Ja, und oft sinnvoll, weil das Zahnfleisch in der Schwangerschaft leichter blutet. Sagen Sie uns bei der Buchung Bescheid.")],
 related=["kontrolle-und-beratung","parodontitis","aufhellung"])

TREAT["wurzelbehandlung"] = dict(
 name="Wurzelbehandlung", group=("Zahnerhalt","zahnerhalt"),
 seo="Wurzelbehandlung in Frankfurt",
 lead="Ist der Nerv eines Zahns entzündet oder abgestorben, kann eine Wurzelbehandlung den Zahn oft erhalten. Wir reinigen das Innere des Zahns, verschließen es dicht und sagen Ihnen vorher ehrlich, wie die Aussichten sind.",
 facts=[("Dauer","60–90 Minuten","Je Sitzung, meist 1 bis 3 Sitzungen"),("Betäubung","Örtlich","Die Behandlung selbst spüren Sie in der Regel kaum"),("Gesetzlich versichert","Kassenleistung","Wenn der Zahn erhaltungswürdig ist"),("Privat versichert","Nach GOZ","Kostenplan vorab")],
 why=("Wann sie nötig ist","Karies, ein Riss oder ein Unfall können Bakterien bis in den Nerv bringen. Typisch sind starke, pochende Schmerzen, Empfindlichkeit auf Wärme oder eine Schwellung. Manchmal verläuft die Entzündung ohne Beschwerden und fällt erst auf dem Röntgenbild auf.",
   ["Den eigenen Zahn erhalten, statt ihn zu ersetzen","Die Entzündung im Knochen ausheilen lassen","Schmerzen beseitigen, die von einem entzündeten Nerv ausgehen"]),
 steps=("So läuft die Behandlung ab",[("Diagnose","Untersuchung und Röntgenbild. Wir schätzen ein, ob sich der Zahn erhalten lässt."),("Betäubung und Schutz","Örtliche Betäubung, dazu ein Spanngummi, der den Zahn trocken und sauber hält."),("Öffnen und messen","Wir legen die Kanäle frei und messen ihre Länge elektronisch."),("Reinigen","Die Kanäle werden maschinell erweitert und gespült, bis sie sauber sind."),("Füllen und verschließen","Dichte Wurzelfüllung, dann ein fester Verschluss. Bei Backenzähnen folgt oft eine Krone.")]),
 extra=("Die Alternative",'<p>Lässt sich der Zahn nicht erhalten oder entscheiden Sie sich dagegen, bleibt die Entfernung. Die Lücke kann dann mit einer <a href="bruecken.html">Brücke</a>, einem <a href="implantate.html">Implantat</a> oder einer Prothese geschlossen werden. Wir vergleichen beide Wege mit Ihnen, auch bei den Kosten.</p><p>Bei Backenzähnen übernimmt die gesetzliche Kasse die Wurzelbehandlung nur unter bestimmten Voraussetzungen. Wir sagen Ihnen vorher, ob sie bei Ihnen erfüllt sind.</p>'),
 costs=[("Wurzelbehandlung, erhaltungswürdiger Zahn","BEMA","über die Kasse"),("Elektronische Längenmessung, je Kanal","GOZ 2400","Spanne folgt"),("Maschinelle Aufbereitung","GOZ","Spanne folgt"),("Krone nach Wurzelbehandlung","Festzuschuss / GOZ","siehe Kronen")],
 bonus=False,
 faq=[("Tut eine Wurzelbehandlung weh?","Mit örtlicher Betäubung spüren Sie während der Behandlung in der Regel nicht mehr als bei einer Füllung. Die Schmerzen, mit denen viele zu uns kommen, gehen vom entzündeten Nerv aus und lassen nach der Behandlung meist nach."),
   ("Wie fühlt sich der Zahn danach an?","Einige Tage kann er beim Kauen empfindlich sein. Das klingt in der Regel von selbst ab. Halten Schmerzen an oder entsteht eine Schwellung, melden Sie sich."),
   ("Wie viele Termine brauche ich?","Meist ein bis drei. Bei starker Entzündung legen wir zwischen den Sitzungen ein Medikament in den Zahn."),
   ("Brauche ich danach eine Krone?","Bei Backenzähnen oft, weil sie nach der Behandlung spröder sind und leichter brechen. Bei Frontzähnen reicht häufig eine Füllung. Wir sagen es Ihnen nach dem Befund."),
   ("Lohnt sich das, oder soll ich den Zahn ziehen lassen?","Das hängt vom Zahn ab: wie viel gesunde Substanz bleibt, wie die Wurzeln aussehen, wie das Zahnfleisch ist. Wir schätzen die Aussichten vorher ein und raten Ihnen auch ab, wenn wir sie für gering halten.")],
 related=["schmerzbehandlung","kronen","zahnentfernung"])

TREAT["kronen"] = dict(
 name="Kronen", group=("Zahnersatz","zahnersatz"),
 seo="Zahnkronen in Frankfurt: Material, Ablauf, Kosten",
 lead="Eine Krone umschließt einen geschwächten Zahn und schützt ihn vor dem Brechen. Sie wählen das Material, wir zeigen Ihnen die Unterschiede und den Eigenanteil. Zu jeder Krone bekommen Sie einen Pass mit ihrer Herkunft.",
 facts=[("Termine","2, selten 3","Dazwischen etwa 1 bis 2 Wochen"),("Materialien","Keramik, Metallkeramik, Gold","Je nach Zahn und Wunsch"),("Gesetzlich versichert","Festzuschuss","Nach genehmigtem Heil- und Kostenplan"),("Zahnersatzpass","Inklusive","Material, Labor, beteiligte Personen")],
 why=("Wann eine Krone sinnvoll ist","Wenn ein Zahn so viel Substanz verloren hat, dass eine Füllung nicht mehr hält: nach großer Karies, nach einem Bruch oder nach einer Wurzelbehandlung.",
   ["Den Zahn vor dem Brechen schützen","Kaufunktion und Form wiederherstellen","Farbe und Form an die Nachbarzähne anpassen"]),
 steps=("So entsteht Ihre Krone",[("Beratung und Plan","Wir besprechen Materialien und Kosten. Gesetzlich Versicherte reichen den Heil- und Kostenplan bei der Kasse ein."),("Vorbereitung","Unter Betäubung formen wir den Zahn, scannen ihn digital und setzen eine provisorische Krone."),("Im Labor","Zahntechnikerinnen und Zahntechniker fertigen die Krone nach dem Scan, in der Farbe Ihrer Zähne."),("Einsetzen","Wir prüfen Passform und Biss und befestigen die Krone dauerhaft."),("Ihr Pass","Sie bekommen den Zahnersatzpass, auch digital im Patientenkonto.")]),
 table=("Materialien im Vergleich",["Material","Aussehen","Geeignet für","Kasse"],[
   ("Metallkeramik","Zahnfarben verblendet, Rand kann dunkel durchscheinen","Seiten- und Frontzähne","Regelversorgung im sichtbaren Bereich"),
   ("Vollkeramik","Lichtdurchlässig wie Schmelz","Front- und Seitenzähne, bei Metallunverträglichkeit","Festzuschuss, Mehrkosten als Eigenanteil"),
   ("Gold (Vollguss)","Goldfarben","Backenzähne, sehr substanzschonend","Festzuschuss, Mehrkosten als Eigenanteil")]),
 costs=[("Krone, Regelversorgung","Festzuschuss","Spanne folgt"),("Vollkeramische Krone","GOZ 2210 + Labor","Spanne folgt"),("Provisorium","inklusive","—")],
 bonus=True,
 faq=[("Wie lange hält eine Krone?","Viele Jahre, oft deutlich länger als zehn. Entscheidend sind Pflege, regelmäßige Kontrollen und ob Sie nachts knirschen. Für Zahnersatz gilt eine gesetzliche Gewährleistung von zwei Jahren; eine weitergehende Garantie richtet sich nach dem Partnerlabor und wird vorher schriftlich genannt."),
   ("Tut das Beschleifen weh?","Nein, der Zahn wird vorher örtlich betäubt. Danach kann er einige Tage temperaturempfindlich sein."),
   ("Was ist, wenn das Provisorium herausfällt?","Bewahren Sie es auf und rufen Sie an. Wir setzen es meist am selben Tag wieder ein."),
   ("Krone oder Teilkrone?","Ist ein Teil des Zahns noch gesund, kann eine Teilkrone oder ein Onlay reichen und spart Substanz. Wir sagen Ihnen, was bei Ihrem Zahn möglich ist."),
   ("Woher kommt meine Krone?","Aus einem Meisterlabor, das wir Ihnen nennen. Der Zahnersatzpass enthält Material, Labor und die Namen der Menschen, die daran gearbeitet haben. <span class=\"ph-tag\">Labor folgt</span>")],
 related=["bruecken","implantate","wurzelbehandlung"])

TREAT["implantate"] = dict(
 name="Implantate", group=("Zahnersatz","zahnersatz"),
 seo="Zahnimplantate in Frankfurt: Ablauf, Alternativen, Kosten",
 lead="Ein Implantat ersetzt die Wurzel eines fehlenden Zahns. Darauf sitzt eine Krone, ohne dass Nachbarzähne beschliffen werden. Ob es für Sie die richtige Lösung ist, klären wir mit einer genauen Planung und im Vergleich zu Brücke und Prothese.",
 facts=[("Gesamtdauer","3–6 Monate","Einheilzeit eingeschlossen"),("Eingriff","Örtliche Betäubung","Meist 30–60 Minuten je Implantat"),("Gesetzlich versichert","Festzuschuss","Für die Krone, nicht für das Implantat"),("Planung","3D-Röntgen","Bei Bedarf, vor dem Eingriff")],
 why=("Wann ein Implantat infrage kommt","Wenn ein oder mehrere Zähne fehlen und genug Knochen vorhanden ist oder aufgebaut werden kann. Auch eine Prothese lässt sich auf Implantaten befestigen.",
   ["Nachbarzähne bleiben unberührt","Der Kieferknochen wird belastet und baut sich weniger ab","Fester Sitz, auch bei Prothesen"]),
 steps=("So läuft die Behandlung ab",[("Untersuchung und Planung","Befund, Röntgen und bei Bedarf 3D-Bild. Wir prüfen Knochen, Zahnfleisch und Allgemeingesundheit."),("Kostenplan und Bedenkzeit","Sie bekommen alle Möglichkeiten schriftlich, mit Kosten."),("Einsetzen","Unter örtlicher Betäubung setzen wir das Implantat in den Kiefer."),("Einheilen","Das Implantat verwächst mit dem Knochen, meist über einige Wochen bis Monate. Sie tragen so lange ein Provisorium."),("Krone","Scan, Fertigung im Labor, Befestigung. Dazu Ihr Zahnersatz- und Implantatpass.")]),
 table=("Implantat, Brücke oder Prothese",["","Implantat","Brücke","Teilprothese"],[
   ("Nachbarzähne","bleiben unberührt","werden beschliffen","tragen Halteelemente"),
   ("Eingriff","kleine Operation","keiner","keiner"),
   ("Behandlungsdauer","mehrere Monate","wenige Wochen","wenige Wochen"),
   ("Kasse","Festzuschuss für die Krone","Festzuschuss","Festzuschuss")]),
 costs=[("Implantat mit Krone, Einzelzahn","GOZ 9010 ff. + Labor","Spanne folgt"),("Knochenaufbau, falls nötig","GOZ 9100 ff.","Spanne folgt"),("3D-Röntgen zur Planung","GOÄ 5370","Spanne folgt"),("Festzuschuss der Kasse","wird abgezogen","—")],
 bonus=True,
 faq=[("Ist ein Implantat für jeden geeignet?","Nicht immer. Rauchen, manche Erkrankungen und Medikamente sowie zu wenig Knochen erhöhen das Risiko. Das klären wir vor jeder Planung. Manchmal ist eine Brücke die bessere Wahl."),
   ("Tut der Eingriff weh?","Während des Eingriffs sind Sie örtlich betäubt. Danach können Schwellung und Druckgefühl einige Tage anhalten; wir geben Ihnen Hinweise und sind für Fragen erreichbar."),
   ("Was ist ein Knochenaufbau?","Reicht der Kieferknochen nicht aus, kann er mit Knochenersatzmaterial ergänzt werden, oft im selben Eingriff. Das verlängert die Behandlung und verändert die Kosten; Sie erfahren es vorher."),
   ("Wie lange hält ein Implantat?","Bei guter Pflege und regelmäßiger Nachsorge oft viele Jahre. Entzündungen am Implantat sind die häufigste Ursache für Probleme; deshalb gehört die professionelle Reinigung dazu."),
   ("Wer setzt das Implantat?","Vorname Nachname, Zahnarzt, oder eine Partnerpraxis für Oralchirurgie. Die Krone fertigen und setzen wir. <span class=\"ph-tag\">Entscheidung offen</span>")],
 related=["bruecken","kronen","3d-roentgen"])

NAMES = {}
for _g,_a,_items in GROUPS:
    for _n,_s in _items: NAMES[_s]=_n
INFO_SHORT = {"zahnreinigung":"Beläge und Verfärbungen entfernen.","parodontitis":"Wenn das Zahnfleisch blutet.","fuellungen":"Materialien und Kosten im Vergleich.","aufhellung":"Hellere Zähne, in der Praxis oder zu Hause.","kontrolle-und-beratung":"Die halbjährliche Untersuchung.","schmerzbehandlung":"Termin am selben Tag.","kronen":"Material, Ablauf, Pass.","zahnentfernung":"Schonend, mit Nachsorge.","bruecken":"Eine Lücke schließen.","implantate":"Ein Zahn ohne Beschleifen ersetzt.","wurzelbehandlung":"Einen entzündeten Zahn erhalten.","3d-roentgen":"Planung in drei Dimensionen."}


# v23 Biomimetik: „Was vom Zahn bleibt" – schematische Substanzleiter nach Magne
MOLAR = "M14 150 C9 128 -2 96 -2 64 C-2 44 2 28 10 22 C14 19 18 18 24 16 C34 13 42 1 54 0 C68 0 80 12 88 22 C93 27 97 32 99 37 C99.6 38.6 100.6 38.6 101 37 C103 32 106 26 112 20 C122 10 134 1 146 2 C158 3 166 14 176 17 C182 18 186 20 190 23 C198 30 202 46 202 66 C202 100 192 128 186 150 L186 210 L14 210 Z"
MPULP = "M66 210 L66 128 C66 108 70 96 76 94 C82 92 84 104 90 108 C96 112 104 112 110 108 C116 104 118 92 124 94 C130 96 134 108 134 128 L134 210 Z"
INC = "M96 0 C104 0 108 6 110 18 L128 150 C130 170 128 192 122 210 L62 210 C58 192 56 170 58 150 L82 18 C84 6 88 0 96 0 Z"
IPULP = "M84 210 L86 120 C88 100 92 88 96 86 C100 88 102 100 104 120 L106 210 Z"
MSTAGES = [
 ("Füllung", '<path d="M76 28 C84 40 88 44 100 46 C112 44 116 40 124 28 L130 78 L70 78 Z"/>'),
 ("Inlay", '<path d="M58 20 L84 30 C92 40 96 44 100 46 C104 44 108 40 116 30 L142 20 L148 88 L52 88 Z"/>'),
 ("Teilkrone", '<path d="M58 20 L84 30 C92 40 96 44 100 46 C104 44 108 40 116 30 L150 0 L220 0 L220 106 L196 106 L150 96 L52 92 Z"/>'),
 ("Krone", '<path d="M-20 -20 L220 -20 L220 152 L176 152 L166 40 C150 46 120 50 100 50 C80 50 50 46 34 40 L24 152 L-20 152 Z"/>'),
]
ISTAGES = [
 ("Bonding", '<path d="M80 22 C82 6 88 -2 96 -2 C104 -2 110 6 112 22 L114 4 C110 -14 82 -14 78 4 Z"/>', True),
 ("Veneer", '<path d="M96 -6 C108 -6 112 4 114 18 L134 150 L126 152 L106 20 C104 8 100 4 96 4 Z"/>'),
 ("Krone", '<path d="M-20 -20 L220 -20 L220 150 L134 150 L120 152 L106 40 C104 28 100 24 96 24 C92 24 88 28 86 40 L66 152 L-20 150 Z"/>'),
]
BIO = {
 "fuellungen":("m",0,"Eine Füllung ersetzt nur, was die Karies zerstört hat. Gesunder Schmelz und gesundes Dentin bleiben stehen, die Füllung wird mit dem Zahn verklebt. Je früher sie kommt, desto kleiner bleibt sie."),
 "inlays":("m",1,"Ein Inlay oder Onlay füllt einen größeren Defekt. Es wird mit dem Zahn verklebt und kann geschwächte Höcker überdecken, ohne den ganzen Zahn rundum zu beschleifen. Reicht ein Onlay oder eine Teilkrone aus, bleibt mehr gesunde Substanz erhalten als bei einer Krone."),
 "kronen":("m",3,"Eine Krone umschließt den ganzen Zahn. Dafür wird er rundum beschliffen. Wir prüfen deshalb zuerst, ob eine geklebte Teilkrone oder ein Onlay ausreicht. Ist zu wenig Substanz übrig, etwa nach einem Bruch, schützt die Krone den Zahn am verlässlichsten."),
 "veneers":("i",1,"Ein Veneer ist eine dünne Keramikschale auf der Vorderseite des Zahns. Oft muss dafür nur wenig oder gar nichts abgetragen werden, wenn die Schale Form ergänzt statt ersetzt. Nach Pascal Magne verteilen geklebte Veneers die Kaukräfte wieder über die ganze Zahnkrone."),
 "bonding":("i",0,"Beim Bonding wird Komposit auf den Zahn aufgetragen und verklebt. Meist wird nichts abgetragen. Es ist die kleinste Stufe, bevor Veneer oder Krone in Frage kommen."),
}
def bio_section(slug):
    if slug not in BIO: return ""
    kind, hi, text = BIO[slug]
    out, pulp, stages = (MOLAR, MPULP, MSTAGES) if kind=="m" else (INC, IPULP, ISTAGES)
    figs = ""
    for i,st in enumerate(stages):
        lab,shape=st[0],st[1]; free=len(st)>2
        cid = f"bc-{slug}-{i}"
        figs += (f'<figure class="bl-step{" is-hi" if i==hi else ""}"><svg viewBox="-24 -14 248 230" aria-hidden="true" focusable="false">'
          f'<defs><clipPath id="{cid}"><path d="{out}"/></clipPath><linearGradient id="{cid}f" x1="0" y1="0" x2="0" y2="1"><stop offset=".72" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="{cid}m"><rect x="-30" y="-30" width="280" height="260" fill="url(#{cid}f)"/></mask></defs>'
          f'<g mask="url(#{cid}m)"><path class="bl-tooth" d="{out}"/><path class="bl-pulp" d="{pulp}"/>'
          + (f'<g class="bl-rest">{shape}</g>' if free else f'<g class="bl-rest" clip-path="url(#{cid})">{shape}</g>')
          + f'<path class="bl-line" d="{out}"/></g></svg><figcaption>{lab}</figcaption></figure>')
    return (f'<section class="prose bio" id="substanz" aria-labelledby="h-bio"><h2 id="h-bio">Was vom Zahn bleibt</h2><div>'
      f'<p class="lead">{text}</p>'
      f'<div class="bl" role="img" aria-label="Schematischer Vergleich: {", ".join(l for l,*_ in stages)}. Hervorgehoben: {stages[hi][0]}. Dunkle Fläche: Versorgung, helle Fläche: eigener Zahn.">{figs}</div>'
      f'<p class="bl-key"><span><i class="k-own"></i>Eigener Zahn</span><span><i class="k-rest"></i>Versorgung</span><span>Schematisch, nicht maßstäblich</span></p>'
      f'<p class="bl-src">Nach dem Vorbild des Zahns: <a href="../praxis.html#vorbild">So arbeiten wir</a></p></div></section>')

def render(slug, tlink):
    t = TREAT[slug]; P="../"; g, ga = t["group"]
    rel = lambda s: (f'{s}.html' if s in TREAT else f'index.html#{s}')
    facts = "".join(f'<div class="fact"><dt>{a}</dt><dd>{b}<small>{c}</small></dd></div>' for a,b,c in t["facts"])
    wt, wl, wli = t["why"]
    steps = "".join(f'<li><div><strong>{a}</strong><span>{b}</span></div></li>' for a,b in t["steps"][1])
    mid = ""
    if "extra" in t:
        mid = f'<section class="prose" aria-labelledby="h-extra"><h2 id="h-extra">{t["extra"][0]}</h2><div>{t["extra"][1]}</div></section>'
    if "table" in t:
        tt, head, rows = t["table"]
        mid = (f'<section class="prose" id="vergleich" aria-labelledby="h-vgl"><h2 id="h-vgl">{tt}</h2><div class="sheet" style="overflow-x:auto"><table class="cmp"><thead><tr>' +
          "".join(f'<th scope="col">{h}</th>' for h in head) + '</tr></thead><tbody>' +
          "".join('<tr><th scope="row">'+r[0]+'</th>'+"".join(f'<td>{c}</td>' for c in r[1:])+'</tr>' for r in rows) + '</tbody></table></div></section>')
    costs = "".join(f'<tr><td>{a}</td><td class="code">{b}</td><td class="num">{c}</td></tr>' for a,b,c in t["costs"])
    bonus = ('<section class="prose" id="bonusheft" aria-labelledby="h-bonus"><h2 id="h-bonus">Bonusheft</h2><div><p>Beim Zahnersatz zahlt die Kasse einen Festzuschuss. Mit lückenlos nachgewiesenen Kontrollen über fünf oder zehn Jahre steigt er. Wir tragen jede Kontrolle ein, auf Wunsch auch digital im <a href="../konto.html">Patientenkonto</a>.</p><p><a href="../kosten.html#bonusheft">Wie sich der Zuschuss berechnet</a></p></div></section>') if t["bonus"] else ""
    faq = "".join(f'<details><summary>{q}</summary><div><p>{a}</p></div></details>' for q,a in t["faq"])
    related = "".join(f'<li><a class="svc" href="{rel(s)}"><strong>{NAMES[s]}</strong><span>{INFO_SHORT.get(s,"")}</span></a></li>' for s in t["related"])
    import re
    ld = json.dumps({"@context":"https://schema.org","@graph":[
      {"@type":"MedicalWebPage","name":t["name"],"lastReviewed":"2026-11","reviewedBy":{"@type":"Person","name":"Vorname Nachname (Platzhalter)"}},
      {"@type":"Dentist","name":"Zahnstudio (Platzhalter)","telephone":"+49 69 0000 0000","address":{"@type":"PostalAddress","addressLocality":"Frankfurt am Main","postalCode":"60000","streetAddress":"Straße und Hausnummer"}},
      {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub("<[^>]+>","",a)}} for q,a in t["faq"]]}]}, ensure_ascii=False)
    body = f'''
<div class="localnav"><div class="wrap"><strong>{t["name"]}</strong>
  <a href="#ablauf">Ablauf</a><a class="opt" href="#kosten">Kosten</a><a href="#fragen">Fragen</a>
  <a class="btn dark" href="../besuch.html#termin">Termin buchen</a></div></div>
<nav class="wrap crumbs" aria-label="Brotkrumen"><ol><li><a href="../index.html">Start</a></li><li><a href="index.html">Behandlungen</a></li><li><a href="index.html#{ga}">{g}</a></li><li aria-current="page">{t["name"]}</li></ol></nav>
<section class="wrap phero" aria-labelledby="h1">
  <h1 id="h1">{t["name"]}</h1>
  <div class="hero-row">
    <p class="lead">{t["lead"]}</p>
    <div class="acts"><a class="btn dark" href="../besuch.html#termin">Termin buchen</a><a class="btn line" href="tel:+496900000000">069&nbsp;0000&nbsp;0000</a></div>
  </div>
  <p class="meta"><span>Straße und Hausnummer, 60000 Frankfurt am Main</span><span><span class="dot" aria-hidden="true"></span><span data-open-status>Heute geöffnet</span></span></p>
  <dl class="facts-row">{facts}</dl>
</section>
<div class="wrap">
  <section class="prose" aria-labelledby="h-warum"><h2 id="h-warum">{wt}</h2><div><p class="lead">{wl}</p><ul class="check">{"".join(f"<li>{x}</li>" for x in wli)}</ul></div></section>
  {bio_section(slug)}
  <section class="prose" id="ablauf" aria-labelledby="h-ablauf"><h2 id="h-ablauf">{t["steps"][0]}</h2><ol class="steps" style="margin-top:0">{steps}</ol></section>
  {mid}
  <section class="prose" id="kosten" aria-labelledby="h-kost"><h2 id="h-kost">Kosten</h2>
    <div class="sheet"><table><thead><tr><th scope="col">Leistung</th><th scope="col" class="code">Abrechnung</th><th scope="col" class="num">Ihr Anteil</th></tr></thead><tbody>{costs}</tbody></table>
    <p class="foot">Orientierung, kein Angebot. Ihr Anteil hängt vom Befund ab und steht nach der Untersuchung in Ihrem schriftlichen Kostenplan. Gebührennummern vor Livegang durch die Abrechnung zu prüfen. <a href="../kosten.html">Alle Preise</a></p></div></section>
  {bonus}
  <section class="prose" aria-labelledby="h-wer"><h2 id="h-wer">Wer Sie behandelt</h2>
    <div class="who"><div class="who-ph"><img src="../img/04_team_a.jpg" alt="Porträt eines Mannes mit Brille und grauem Bart"></div>
    <div><span class="name">Vorname Nachname</span><span class="role" style="display:block;color:var(--basalt)">Zahnarzt, Praxisinhaber · Deutsch, Englisch, Polnisch</span><p class="muted" style="margin-top:8px;font-size:17px">Sie sehen bei jedem Termin dieselbe Person, wenn Sie das möchten. <span class="ph-tag">Platzhalter</span></p></div></div></section>
  <section class="prose" id="fragen" aria-labelledby="h-faq"><h2 id="h-faq">Häufige Fragen</h2><div class="faq">{faq}</div></section>
  <section class="prose" aria-labelledby="h-auch"><h2 id="h-auch">Das könnte Sie auch interessieren</h2><ul class="services rel">{related}</ul></section>
  <p class="credit" style="padding-bottom:24px">Medizinisch geprüft von Vorname Nachname, Zahnarzt · Stand: November 2026 <span class="ph-tag">Platzhalter</span></p>
</div>
<section class="dark band" aria-labelledby="h-cta" style="padding-block:clamp(56px,7vw,96px)">
  <div class="wrap jobs">
    <div><h2 id="h-cta">Termin zur Beratung</h2><p class="lead" style="margin-top:16px">Online in zwei Minuten oder am Telefon. Ersttermine meist innerhalb einer Woche.</p></div>
    <div class="acts"><a class="btn light" href="../besuch.html#termin">Termin buchen</a><a class="btn line" style="border-color:var(--kalk)" href="tel:+496900000000">069&nbsp;0000&nbsp;0000</a></div>
  </div>
</section>
<script type="application/ld+json">{ld}</script>
'''
    body = re.sub(r"[ \t]+\n", "\n", body)
    return (t["seo"]+" – Zahnstudio", t["seo"]+": Ablauf, Dauer, Kosten, Kassenleistung und häufige Fragen. Entwurf.", body)
