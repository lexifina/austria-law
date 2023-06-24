### Anlage 2

### zu § 7

### Daten der Schulen für die für Zwecke der Bundesstatistik zum Bildungswesen

- 1. Definitionen, Verweise, Begriffsbestimmungen:

1.1 Definition der Schnittstellen zwischen den Schulen und der Bundesanstalt „Statistik Österreich“: Als Schnittstelle für die Datenübermittlung fungiert eine XML-Datei im Zeichensatzformat UTF8, Datumsfelder sind im Format JJJJ-MM-TT abzuspeichern. Die Datei beginnt mit der Zeichenfolge ?xml version=„1.0“ encoding=„UTF-8“?.

Sollte eine Übermittlung mittels XML-Datei nicht möglich sein, so ist eines der von der Bundesanstalt „Statistik Österreich“ vorgegebenen Formate zu verwenden.

1.2 Verweise auf bundesgesetzliche Rechtsvorschriften sind wie folgt zu verstehen: „SchPflG“ = Schulpflichtgesetz 1985, BGBl. Nr. 76/1985, „E-GovG“ = EGovernment-Gesetz, BGBl. I Nr. 10/2004.

- 2. Das Wurzel-Element bildungsdokumentation muss genau einmal pro Datenübermittlung vorhanden sein und weist folgende Attribute auf:

| Attribut | Wert |

| xmlns | mit dem Wert „bildungsdokumentation_schueler“ |

| meldedatum | mit dem Datum dieser Meldung |

| meldeart | mit „n“ für eine Neumeldung zu diesem Meldedurchgang (standard, überschreibt alle allfälligen bisherigen Meldungen dieser Schule zu diesem Meldedurchgang) |

| mit „e“ für die Ergänzung zusätzlicher Informationen |

| absender | mit der (Schul)Kennzahl des Absenders |

- 3. Das Element schule ist ein Kind-Element von „bildungsdokumentation“, muss mindestens einmal pro Datenmeldung vorhanden sein (Schülerinnen oder Schüler von Exposituren, dislozierten Klassen u. ä. sind getrennt unter den Schulkennzahlen der dislozierten Stellen zu melden) und weist folgendes Attribut auf:

| Attribut | Wert |

| skz | mit der Schulkennzahl der Schule, für die diese Meldung erfolgt (gemäß der von der Bundesministerin oder dem Bundesminister für Bildung, Wissenschaft und Forschung zur Verfügung gestellten österreichischen Schulendatei) |

- 4. Das Element schueler ist ein Kind-Element von „schule“, muss mindestens einmal vorhanden sein und weist folgende Attribute auf:

| Attribut | Wert |

| vbPKBF | mit dem verschlüsselten bereichsspezifischen Personenkennzeichen Bildung und Forschung gemäß § 9 E-GovG (wenn verfügbar) |

| vbPKAS | mit dem verschlüsselten bereichsspezifischen Personenkennzeichen Amtliche Statistik gemäß § 9 E-GovG (wenn verfügbar) |

| svnr | bis zur Ausstattung mit bPK mit der Sozialversicherungsnummer der Schülerin oder des Schülers (wenn verfügbar) |

| ersatz | mit der Ersatzkennung für die Schülerin oder den Schüler, wenn die bereichsspezifischen Personenkennzeichen nicht verfügbar sind bzw. bis zur Ausstattung mit bPK, wenn die Sozialversicherungsnummer („svnr“) nicht verfügbar ist |

| gebdat | mit dem Geburtsdatum der Schülerin oder des Schülers |

| geschlecht | mit dem Geschlecht der Schülerin oder des Schülers („m“ für männlich, „w“ für weiblich, „x“ für divers, „o“ für offen, „i“ für inter und „k“, wenn von jeglicher Geschlechtsangabe abgesehen wurde) |

| staat | mit der Staatsangehörigkeit der Schülerin oder des Schülers (nach Maßgabe des von der Bundesministerin oder vom Bundesminister für Bildung, Wissenschaft und Forschung zur Verfügung gestellten Verzeichnisses der Staatencodes) |

| erstsprache1 | mit der (ersten) Angabe zu der Sprache bzw. den Sprachen der Schülerin oder des Schülers, in der bzw. denen der Spracherwerb bis zur Vollendung des dritten Lebensjahrs erfolgte („Erstsprache(n)“) (nach Maßgabe des von der Bundesministerin oder vom Bundesminister für Bildung, Wissenschaft und Forschung zur Verfügung gestellten Verzeichnisses der Sprachencodes) |

| erstsprache2 | mit der (gegebenenfalls) zweiten Angabe zu den Sprachen der Schülerin oder des Schülers, in denen der Spracherwerb bis zur Vollendung des dritten Lebensjahrs erfolgte („Erstsprachen“) (nach Maßgabe des von der Bundesministerin oder vom Bundesminister für Bildung, Wissenschaft und Forschung zur Verfügung gestellten Verzeichnisses der Sprachencodes) |

| erstsprache3 | mit der (gegebenenfalls) dritten Angabe zu den Sprachen der Schülerin oder des Schülers, in denen der Spracherwerb bis zur Vollendung des dritten Lebensjahrs erfolgte („Erstsprachen“) (nach Maßgabe des von der Bundesministerin oder vom Bundesminister für Bildung, Wissenschaft und Forschung zur Verfügung gestellten Verzeichnisses der Sprachencodes) |

| alltagsprache1 | mit der (ersten) Angabe über die im Alltag regelmäßig gebrauchte(n) Sprache(n) der Schülerin oder des Schülers (nach Maßgabe des von der Bundesministerin oder vom Bundesminister für Bildung, Wissenschaft und Forschung zur Verfügung gestellten Verzeichnisses der Sprachencodes) |

| alltagsprache2 | mit der (gegebenenfalls) zweiten Angabe über die im Alltag regelmäßig gebrauchten Sprachen der Schülerin oder des Schülers (nach Maßgabe des von der Bundesministerin oder vom Bundesminister für Bildung, Wissenschaft und Forschung zur Verfügung gestellten Verzeichnisses der Sprachencodes) |

| alltagsprache3 | mit der (gegebenenfalls) dritten Angabe über die im Alltag regelmäßig gebrauchten Sprachen der Schülerin oder des Schülers (nach Maßgabe des von der Bundesministerin oder vom Bundesminister für Bildung, Wissenschaft und Forschung zur Verfügung gestellten Verzeichnisses der Sprachencodes) |

| spf | mit der Angabe, ob ein sonderpädagogischer Förderbedarf bescheidmäßig festgestellt ist („f“) bzw. bei noch laufenden Verfahren („v“), sonst „n“ |

| integr-berufsausb | mit der Angabe, ob eine Inanspruchnahme einer Ausbildung gemäß § 11a Abs. 1 oder § 11b Abs. 1 des Land- und forstwirtschaftliches Berufsausbildungsgesetzes, BGBl. Nr. 298/1990, in der Fassung BGBl. I Nr. 157/2013, vorliegt, sonst „n“. Angabe „v“ für die „verlängerte Lehre“ und „t“ für die „Teilqualifikation“ |

| plz | mit der Postleitzahl der Heimatadresse der Schülerin oder des Schülers, bei einer Auslandsadresse Eintrag des Postleitzahlen-Ersatzcodes nach Maßgabe des von der Bundesministerin oder vom Bundesminister für Bildung, Wissenschaft und Forschung zur Verfügung gestellten Verzeichnisses der Staatencodes |

| ort | mit der Bezeichnung des Ortes der Heimatadresse der Schülerin oder des Schülers |

| zusatzort | mit der Kennung „j“, wenn eine zusätzliche Wohnadresse am Bildungsort besteht, sonst „n“ |

| matrikel | für ein bildungseinrichtungsspezifisches Personenkennzeichen |

| eingeschult | mit der Angabe des Kalenderjahres, in dem die Schülerin oder der Schüler in die erste Schulstufe bzw. als Schulpflichtige oder Schulpflichtiger in die Vorschulstufe eintrat (gegebenenfalls gemäß Rückrechnung nach dem SchPflG, zB bei Zuzug aus dem Ausland) |

- 5. Das Element ausbildung ist ein Kind-Element von „schueler“, muss pro Schülerin oder pro Schüler und Datenmeldung einmal bzw. bei Wechsel der Ausbildung innerhalb der Schule zweimal vorhanden sein und weist folgende Attribute auf:

| Attribut | Wert |

| beginn | mit dem Datum des Beginns der laufenden bzw. – wenn beendet – letzten Ausbildung |

| schulform | mit der Schulformkennzahl dieser Ausbildung (nach Maßgabe der von der Bundesministerin oder vom Bundesminister für Bildung, Wissenschaft und Forschung zur Verfügung gestellten Schulformendatei) |

| stand | mit der Information über den gegenwärtigen Stand dieser Ausbildung mit folgenden Ausprägungen: |

| „aa“ | erfolgreich abgeschlossen mit einer Abschlussprüfung |

| „ab“ | erfolgreich abgeschlossen mit einer Berufsreifeprüfung |

| „al“ | erfolgreich abgeschlossener Berufsschulbesuch |

| „as“ | erfolgreich abgeschlossen mit einer sonstigen abschließenden Prüfung |

| „az“ | erfolgreich abgeschlossene weiterführende Ausbildung ohne abschließende Prüfung (dh. mit positivem Abschlusszeugnis) |

| „ba“ | Beendigung des Schulbesuchs mit noch nicht erfolgreich bestandener abschließender Prüfung |

| „bb“ | nicht erfolgreicher Abschluss der Berufsschule |

| „bl“ | vorzeitige Beendigung der Berufsschule infolge Beendigung des Lehrverhältnisses |

| „br“ | Abmeldung vom Schulbesuch während des Schuljahres |

| „bs“ | vorzeitige Beendigung dieser Ausbildung durch schulinternen Wechsel in eine andere Ausbildung |

| „bu“ | vorzeitige Beendigung der Ausbildung wegen ansonstiger Überschreitung der Höchstdauer |

| „bw“ | vorzeitige Beendigung der Ausbildung wegen nicht mehr zulässiger Wiederholung |

| „bz“ | sonstige nicht erfolgreiche Beendigung der Ausbildung |

| „eb“ | nicht abschließende Externistenprüfung bestanden |

| „en“ | Externistenprüfung nicht bestanden |

| „ff“ | Fortsetzung der an der meldenden Schule bereits laufenden Ausbildung durch freiwillige Wiederholung der Schulstufe |

| „fm“ | Fortsetzung der an der meldenden Schule bereits laufenden modularen Ausbildung |

| „fn“ | Fortsetzung der an der meldenden Schule bereits laufenden Ausbildung in der nächsten Stufe |

| „fp“ | Fortsetzung der Ausbildung nach einem reinen Praxisjahr bzw. Praxissemester ohne Schulbesuch |

| „fu“ | Fortsetzung der an der meldenden Schule bereits laufenden Ausbildung durch Überspringen einer Schulstufe bzw. eines Semesters |

| „fv“ | Fortsetzung des an der meldenden Schule bereits im vorangegangenen Schuljahr begonnenen Lehrganges, Kurses oder Ausbildungsjahres bzw. semesters (bei schuljahresüberschneidender Ausbildungsorganisation) |

| „fw“ | Fortsetzung der an der meldenden Schule bereits laufenden Ausbildung durch Wiederholung der Schulstufe bzw. des Semesters |

| „kl“ | letztmalige Wiederholung einer Teilprüfung einer abschließenden Prüfung wurde nicht bestanden |

| „kw“ | erste oder zweite Wiederholung einer Teilprüfung einer abschließenden Prüfung wurde nicht bestanden |

| „ne“ | Neueinstieg in die erste lehrplanmäßig vorgesehene Stufe bzw. das erste lehrplanmäßig vorgesehene Semester dieser Ausbildung |

| „nf“ | Fortsetzung der zuletzt an einer anderen Schule besuchten Ausbildung durch freiwillige Wiederholung der Schulstufe bzw. des Semesters an dieser Schule |

| „ni“ | Neueinstieg in eine höhere Stufe bzw. ein höheres Semester dieser Ausbildung aus einer Schule im Ausland (Zuwanderung) |

| „nm“ | Neueinstieg in die modulare Ausbildung an der meldenden Schule |

| „nn“ | Fortsetzung der zuletzt an einer anderen Schule besuchten Ausbildung in der nächsten vorgesehenen Stufe an dieser Schule |

| „nq“ | Neueinstieg in eine höhere Stufe bzw. ein höheres Semester dieser Ausbildung infolge Übertritt aus einer anderen Ausbildung |

| „nr“ | Anmeldung zum Schulbesuch während des Schuljahres |

| „nu“ | Fortsetzung der zuletzt an einer anderen Schule besuchten Ausbildung durch Überspringen einer Schulstufe bzw. eines Semesters an dieser Schule |

| „nw“ | Fortsetzung der zuletzt an einer anderen Schule besuchten Ausbildung durch Wiederholung der Schulstufe bzw. des Semesters an dieser Schule |

| „up“ | Unterbrechung des Schulbesuchs für ein reines Praxisjahr bzw. Praxissemester ohne Schulbesuch |

| ende | mit dem Datum der Beendigung dieser Ausbildung (wenn zutreffend, dh. das Merkmal in „stand“ beginnt mit „a“ oder „b“ bzw. lautet „kl“) |

- 6. Das Element ausbildungsdetails ist ein Kind-Element von „ausbildung“, muss genau einmal pro laufender Ausbildung (dh. der Wert des Attributes „stand“ in Z 5 beginnt mit „f“ oder „n“) vorhanden sein und weist folgende Attribute auf:

| Attribut | Wert |

| schuljahr | mit der Angabe des laufenden Schuljahres |

| semester | bei nicht ganzjähriger Ausbildungsorganisation mit den Ausprägungen |

| „w“ | für die Meldung zum Wintersemester |

| „s“ | für die Meldung zum Sommersemester |

| „l“ | für die Meldung zu einem unterjährigen Lehrgang |

| sonst „g“ für ganzjährige Ausbildungsorganisation |

| klasse | mit der (schulüblichen) Bezeichnung der besuchten (Stamm)Klasse bzw. Jahrgang usw., wobei die erste Stelle numerisch ist und das Ausbildungsjahr bzw. semester dieses Lehrplans wiedergibt (der Wertevorrat pro Lehrplan ist in der von der Bundesministerin oder vom Bundesminister für Bildung, Wissenschaft und Forschung zur Verfügung gestellten Schulformendatei definiert), die weiteren Stellen dienen zur Unterscheidung von Parallelklassen innerhalb der Schule; Klassenteile einer Stammklasse unterscheiden sich nicht in der Klassenbezeichnung, sondern durch die Schulformkennzahl bzw. Schulstufe |

| organisation | mit der Information über die Art der Unterrichtsorganisation in dieser Klasse, in folgender Ausprägung: |

| „g“ | für ganzjährig |

| „h“ | für halbjährig (semesterweise) |

| „l“ | für lehrgangsmäßig |

| „m“ | für modular |

| „s“ | für saisonmäßig und |

| „v“ | für verkürztes Unterrichtsjahr mit späterem Beginn |

| schulstufe | mit der von der Schülerin oder vom Schüler besuchten Schulstufe, die eine schulartenübergreifende Nummerierung der Ausbildungsjahre ist, beginnend mit „1“ für das 1. Grundschuljahr und „0“ für die Vorschulstufe (der Wertevorrat pro Lehrplan ist in der von der Bundesministerin oder vom Bundesminister für Bildung, Wissenschaft und Forschung zur Verfügung gestellten Schulformendatei definiert) |

| sfkz | mit der Schulformkennzahl für die besuchte Ausbildung (Lehrplan) gemäß der von der Bundesministerin oder vom Bundesminister für Bildung, Wissenschaft und Forschung zur Verfügung gestellten Schulformendatei |

| status | mit der Angabe über den Schülerstatus in folgenden Ausprägungen: |

| „o“ | für ordentliche Schülerinnen und Schüler |

| „a“ | für der allgemeinen Schulpflicht unterliegende außerordentliche Schülerinnen und Schüler, deren Aufnahme als ordentliche Schülerinnen und Schüler wegen mangelnder Kenntnis der Unterrichtssprache nicht zulässig ist |

| „b“ | für der allgemeinen Schulpflicht unterliegende außerordentliche Schülerinnen und Schüler, deren Aufnahme als ordentliche Schülerinnen und Schüler aus dem Grund der Ablegung einer Einstufungsprüfung nicht zulässig ist |

| „c“ | für nicht der allgemeinen Schulpflicht unterliegende außerordentliche Schülerinnen und Schüler, deren Aufnahme als ordentliche Schülerinnen und Schüler wegen mangelnder Kenntnis der Unterrichtssprache nicht zulässig ist |

| „d“ | für nicht der allgemeinen Schulpflicht unterliegende außerordentliche Schülerinnen und Schüler, deren Aufnahme als ordentliche Schülerinnen und Schüler aus anderen Gründen nicht zulässig ist |

| bilingual | mit der Information, ob fremdsprachiger bzw. zweisprachiger Unterricht (Lebende Fremdsprache als Unterrichtssprache) besucht wird, in folgenden Ausprägungen: |

| „d“ | für durchgehend fremd- bzw. zweisprachigen Unterricht |

| „k“ | für (praktisch) keinen fremd- bzw. zweisprachigen Unterricht |

| „t“ | für teilweise fremd- bzw. zweisprachigen Unterricht |

| bilingualsprache | mit der Angabe der Sprache gemäß dem von der Bundesministerin oder vom Bundesminister für Bildung, Wissenschaft und Forschung zur Verfügung gestellten Fremdsprachenverzeichnis |

| deutschfoerderung | mit der Information, ob und in welcher Form die Schülerin oder der Schüler Deutschförderung erhält, in folgenden Ausprägungen: |

| „kdf“ | für keine Deutschfördermaßnahme |

| „daz“ | für den Unterricht ordentlicher Schülerinnen und Schüler nach dem Lehrplan Deutsch sowie allfälligen Lehrplanzusätzen und didaktischen Grundsätzen für Deutsch als Zweitsprache |

| „kl“ | für Unterricht in einer parallel zur Stammklasse geführten Deutschförderklasse |

| „kli“ | für Unterricht in einer integrativen Deutschförderklasse |

| „ku“ | für Unterricht in einem parallel zur Stammklasse geführten Deutschförderkurs |

| „kui“ | für Unterricht in einem integrativen Deutschförderkurs |

| betreuung | mit der Angabe, ob zum Stichtag ein Angebot einer schulischen Nachmittagsbetreuung bzw. der Betreuungsteil ganztägiger Schulformen von der Schülerin oder vom Schüler genutzt wird, samt Angabe der angemeldeten Tage, in folgender Ausprägung: |

| „0“ | für keine Nutzung (bzw. kein Angebot) |

| „1“ | für Anmeldung/Nutzung für einen Tag pro Woche |

| „2“ | für Anmeldung/Nutzung für zwei Tage pro Woche |

| „3“ | für Anmeldung/Nutzung für drei Tage pro Woche |

| „4“ | für Anmeldung/Nutzung für vier Tage pro Woche |

| „5“ | für Anmeldung/Nutzung für fünf Tage pro Woche |

| betreuungsform | mit der Angabe, ob bzw. welche Art der Betreuungsform besucht wird: |

| „g“ | „getrennte“ Form |

| „v“ | „verschränkte“ Form, nur möglich, wenn „betreuung“ = „5“ |

| „k“ | keine Betreuung, nur möglich, wenn „betreuung“ = „0“ |

- 7. Das Element erstsprachenunterricht ist ein Kind-Element von „ausbildungsdetails“, muss für jede Erstsprache, in der die Schülerin oder der Schüler im laufenden Schuljahr bzw. Semester in Form des „muttersprachlichen Unterrichts“ unterrichtet wird, einmal vorhanden sein und weist folgende Attribute auf:

| Attribut | Wert |

| fach | mit der Angabe des Faches (Gegenstands) gemäß dem von der Bundesministerin oder vom Bundesminister für Bildung, Wissenschaft und Forschung zur Verfügung gestellten Sprachenverzeichnis |

| gegenstandsart | mit der Angabe der Art des Gegenstands, in folgender Differenzierung: |

| „fk“ | für Freigegenstand in Kursform; Eingabe nur ab 5. Schulstufe möglich |

| „fi“ | für Freigegenstand in integrativer Form; Eingabe nur ab 5. Schulstufe möglich |

| „uk“ | für unverbindliche Übung in Kursform |

| „ui“ | für unverbindliche Übung in integrativer Form |

| wochenstunden | mit der Angabe der Wochenstunden dieses Gegenstands laut Stundentafel |

- 8. Das Element schulerfolg ist ein Kind-Element von „ausbildung“, muss genau einmal pro Ausbildung einer Schülerin oder eines Schülers vorhanden sein, wenn diese Ausbildung nicht erst im aktuellen Jahrgang begonnen wurde (dh. der Wert des Attributes „stand“ in Z 5 beginnt nicht mit „n“) und weist folgende Attribute auf:

| Attribut | Wert |

| schuljahr | mit der Angabe des abgelaufenen Schuljahres, auf das sich diese Schulerfolgsmeldung bezieht |

| semester | bei nicht ganzjähriger Ausbildungsorganisation mit den Ausprägungen |

| „w“ | für die Meldung zum Wintersemester |

| „s“ | für die Meldung zum Sommersemester |

| „l“ | für die Meldung zu einem unterjährigen Lehrgang, |

| sonst „g“ für ganzjährige Ausbildungsorganisation |

| klasse | mit der (schulüblichen) Bezeichnung der zuletzt besuchten (Stamm)Klasse bzw. Jahrgang usw., wobei die erste Stelle numerisch ist und das Ausbildungsjahr bzw. -semester dieses Lehrplans wiedergibt (der Wertevorrat pro Lehrplan ist in der von der Bundesministerin oder vom Bundesminister für Bildung, Wissenschaft und Forschung zur Verfügung gestellten Schulformendatei definiert), die weiteren Stellen dienen zur Unterscheidung von Parallelklassen innerhalb der Schule; Klassenteile einer Stammklasse unterscheiden sich nicht in der Klassenbezeichnung, sondern durch die Schulformkennzahl bzw. Schulstufe |

| organisation | mit der Information über die Art der Unterrichtsorganisation in dieser Klasse, in folgender Ausprägung: |

| „g“ | für ganzjährig |

| „h“ | für halbjährig (semesterweise) |

| „l“ | für lehrgangsmäßig |

| „m“ | für modular |

| „s“ | für saisonmäßig und |

| „v“ | für verkürztes Unterrichtsjahr mit späterem Beginn |

| schulstufe | Mit der von der Schülerin oder vom Schüler in diesem Ausbildungsdurchgang besuchten Schulstufe (der Wertevorrat pro Lehrplan ist in der von der Bundesministerin oder vom Bundesminister für Bildung, Wissenschaft und Forschung zur Verfügung gestellten Schulformendatei definiert) |

| sfkz | mit der Schulformkennzahl für diese Ausbildung (Lehrplan) gemäß der von der Bundesministerin oder vom Bundesminister für Bildung, Wissenschaft und Forschung zur Verfügung gestellten Schulformendatei |

| status | mit der Angabe über den Schülerstatus in folgenden Ausprägungen: |

| „o“ | für ordentliche Schülerinnen und Schüler |

| „a“ | für der allgemeinen Schulpflicht unterliegende außerordentliche Schülerinnen und Schüler, deren Aufnahme als ordentliche Schülerinnen und Schüler wegen mangelnder Kenntnis der Unterrichtssprache nicht zulässig ist |

| „b“ | für der allgemeinen Schulpflicht unterliegende außerordentliche Schülerinnen und Schüler, deren Aufnahme als ordentliche Schülerinnen und Schüler aus dem Grund der Ablegung einer Einstufungsprüfung nicht zulässig ist |

| „c“ | für nicht der allgemeinen Schulpflicht unterliegende außerordentliche Schülerinnen und Schüler, deren Aufnahme als ordentliche Schülerinnen und Schüler wegen mangelnder Kenntnis der Unterrichtssprache nicht zulässig ist |

| „d“ | für nicht der allgemeinen Schulpflicht unterliegende außerordentliche Schülerinnen und Schüler, deren Aufnahme als ordentliche Schülerinnen und Schüler aus anderen Gründen nicht zulässig ist |

| deutschfoerderung | mit der Information, ob und in welcher Form die Schülerin oder der Schüler Deutschförderung am Ende des abgelaufenen Schuljahres (bzw. Semesters oder Lehrganges) erhalten hat, in folgenden Ausprägungen: |

| „kdf“ | für keine Deutschfördermaßnahme |

| „daz“ | für den Unterricht ordentlicher Schülerinnen und Schüler nach dem Lehrplan Deutsch sowie allfälligen Lehrplanzusätzen und didaktischen Grundsätzen für Deutsch als Zweitsprache |

| „kl“ | für Unterricht in einer parallel zur Stammklasse geführten Deutschförderklasse |

| „kli“ | für Unterricht in einer integrativen Deutschförderklasse |

| „ku“ | für Unterricht in einem parallel zur Stammklasse geführten Deutschförderkurs |

| „kui“ | für Unterricht in einem integrativen Deutschförderkurs |

| jahreserfolg | mit der Gesamtbeurteilung im letzten Jahreszeugnis (bzw. Semester- oder Lehrgangszeugnis) in folgender Ausprägung: |

| „a“ | für Beurteilung mit ausgezeichnetem Erfolg |

| „b“ | für berechtigt zum Aufsteigen trotz negativer oder keiner Beurteilung an Schulen für Berufstätige |

| „e“ | für berechtigt zum Aufsteigen mit negativer Beurteilung in der ersten oder zweiten Schulstufe |

| „f“ | für berechtigt zum Aufsteigen infolge eines fremdsprachigen Schulbesuchs im Ausland |

| „g“ | für Beurteilung mit gutem Erfolg |

| „h“ | für berechtigt zum Aufsteigen mit „Nicht genügend“ nach Unterricht gemäß dem höheren Leistungsniveau |

| „k“ | für berechtigt zum Aufsteigen mit einem „Nicht genügend“ |

| „n“ | für nicht berechtigt zum Aufsteigen oder nicht erfolgreichen Abschluss der letzten Schulstufe infolge negativer oder fehlender Beurteilung(en) – soweit nicht eine andere Merkmalsausprägung zutrifft |

| „o“ | Für Schülerinnen und Schüler ohne Beurteilung des Schulerfolgs (außerordentliche Schülerinnen und Schüler, vorzeitige Abmeldung usw.) |

| „p“ | für berechtigt zum Aufsteigen oder erfolgreichen Abschluss der letzten Schulstufe mit positiver Beurteilung in allen Pflichtgegenständen |

| „r“ | für nicht berechtigt zum Aufsteigen oder nicht erfolgreichen Abschluss der letzten Schulstufe wegen nicht zurückgelegter Pflichtpraktika |

| „w“ | für berechtigt zum Aufsteigen trotz negativer Beurteilung bei Wiederholung nach einem „Befriedigend“ in diesem Gegenstand |

| „x“ | für berechtigt zum Aufsteigen mit zwei „Nicht genügend“ |

| „z“ | für keine Jahres- bzw. Semesterbeurteilung bei modularen Ausbildungen |

| nichtgen | mit der Anzahl der „Nicht genügend“ in Pflichtgegenständen (nach allfälligen Wiederholungs-, Nachtrags- oder Semesterprüfungen) |

| wdhp-angetr | mit der Zahl der Wiederholungs-, Nachtrags- oder Semesterprüfungen usw., zu denen die Schülerin oder der Schüler angetreten ist |

| wdhp-bestand | mit der Zahl der davon bestandenen Wiederholungs-, Nachtrags- oder Semesterprüfungen usw. |

| wiederholung | mit der Angabe bezüglich der Wiederholungsberechtigung, in folgenden Ausprägungen: |

| „a“ | für aufstiegsberechtigt bzw. letzte Stufe erfolgreich abgeschlossen |

| „b“ | für berechtigt zum Wiederholen |

| „n“ | für nicht berechtigt zum Wiederholen |

- 9. Das Element gegenstand ist ein Kind-Element von „schulerfolg“, muss für jede Fremdsprache, in der die Schülerin oder der Schüler im abgelaufenen Schuljahr bzw. Semester unterrichtet wurde, einmal vorhanden sein und weist folgende Attribute auf:

| Attribut | Wert |

| fach | mit der Angabe des Faches (Gegenstands) gemäß dem von der Bundesministerin oder vom Bundesminister für Bildung, Wissenschaft und Forschung zur Verfügung gestellten Fremdsprachenverzeichnis |

| sprachennr | für die Angabe bei lebenden Fremdsprachen, ob es sich dabei um die 1., 2., 3., 4. (oder weitere) lebende Fremdsprache handelt („1“, „2“, „3“, „4“) |

| pflichtig | mit der Angabe zur Pflichtigkeit dieses Faches, in folgender Differenzierung: |

| „a“ | für alternativen Pflichtgegenstand bzw. Wahlpflichtgegenstand |

| „f“ | für Freigegenstand |

| „p“ | für (in der Stundentafel fix vorgegebenen) Pflichtgegenstand |

| „s“ | für Seminar |

| „u“ | für unverbindliche Übung |

| „v“ | für verbindliche Übung |

- 10. Das Element erstsprachenunterricht_erfolg ist ein Kind-Element von „schulerfolg“, muss für jede Erstsprache, in der die Schülerin oder der Schüler im abgelaufenen Schuljahr bzw. Semester in Form des „muttersprachlichen Unterrichts“ unterrichtet wurde, einmal vorhanden sein und weist folgende Attribute auf:

| Attribut | Wert |

| fach | mit der Angabe des Faches (Gegenstands) gemäß dem von der Bundesministerin oder vom Bundesminister für Bildung, Wissenschaft und Forschung zur Verfügung gestellten Sprachenverzeichnis |

| gegenstandsart | mit der Angabe der Art des Gegenstands, in folgender Differenzierung: |

| „fk“ | für Freigegenstand in Kursform; Eingabe nur ab 5. Schulstufe möglich |

| „fi“ | für Freigegenstand in integrativer Form; Eingabe nur ab 5. Schulstufe möglich |

| „uk“ | für unverbindliche Übung in Kursform |

| „ui“ | für unverbindliche Übung in integrativer Form |

| wochenstunden | mit der Angabe der Wochenstunden dieses Gegenstands laut Stundentafel |

- 11. Das Element leistungsbeurteilung ist ein Kind-Element von „schulerfolg“, muss für die Pflichtgegenstände Deutsch, (Angewandte) Mathematik, Englisch, Französisch, Italienisch, Spanisch, in der die Schülerin oder der Schüler im abgelaufenen Schuljahr bzw. Semester unterrichtet wurde, einmal vorhanden sein und weist folgende Attribute auf:

| Attribut | Wert |

| fach | mit der Angabe des Faches (Gegenstands), in folgender Differenzierung: |

| „d“ | für den Pflichtgegenstand Deutsch |

| „e“ | für den Pflichtgegenstand Englisch |

| „f“ | für den Pflichtgegenstand Französisch |

| „s“ | für den Pflichtgegenstand Spanisch |

| „i“ | für den Pflichtgegenstand Italienisch |

| „m“ | für den Pflichtgegenstand (Angewandte) Mathematik |

| beurteilung | mit der Angabe der Beurteilungsstufen (nach allfälligen Nachtrags-, Wiederholungs- und Semesterprüfungen), mit der Angabe „nicht beurteilt“ bei vorgetäuschten Leistungen, mit der Angabe, ob die Feststellungsprüfung gestundet wurde, bzw. mit der Angabe „ohne Beurteilung“, wenn eine alternative Leistungsbeurteilung, keine Beurteilung bei außerordentlichen Schülerinnen und Schülern oder keine Beurteilung bei Sonderschülerinnen und –schülern erfolgte, in folgender Differenzierung: |

| „1“ | Sehr gut |

| „2“ | Gut |

| „3“ | Befriedigend |

| „4“ | Genügend |

| „5“ | Nicht genügend |

| „n“ | Nicht beurteilt |

| „g“ | Gestundet |

| „o“ | Ohne Beurteilung |

- 12. Das Element abschlussdetails ist ein Kind-Element von „ausbildung“, muss dann genau einmal vorhanden sein, wenn diese Ausbildung mit einer abschließenden Prüfung beendet wurde bzw. werden sollte (dh. der Wert des Attributes „stand“ in Z 5 lautet „aa“, „ab“, „ac“, „ad“, „ae“, „ar“ oder „as“ bzw. „ba“, „kl“ oder „kw“) – bei Teilprüfungen nur dann, wenn es sich um die letzte(n) Teilprüfung(en) handelt – und weist folgende Attribute auf:

| Attribut | Wert |

| schuljahr | mit der Angabe des Schuljahres der Abschlussklasse |

| semester | bei nicht ganzjähriger Ausbildungsorganisation mit den Ausprägungen |

| „w“ | für die Meldung zum Wintersemester |

| „s“ | für die Meldung zum Sommersemester |

| „l“ | für die Meldung zu einem unterjährigen Lehrgang, |

| sonst „g“ für ganzjährige Ausbildungsorganisation |

| termin | mit dem Datum des Prüfungszeugnisses (bzw. der letzten Prüfung, wenn kein Zeugnis ausgestellt wurde) |

| extern | mit der Angabe, ob es sich bei der Prüfungskandidatin oder beim Prüfungskandidaten um eine Externistin bzw. einen Externisten „e“ oder eine (ehemalige) Schülerin oder einen (ehemaligen) Schüler der eigenen Schule „s“ handelt |

| zulassung | mit der Angabe über die Art der Zulassung zu diesem Prüfungstermin in den folgenden Ausprägungen: |

| „0“ | für erstmalige Zulassung zur Hauptprüfung (bzw. Fortsetzung dieser Prüfung nach gerechtfertigter Verhinderung) |

| „1“ | für 1. Wiederholung von (nicht bestandenen) Teilprüfungen |

| „2“ | für 2. Wiederholung von (nicht bestandenen) Teilprüfungen |

| „3“ | für 3. Wiederholung von (nicht bestandenen) Teilprüfungen |

| Im Falle der Wiederholung von Teilprüfungen ist für dieses Merkmal jene Prüfung relevant, die am häufigsten wiederholt werden musste |

| ergebnis | mit der Angabe über die Gesamtbeurteilung dieser abschließenden Prüfung in den folgenden Ausprägungen: |

| „a“ | mit ausgezeichnetem Erfolg bestanden |

| „b“ | bestanden |

| „d“ | nicht bestanden mit negativer Beurteilung bzw. Nichtbeurteilung in drei Prüfungsgebieten |

| „e“ | nicht bestanden mit negativer Beurteilung bzw. Nichtbeurteilung in einem Prüfungsgebiet |

| „g“ | mit gutem Erfolg bestanden |

| „l“ | letztmalige Wiederholung von Teilprüfungen nicht bestanden, dh. ohne Berechtigung zu weiteren Wiederholungen |

| „n“ | Nichtbeurteilung der Prüfungsgebiete wegen Verhinderung |

| „t“ | Terminverlust (nicht gerechtfertigtes Fernbleiben von der Wiederholung einer Teilprüfung) |

| „v“ | nicht bestanden mit negativer Beurteilung bzw. Nichtbeurteilung in vier oder mehr Prüfungsgebieten |

| „z“ | nicht bestanden mit negativer Beurteilung bzw. Nichtbeurteilung in zwei Prüfungsgebieten |

- 13. Das Element externist ist ein Kind-Element von „ausbildung“, muss genau einmal vorhanden sein, wenn es sich beim „schueler“ um einen Kandidaten für eine Externistenprüfung handelt, der mit dieser Prüfung die Ausbildung noch nicht mit einer abschließenden Prüfung erfolgreich abgeschlossen hat (dh. der Wert des Attributes „stand“ in Z 5 beginnt mit „e“) und weist folgende Attribute auf:

| Attribut | Wert |

| termin | mit dem Datum des Prüfungszeugnisses |

| schulstufe | mit der Angabe der Schulstufe, über die die Externistenprüfung abgelegt wurde (der Wertevorrat pro Lehrplan ist in der von der Bundesministerin oder vom Bundesminister für Bildung, Wissenschaft und Forschung zur Verfügung gestellten Schulformendatei definiert) |

| sfkz | mit der Schulformkennzahl für die Ausbildung (Lehrplan), über die die Externistenprüfung abgelegt wurde (gemäß der von der Bundesministerin oder vom Bundesminister für Bildung, Wissenschaft und Forschung zur Verfügung gestellten Schulformendatei) |

| art | mit der Angabe zur Art der Externistenprüfung, die abgelegt wurde, in folgenden Ausprägungen: |

| „a“ | Prüfung gemäß § 13 Abs. 3 SchPflG (zureichender Erfolg eines Unterrichts an einer Schule im Ausland) |

| „b“ | Prüfung gemäß § 22 Abs. 4 SchPflG (zureichender Erfolg eines Unterrichts an einer Berufsschule ohne Öffentlichkeitsrecht) |

| „g“ | Prüfung gemäß § 11 Abs. 4 SchPflG (zureichender Erfolg eines gleichwertigen Unterrichts) |

| „k“ | über eine Schulstufe |

| „s“ | Prüfung über eine Schulart (ohne abschließende Prüfung) |

| „u“ | über den Lehrstoff einzelner Unterrichtsgegenstände |

| erfolg | mit der Angabe über das Ergebnis dieser Prüfung in folgender Ausprägung: |

| „a“ | für Beurteilung mit ausgezeichnetem Erfolg |

| „g“ | für Beurteilung mit gutem Erfolg |

| „e“ | für erfolgreich bestanden |

| „n“ | für nicht bestanden (negative Beurteilung) |

| „o“ | ohne Beurteilung (zB wenn die Prüfung noch nicht abgeschlossen wurde uä.) |
