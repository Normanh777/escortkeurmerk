# Stadspagina's. Elke regel onder "regels" is nagezocht in een officiële bron (zie "bronnen").
# Nagezocht op 25 november 2026.

STEDEN = {
"/amsterdam/": dict(
  naam="Amsterdam", gemeente="Amsterdam", provincie="Noord-Holland",
  bureaus=["Pretty Women Escort", "Erotic Massage Amsterdam", "Desire Escorts"],
  kern="In Amsterdam heeft een escortbedrijf een vergunning van de burgemeester nodig. Drie bureaus met het Escort Keurmerk werken vanuit Amsterdam.",
  regels=[
    "Volgens de Amsterdamse APV is het verboden om zonder vergunning van de burgemeester een escortbedrijf te exploiteren.",
    "Bij de aanvraag levert het bureau naast het aanvraagformulier een bedrijfsplan in.",
    "Sinds juni 2026 werkt de gemeente met de Handhavingsstrategie vergund en onvergund sekswerk. Daarin staat hoe wordt opgetreden tegen bureaus zonder vergunning en tegen bureaus die zich niet aan hun vergunning houden.",
    "Straatprostitutie is in Amsterdam verboden.",
  ],
  duiding="Amsterdam treedt actief op tegen bureaus zonder vergunning, ook als het bureau alleen via een website werkt en de escorts in Amsterdam afspreken. Een bureau dat open is over zijn vergunning geeft je dus meer zekerheid.",
  bronnen=[("Handhavingsstrategie vergund en onvergund sekswerk, gemeente Amsterdam", "https://lokaleregelgeving.overheid.nl/CVDR763075/1"),
           ("Raad van State, uitspraak 201904174/1/A3 over een escortbureau zonder vergunning", "https://www.raadvanstate.nl/uitspraken/@121006/201904174-1-a3/")],
  vragen=[
    ("Heeft een escortbureau in Amsterdam een vergunning nodig?", "Ja. De Amsterdamse APV verbiedt het exploiteren van een escortbedrijf zonder vergunning van de burgemeester."),
    ("Welke bureaus met het Escort Keurmerk werken in Amsterdam?", "Pretty Women Escort, Erotic Massage Amsterdam en Desire Escorts."),
    ("Komt een escort in Amsterdam ook naar een hotel?", "Escort is per definitie een dienst op locatie: bij je thuis of in je hotel. Bespreek het adres en het bedrag vooraf met het bureau."),
  ]),

"/Haarlem/": dict(
  naam="Haarlem", gemeente="Haarlem", provincie="Noord-Holland", bureaus=[],
  kern="In Haarlem is voor een seksbedrijf, waaronder een escortbedrijf, een vergunning van de gemeente nodig. Die vergunning geldt in de regel vijf jaar.",
  regels=[
    "De gemeenteraad heeft in november 2019 het prostitutiehoofdstuk van de Haarlemse APV vernieuwd. Sindsdien is het verboden om zonder vergunning een seksbedrijf uit te oefenen of te wijzigen.",
    "De vergunning wordt verleend voor vijf jaar, tenzij in de vergunning iets anders staat, en staat op naam van de exploitant.",
    "De GGD houdt toezicht op de hygiëne in de branche en verzorgt soa-preventie.",
  ],
  duiding="Omdat de vergunning op naam van de exploitant staat, kun je een bureau altijd vragen op wiens naam en in welke gemeente de vergunning is verleend.",
  bronnen=[("Wijziging prostitutiehoofdstuk APV, Gemeenteblad Haarlem 2019 nr. 289277", "https://zoek.officielebekendmakingen.nl/gmb-2019-289277.pdf"),
           ("Algemene plaatselijke verordening gemeente Haarlem", "https://lokaleregelgeving.overheid.nl/CVDR281055")],
  vragen=[
    ("Heeft een escortbureau in Haarlem een vergunning nodig?", "Ja. De Haarlemse APV verbiedt het uitoefenen van een seksbedrijf zonder vergunning, en een escortbedrijf valt daaronder."),
    ("Hoe lang is een vergunning in Haarlem geldig?", "In de regel vijf jaar, tenzij in de vergunning een andere termijn staat."),
  ]),

"/zaanstad/": dict(
  naam="Zaanstad", gemeente="Zaanstad", provincie="Noord-Holland", bureaus=[],
  kern="Zaanstad verleent in totaal maximaal vijf vergunningen voor seksbedrijven, waarvan één voor een escortbedrijf. Het is daardoor een schaarse vergunning.",
  regels=[
    "De Nota prostitutie en seksbranche gemeente Zaanstad geldt sinds 1 augustus 2021.",
    "Er worden maximaal vijf vergunningen verleend: één voor een escortbedrijf, twee voor een prostitutiebedrijf en twee voor een overig seksbedrijf.",
    "Komt er een vergunning vrij, dan volgt een aanvraag- en selectieprocedure. Belangstellenden melden zich met een registratieformulier voor de loting.",
    "Een Bibob-toets, een onderzoek naar de integriteit van de aanvrager, is onderdeel van de vergunningverlening.",
  ],
  duiding="In Zaanstad kan maar één escortbedrijf gevestigd zijn. Een bureau dat in Zaandam en omgeving afspraken maakt, kan dus ook in een andere gemeente gevestigd zijn en daar zijn vergunning hebben.",
  bronnen=[("Nota prostitutie en seksbranche gemeente Zaanstad 2021", "https://lokaleregelgeving.overheid.nl/CVDR660414"),
           ("Aanvraag- en selectieprocedure exploitatievergunning seksbedrijf 2022, gemeente Zaanstad", "https://lokaleregelgeving.overheid.nl/CVDR679259/1")],
  vragen=[
    ("Hoeveel escortbedrijven mogen er in Zaanstad gevestigd zijn?", "Eén. De gemeente verleent maximaal één vergunning voor een escortbedrijf."),
    ("Kan ik in Zaandam een escort boeken bij een bureau uit een andere gemeente?", "Vraag het bureau waar het gevestigd is en in welke gemeente de vergunning is verleend. Een bureau met vergunning is daar open over."),
  ]),

"/alkmaar/": dict(
  naam="Alkmaar", gemeente="Alkmaar", provincie="Noord-Holland", bureaus=[],
  kern="Alkmaar heeft in 2020 zijn prostitutiebeleid vernieuwd. Een escortbedrijf heeft een vergunning en een bedrijfsplan nodig.",
  regels=[
    "Het huidige prostitutiebeleid van Alkmaar geldt sinds 27 februari 2020. De gemeente liep daarmee vooruit op de landelijke Wet regulering sekswerk.",
    "Een escortbedrijf moet een bedrijfsplan hebben, waarin onder meer de maatregelen voor hygiëne staan.",
    "De exploitant doet altijd zaken met de sekswerker zelf en nooit met iemand die namens haar optreedt.",
    "Raamprostitutie is alleen toegestaan aan de Achterdam, voor ten hoogste 69 werkruimten.",
  ],
  duiding="De Alkmaarse regels leggen de verantwoordelijkheid voor goede werkomstandigheden nadrukkelijk bij de exploitant. Dat sluit aan bij waar het keurmerk voor staat: escorts die zelf hun afspraken maken en zelf hun geld ontvangen.",
  bronnen=[("Prostitutiebeleid gemeente Alkmaar, geldend vanaf 27 februari 2020", "https://lokaleregelgeving.overheid.nl/CVDR637627"),
           ("Nadere regels prostitutie, Gemeenteblad Alkmaar 2022 nr. 540753", "https://zoek.officielebekendmakingen.nl/gmb-2022-540753.pdf")],
  vragen=[
    ("Waar let de gemeente Alkmaar op bij een escortbedrijf?", "Onder meer op het bedrijfsplan, met daarin de maatregelen voor hygiëne."),
    ("Is de Achterdam hetzelfde als escort?", "Nee. De Achterdam is de straat voor raamprostitutie. Bij escort komt de escort naar jou toe, thuis of in een hotel."),
  ]),

"/haarlemmermeer/": dict(
  naam="Haarlemmermeer", gemeente="Haarlemmermeer", provincie="Noord-Holland", bureaus=[],
  kern="Haarlemmermeer, de gemeente van Hoofddorp en Schiphol, voert een restrictief beleid met een maximum aan vergunningen voor seksbedrijven.",
  regels=[
    "Sinds 6 februari 2024 geldt het Aanwijsbesluit seksbedrijven Haarlemmermeer 2024.",
    "De gemeente noemt haar beleid zelf restrictief. De APV kent al jaren een maximumstelsel.",
    "Voor raamprostitutie wordt geen vergunning verleend. Voor ten hoogste één seksinrichting van een prostitutiebedrijf wordt een vergunning verleend.",
    "Het college kan ook een maximum stellen aan het aantal vergunningen voor escortbedrijven.",
  ],
  duiding="Schiphol en de hotels eromheen liggen in Haarlemmermeer. Een bureau dat afspraken rond de luchthaven maakt, kan ook in een andere gemeente gevestigd zijn. Vraag het bureau waar de vergunning is verleend.",
  bronnen=[("Aanwijsbesluit seksbedrijven Haarlemmermeer 2024", "https://lokaleregelgeving.overheid.nl/CVDR714894/"),
           ("Wijziging Algemene Plaatselijke Verordening 2021, Gemeenteblad Haarlemmermeer 2024 nr. 53452", "https://zoek.officielebekendmakingen.nl/gmb-2024-53452.pdf")],
  vragen=[
    ("Valt Schiphol onder de regels van Haarlemmermeer?", "Ja. Schiphol ligt in de gemeente Haarlemmermeer."),
    ("Staat Haarlemmermeer raamprostitutie toe?", "Nee. Voor raamprostitutie verleent de gemeente geen vergunning."),
  ]),

"/rotterdam/": dict(
  naam="Rotterdam", gemeente="Rotterdam", provincie="Zuid-Holland", bureaus=["Escorts in Rotterdam"],
  kern="In Rotterdam verleent de burgemeester de vergunning voor een escortbedrijf. Verleende vergunningen worden gepubliceerd in het Gemeenteblad.",
  regels=[
    "De Rotterdamse APV verbiedt het uitoefenen van een seksbedrijf zonder vergunning.",
    "De burgemeester verleent de vergunning. Het besluit wordt bekendgemaakt in het Gemeenteblad, met het adres van het bedrijf en de ingangsdatum.",
    "Met een escortvergunning mag het sekswerk niet plaatsvinden op het adres waar het bedrijf gevestigd is. Daarvoor geldt een andere, zwaardere vergunning.",
    "Bij de vergunning hoort een bedrijfsplan met de maatregelen die het bureau neemt.",
  ],
  duiding="Omdat Rotterdam verleende vergunningen publiceert, kun je zelf nagaan of een bureau een vergunning heeft: zoek op officielebekendmakingen.nl op de naam of het adres van het bureau.",
  bronnen=[("Verleende vergunning escortbedrijf, Gemeenteblad Rotterdam 2025 nr. 380142", "https://zoek.officielebekendmakingen.nl/gmb-2025-380142.pdf"),
           ("Raad van State, uitspraak 202204437/1/A3 over de APV Rotterdam 2012", "https://www.raadvanstate.nl/@149150/202204437-1-a3/")],
  vragen=[
    ("Hoe controleer ik of een Rotterdams escortbureau een vergunning heeft?", "Rotterdam publiceert verleende vergunningen in het Gemeenteblad. Je vindt ze op officielebekendmakingen.nl."),
    ("Welk bureau met het Escort Keurmerk werkt in Rotterdam?", "Escorts in Rotterdam."),
    ("Mag een escortbureau in Rotterdam klanten op het eigen adres ontvangen?", "Nee, niet met een escortvergunning. Voor ontvangst op locatie geldt een andere, zwaardere vergunning."),
  ]),

"/den-haag/": dict(
  naam="Den Haag", gemeente="Den Haag", provincie="Zuid-Holland", bureaus=[],
  kern="Den Haag heeft sinds 28 februari 2026 een nieuwe Nota Sekswerk. Een seksbedrijf, waaronder een escortbedrijf, heeft volgens de Haagse APV een vergunning nodig.",
  regels=[
    "De Nota Sekswerk Den Haag geldt sinds 28 februari 2026 en volgt de Prostitutienota 2020-2022 op. De nota wordt elke twee jaar geëvalueerd.",
    "De ambitie van de gemeente is dat sekswerkers veilig, gezond en zonder stigma kunnen werken.",
    "In de Haagse APV is een escortbedrijf een prostitutiebedrijf dat bemiddelt tussen sekswerkers en klanten. Sekswerk waarvoor de gemeente een vergunning heeft afgegeven, heet vergund sekswerk.",
    "Het aantal seksinrichtingen en escortbedrijven is in Den Haag per locatie vastgelegd.",
    "De Raad van State oordeelde op 22 april 2026 dat websites waarop sekswerkers adverteren zelf geen seksbedrijf zijn in de zin van de Haagse APV.",
  ],
  duiding="Die uitspraak is belangrijk voor klanten: een advertentiesite hoeft dus geen vergunning te hebben en zegt niets over de aanbieder erachter. Kijk daarom naar het bureau zelf.",
  bronnen=[("Nota Sekswerk Den Haag, geldend vanaf 28 februari 2026", "https://lokaleregelgeving.overheid.nl/CVDR757798/1"),
           ("Gemeente Den Haag, exploitatievergunning seksbedrijf aanvragen", "https://www.denhaag.nl/nl/vergunningen-en-ontheffingen/vergunningen-voor-ondernemers/exploitatievergunning-seksbedrijf-aanvragen.htm"),
           ("Raad van State, uitspraak 202501806/1/A2 van 22 april 2026", "https://www.raadvanstate.nl/uitspraken/@157596/202501806-1-a2")],
  vragen=[
    ("Heeft een escortbureau in Den Haag een vergunning nodig?", "Ja. Volgens de Haagse APV moet een seksbedrijf een vergunning hebben, en een escortbedrijf is daar een vorm van."),
    ("Zegt een advertentie op een sekswebsite iets over de vergunning?", "Nee. De Raad van State oordeelde in april 2026 dat zulke websites zelf geen seksbedrijf zijn. Controleer dus het bureau zelf."),
  ]),
}

# ---------- Batch 2: Utrecht en Gelderland (nagezocht op 25 november 2026) ----------
STEDEN.update({
"/utrecht/": dict(
  naam="Utrecht", gemeente="Utrecht", provincie="Utrecht", bureaus=[],
  kern="Utrecht heeft zijn sekswerkbeleid gemoderniseerd. Een escortbedrijf heeft een vergunning nodig en moet aan een vast adres gebonden zijn.",
  regels=[
    "De Utrechtse APV verbiedt het exploiteren van een seksbedrijf of escortbedrijf zonder vergunning. Hoofdstuk 3 van de APV is herzien; het besluit is in maart 2025 gepubliceerd.",
    "De gemeente verleent alleen een vergunning aan een escortbedrijf dat naar haar oordeel voldoende aan een vast adres is gebonden.",
    "Bij de aanvraag hoort een bedrijfsplan waarin het bedrijfsbeleid is beschreven.",
    "Sinds 15 april 2025 geldt de Beleidsregel Handhavingsstrategie Sekswerk. Hulpverleningsorganisatie Belle gaat mee bij controles en contactmomenten met sekswerkers.",
    "De voormalige tippelzone aan de Europalaan is op 1 juli 2021 gesloten.",
  ],
  duiding="Door de eis van een vast adres kun je een Utrechts escortbureau altijd vragen waar het gevestigd is. Een bureau dat alleen een mobiel nummer noemt en geen vestigingsplaats wil geven, voldoet daar niet aan.",
  bronnen=[("Beleidsregel Handhavingsstrategie Sekswerk gemeente Utrecht", "https://lokaleregelgeving.overheid.nl/CVDR738007"),
           ("Wijziging APV Utrecht 2010, hoofdstuk 3, Gemeenteblad 2025 nr. 96361", "https://zoek.officielebekendmakingen.nl/gmb-2025-96361.pdf"),
           ("Gemeente Utrecht, sekswerk", "https://www.utrecht.nl/ondernemen/sekswerk")],
  vragen=[
    ("Heeft een escortbureau in Utrecht een vergunning nodig?", "Ja. De Utrechtse APV verbiedt het exploiteren van een escortbedrijf zonder vergunning."),
    ("Waarom moet een Utrechts escortbureau een vast adres hebben?", "De gemeente verleent alleen een vergunning aan een escortbedrijf dat voldoende aan een vast adres is gebonden. Zo blijft het bureau aanspreekbaar en controleerbaar."),
  ]),

"/Amersfoort/": dict(
  naam="Amersfoort", gemeente="Amersfoort", provincie="Utrecht", bureaus=[],
  kern="In Amersfoort is een vergunning verplicht voor een escortbedrijf. De APV noemt geen maximum aantal vergunningen.",
  regels=[
    "Artikel 3:4 van de APV Amersfoort verbiedt het exploiteren of wijzigen van een seksinrichting of escortbedrijf zonder vergunning.",
    "De exploitant en de beheerder moeten ten minste 21 jaar oud zijn en mogen niet van slecht levensgedrag zijn.",
    "De gemeente beslist binnen twaalf weken op een aanvraag. Die termijn kan één keer met ten hoogste twaalf weken worden verlengd.",
    "De vergunning vervalt zodra de exploitant de exploitatie feitelijk heeft beëindigd.",
    "Straatprostitutie is verboden.",
  ],
  duiding="Anders dan in veel andere gemeenten staat in de Amersfoortse APV geen plafond voor het aantal vergunningen. Een bureau kan er dus een vergunning aanvragen als het aan de eisen voldoet.",
  bronnen=[("Algemene Plaatselijke Verordening Amersfoort, geldend vanaf 15 juli 2025", "https://lokaleregelgeving.overheid.nl/CVDR726883/")],
  vragen=[
    ("Heeft een escortbureau in Amersfoort een vergunning nodig?", "Ja. Artikel 3:4 van de APV Amersfoort verbiedt het exploiteren van een escortbedrijf zonder vergunning."),
    ("Geldt er in Amersfoort een maximum aantal escortbedrijven?", "Nee. Hoofdstuk 3 van de APV noemt geen maximum aantal vergunningen."),
  ]),

"/Nieuwegein/": dict(
  naam="Nieuwegein", gemeente="Nieuwegein", provincie="Utrecht", bureaus=[],
  kern="Nieuwegein heeft sinds april 2024 een eigen Verordening regulering sekswerk. Er worden ten hoogste zeven vergunningen voor seksbedrijven verleend.",
  regels=[
    "De Verordening regulering sekswerk Nieuwegein 2024 geldt sinds 10 april 2024. Een seksbedrijf uitoefenen zonder vergunning is verboden.",
    "Er worden ten hoogste zeven vergunningen verleend. Eén seksbedrijf is aan een locatie gebonden, de andere zes niet.",
    "Het exploiteren van een prostitutiehotel is verboden.",
    "De burgemeester maakt aanvragen en besluiten bekend in het Gemeenteblad. In juni 2025 is zo een bestaande vergunning voor een seksinrichting en escortbedrijf met vijf jaar verlengd.",
    "Nieuwegein voert het sekswerkbeleid samen met de andere Lekstroomgemeenten Houten, IJsselstein en Lopik.",
  ],
  duiding="De zes vergunningen die niet aan een locatie gebonden zijn, passen bij escort: de escort komt naar de klant toe. Omdat aanvragen en besluiten worden gepubliceerd, kun je op officielebekendmakingen.nl nagaan of een bureau een vergunning heeft.",
  bronnen=[("Verordening regulering sekswerk Nieuwegein 2024", "https://lokaleregelgeving.overheid.nl/CVDR718136"),
           ("Beleidsregel Sekswerk Lekstroom 2022", "https://lokaleregelgeving.overheid.nl/CVDR685093/1"),
           ("Verlenging exploitatievergunning, Gemeenteblad Nieuwegein 2025 nr. 250365", "https://zoek.officielebekendmakingen.nl/gmb-2025-250365.pdf")],
  vragen=[
    ("Hoeveel vergunningen voor seksbedrijven verleent Nieuwegein?", "Ten hoogste zeven: één voor een seksbedrijf dat aan een locatie gebonden is en zes voor seksbedrijven die dat niet zijn."),
    ("Hoe zie ik of een bureau in Nieuwegein een vergunning heeft?", "De burgemeester maakt aanvragen en besluiten bekend in het Gemeenteblad. Je vindt ze op officielebekendmakingen.nl."),
  ]),

"/Zeist/": dict(
  naam="Zeist", gemeente="Zeist", provincie="Utrecht", bureaus=[],
  kern="In Zeist is een exploitatievergunning nodig voor een seksinrichting of escortbedrijf. Bij de aanvraag kan de gemeente een Bibob-onderzoek doen.",
  regels=[
    "De exploitatievergunning voor een seksinrichting of escortbedrijf is geregeld in artikel 3:4 van de APV Zeist.",
    "Deze vergunning valt onder de Beleidsregel voor de Wet Bibob gemeente Zeist uit 2025. De gemeente kan dus onderzoeken of de aanvrager integer is.",
    "Het doel van de Wet Bibob is voorkomen dat de gemeente ongewild criminele activiteiten faciliteert.",
  ],
  duiding="Een bureau met een Zeister vergunning is door de gemeente beoordeeld. Vraag een bureau gerust in welke gemeente de vergunning is verleend.",
  bronnen=[("Beleidsregel voor de Wet Bibob gemeente Zeist, Gemeenteblad 2025 nr. 310979", "https://zoek.officielebekendmakingen.nl/gmb-2025-310979.pdf")],
  vragen=[
    ("Heeft een escortbureau in Zeist een vergunning nodig?", "Ja. De APV Zeist kent in artikel 3:4 een exploitatievergunning voor een seksinrichting of escortbedrijf."),
    ("Wat is een Bibob-onderzoek?", "Een onderzoek naar de integriteit van de aanvrager van een vergunning. De gemeente wil daarmee voorkomen dat zij ongewild criminele activiteiten faciliteert."),
  ]),

"/arnhem/": dict(
  naam="Arnhem", gemeente="Arnhem", provincie="Gelderland", bureaus=[],
  kern="Arnhem noemt sekswerk een legaal en normaal beroep en heeft in 2024 een nieuwe beleidsregel voor de vergunde en onvergunde seksbranche vastgesteld.",
  regels=[
    "De Beleidsregel (on)vergunde seksbranche met handhavingsmatrix 2024 is in augustus 2024 gepubliceerd.",
    "Arnhem deelt de branche in naar locatie. Een escortbedrijf geldt als niet locatiegebonden.",
    "De regels voor de seksbranche staan in hoofdstuk 3 van de APV voor Arnhem.",
    "Straatprostitutie is in Arnhem niet toegestaan.",
    "De burgemeester maakt verleende vergunningen bekend. In maart 2024 is zo een exploitatievergunning voor een escortbedrijf gepubliceerd.",
    "De gemeente werkt samen met onder meer de GGD en gespecialiseerde hulpverleners.",
  ],
  duiding="Arnhem richt de handhaving vooral op mensen die onvergund sekswerk mogelijk maken. Voor jou als klant is het daarom het veiligst om bij een bureau met vergunning te boeken.",
  bronnen=[("Beleidsregel (on)vergunde seksbranche met handhavingsmatrix 2024, gemeente Arnhem", "https://lokaleregelgeving.overheid.nl/CVDR723574"),
           ("Besluit exploitatievergunning escortbedrijf, Gemeenteblad Arnhem 2024 nr. 114894", "https://zoek.officielebekendmakingen.nl/gmb-2024-114894.pdf")],
  vragen=[
    ("Is sekswerk in Arnhem toegestaan?", "Ja, onder voorwaarden. De gemeente noemt sekswerk een legaal en normaal beroep en regelt de branche in hoofdstuk 3 van de APV."),
    ("Is er in Arnhem nog raam- of straatprostitutie?", "Nee. De gemeenteraad besloot in 1997 de raamprostitutie in het Spijkerkwartier te beëindigen, en straatprostitutie is niet toegestaan."),
  ]),

"/Nijmegen/": dict(
  naam="Nijmegen", gemeente="Nijmegen", provincie="Gelderland", bureaus=[],
  kern="Nijmegen heeft het aantal vergunningen voor escortbedrijven gemaximeerd op vier.",
  regels=[
    "Het college van burgemeester en wethouders besloot op 20 december 2016 dat er maximaal vier vergunningen voor escortbedrijven worden verleend.",
    "In datzelfde besluit is het aantal vergunningen voor seksinrichtingen in vaar- of voertuigen op nul gesteld.",
    "Sinds 2017 werkt de gemeente met een Handhavingsarrangement seksbranche.",
  ],
  duiding="Vier vergunningen is weinig voor een stad van deze omvang. Een bureau dat in Nijmegen afspraken maakt, kan ook in een andere gemeente gevestigd zijn. Vraag het bureau waar de vergunning is verleend.",
  bronnen=[("Besluit maximering vergunningen escortbedrijven, Gemeenteblad Nijmegen 2016 nr. 184043", "https://zoek.officielebekendmakingen.nl/gmb-2016-184043.pdf"),
           ("Handhavingsarrangement seksbranche, Gemeenteblad Nijmegen 2017 nr. 112076", "https://zoek.officielebekendmakingen.nl/gmb-2017-112076.pdf")],
  vragen=[
    ("Hoeveel escortbedrijven mogen er in Nijmegen een vergunning hebben?", "Maximaal vier, volgens het besluit van het college van 20 december 2016."),
  ]),

"/Apeldoorn/": dict(
  naam="Apeldoorn", gemeente="Apeldoorn", provincie="Gelderland", bureaus=[],
  kern="In Apeldoorn is een vergunning verplicht voor een seksinrichting of escortbedrijf. De gemeente treedt op tegen exploitatie zonder vergunning.",
  regels=[
    "Artikel 3:4 van de Apeldoornse APV verbiedt het exploiteren of wijzigen van een seksinrichting of escortbedrijf zonder vergunning.",
    "In november 2020 legde het college een last onder dwangsom op wegens exploitatie zonder vergunning. De zaak kwam tot bij de Raad van State.",
  ],
  duiding="De zaak laat zien dat Apeldoorn exploitatie zonder vergunning niet laat lopen. Een bureau met vergunning loopt dat risico niet, en jij als klant ook niet.",
  bronnen=[("Raad van State, uitspraak 202300536/1/A3", "https://www.raadvanstate.nl/@146063/202300536-1-a3/")],
  vragen=[
    ("Heeft een escortbureau in Apeldoorn een vergunning nodig?", "Ja. Artikel 3:4 van de APV verbiedt het exploiteren van een escortbedrijf zonder vergunning."),
  ]),

"/ede/": dict(
  naam="Ede", gemeente="Ede", provincie="Gelderland", bureaus=[],
  kern="In de gemeente Ede zijn escortbedrijven volgens de APV verboden. Een bureau kan er dus niet gevestigd zijn.",
  regels=[
    "Artikel 3:4a van de APV Ede 2022 bepaalt dat escortbedrijven in de gemeente Ede verboden zijn. Er is geen vergunning voor te krijgen.",
    "Voor een ander seksbedrijf is een vergunning verplicht. Die kan alleen in het gebied Ede-Stad, en de gemeente staat maximaal één seksbedrijf toe.",
    "Straatprostitutie is verboden.",
  ],
  duiding="Er bestaat geen escortbureau met een Edese vergunning. Wie in Ede een escort wil boeken, komt uit bij een bureau dat in een andere gemeente gevestigd is en daar zijn vergunning heeft. Vraag daar altijd naar.",
  bronnen=[("APV van de gemeente Ede 2022 in begrijpelijke taal", "https://www.ede.nl/fileadmin/ede.nl/Pdf-en/APV_Ede_2022_in_begrijpelijke_taal.pdf")],
  vragen=[
    ("Mag een escortbureau zich in Ede vestigen?", "Nee. Artikel 3:4a van de APV Ede 2022 bepaalt dat escortbedrijven in de gemeente verboden zijn."),
    ("Is straatprostitutie in Ede toegestaan?", "Nee. De APV verbiedt straatprostitutie."),
  ]),

"/Doetinchem/": dict(
  naam="Doetinchem", gemeente="Doetinchem", provincie="Gelderland", bureaus=[],
  kern="In Doetinchem is een vergunning nodig voor een seksinrichting of escortbedrijf. De gemeente publiceert verleende vergunningen.",
  regels=[
    "De vergunning voor een seksinrichting of escortbedrijf is geregeld in artikel 3:4 van de APV Doetinchem.",
    "In februari 2024 maakte de gemeente in het Gemeenteblad bekend dat een exploitatievergunning voor een escortbedrijf is verleend.",
    "Deze vergunning valt onder het Bibob-beleid van de gemeente, waarmee de integriteit van de aanvrager kan worden onderzocht.",
  ],
  duiding="Omdat Doetinchem verleende vergunningen publiceert, kun je op officielebekendmakingen.nl zelf nagaan of een bureau een vergunning heeft.",
  bronnen=[("Exploitatievergunning escortbedrijf, Gemeenteblad Doetinchem 2024 nr. 69779", "https://zoek.officielebekendmakingen.nl/gmb-2024-69779.pdf"),
           ("Beleidsregel Wet Bibob gemeente Doetinchem", "https://lokaleregelgeving.overheid.nl/CVDR739620/1")],
  vragen=[
    ("Heeft een escortbureau in Doetinchem een vergunning nodig?", "Ja. De APV Doetinchem regelt in artikel 3:4 de vergunning voor een seksinrichting of escortbedrijf."),
  ]),
})

# ---------- Batch 3: Noord-Brabant en Limburg (nagezocht op 25 november 2026) ----------
STEDEN.update({
"/tilburg/": dict(
  naam="Tilburg", gemeente="Tilburg", provincie="Noord-Brabant", bureaus=[],
  kern="Tilburg werkt sinds 1 januari 2020 met de Beleidsnota prostitutie en seksbranche. De gemeente geeft daarin ook individuele sekswerkers meer ruimte.",
  regels=[
    "De Beleidsnota prostitutie en seksbranche Gemeente Tilburg 2019 geldt sinds 1 januari 2020.",
    "In de nota staan de keuzes van de gemeente voor de vergunde en de onvergunde activiteiten in de seksbranche. Waar nodig zijn die verwerkt in de APV Tilburg.",
    "Tilburg hoort bij de gemeenten die hun beleid hebben gemoderniseerd en individuele sekswerkers ruimte geven om zelfstandig te werken.",
  ],
  duiding="Tilburg kijkt nadrukkelijk naar het verschil tussen vergund en onvergund aanbod. Vraag een bureau daarom altijd of het een vergunning heeft en in welke gemeente.",
  bronnen=[("Beleidsnota prostitutie en seksbranche Gemeente Tilburg 2019", "https://lokaleregelgeving.overheid.nl/CVDR632711"),
           ("Binnenlands Bestuur, Beroep met een stigma", "https://www.binnenlandsbestuur.nl/juridisch/verordening/beroep-met-een-stigma")],
  vragen=[
    ("Welk beleid geldt er in Tilburg voor de seksbranche?", "De Beleidsnota prostitutie en seksbranche Gemeente Tilburg 2019, die sinds 1 januari 2020 geldt."),
  ]),

"/Breda/": dict(
  naam="Breda", gemeente="Breda", provincie="Noord-Brabant", bureaus=[],
  kern="In Breda wordt de vergunning voor een escortbedrijf verleend voor drie jaar. De exploitant moet zijn registratie kunnen tonen aan politie en toezichthouder.",
  regels=[
    "De Bredase beleidsregels bij hoofdstuk 3 van de APV gelden sinds 13 maart 2006.",
    "Een vergunning voor een escortbedrijf wordt verleend voor een periode van drie jaar. Aan de vergunning zijn voorschriften verbonden.",
    "De exploitant en de beheerder van een seksinrichting of escortbedrijf moeten hun registratie ter inzage geven aan de politie of de toezichthouder.",
  ],
  duiding="Een Bredase vergunning loopt na drie jaar af en moet dan opnieuw worden verleend. Een bureau dat al langer bestaat, is dus meer dan eens beoordeeld.",
  bronnen=[("Beleidsregels artikelen 3.1.1 tot en met 3.4.2 APV Breda 2004", "https://lokaleregelgeving.overheid.nl/CVDR327473")],
  vragen=[
    ("Hoe lang is een escortvergunning in Breda geldig?", "Drie jaar, volgens de Bredase beleidsregels."),
  ]),

"/Maastricht/": dict(
  naam="Maastricht", gemeente="Maastricht", provincie="Limburg", bureaus=[],
  kern="Maastricht heeft sinds 1 januari 2024 een nieuwe APV, met nieuwe nadere regels voor seksinrichtingen en escortbedrijven.",
  regels=[
    "Op 1 januari 2024 is de nieuwe Algemene plaatselijke verordening Maastricht in werking getreden. De APV Maastricht 2006 is ingetrokken.",
    "Burgemeester en wethouders hebben in 2024 nadere regels vastgesteld bij artikel 3.3 van de APV. Die gelden voor seksinrichtingen en escortbedrijven.",
    "Volgens de Beleidsregel handhaving seksinrichtingenbeleid kan een inrichting die zonder de vereiste vergunning wordt geëxploiteerd voor onbepaalde tijd gesloten worden.",
    "Past de exploitatie wel binnen het beleid, dan krijgt de exploitant eerst de gelegenheid om een vergunning aan te vragen.",
  ],
  duiding="Maastricht heeft zijn regels recent vernieuwd. Een bureau dat zegt een Maastrichtse vergunning te hebben, valt dus onder de regels van 2024.",
  bronnen=[("Nadere regels ter uitvoering van artikel 3.3 APV Maastricht, Gemeenteblad 2024 nr. 158817", "https://zoek.officielebekendmakingen.nl/gmb-2024-158817.html"),
           ("Beleidsregel handhaving seksinrichtingenbeleid Maastricht", "https://lokaleregelgeving.overheid.nl/CVDR718162/1")],
  vragen=[
    ("Sinds wanneer gelden de huidige regels in Maastricht?", "De nieuwe APV Maastricht geldt sinds 1 januari 2024. De nadere regels voor seksinrichtingen en escortbedrijven zijn in 2024 vastgesteld."),
    ("Wat gebeurt er in Maastricht bij exploitatie zonder vergunning?", "De inrichting kan voor onbepaalde tijd gesloten worden. Past de exploitatie binnen het beleid, dan kan de exploitant eerst een vergunning aanvragen."),
  ]),

"/venlo/": dict(
  naam="Venlo", gemeente="Venlo", provincie="Limburg", bureaus=[],
  kern="Venlo kent nadere regels voor seksinrichtingen en escortbedrijven en heeft een maximum aantal van beide vastgesteld.",
  regels=[
    "De Nadere regels ter uitvoering van artikel 3:3 APV gelden sinds 10 november 2011, voor seksinrichtingen en escortbedrijven.",
    "De gemeenteraad heeft een maximum aantal seksinrichtingen en escortbedrijven vastgesteld. Dat besluit geldt sinds 8 december 2011.",
  ],
  duiding="Door het maximum is een Venlose vergunning niet vrij verkrijgbaar. Een bureau dat in Venlo afspraken maakt, kan ook in een andere gemeente gevestigd zijn.",
  bronnen=[("Nadere regels ter uitvoering van artikel 3:3 APV, gemeente Venlo", "https://lokaleregelgeving.overheid.nl/CVDR125954"),
           ("Maximum aantal seksinrichtingen en escortbedrijven Venlo 2012", "https://lokaleregelgeving.overheid.nl/CVDR125955")],
  vragen=[
    ("Geldt er in Venlo een maximum aantal escortbedrijven?", "Ja. De gemeenteraad heeft een maximum aantal seksinrichtingen en escortbedrijven vastgesteld."),
  ]),

"/Sittard-Geleen/": dict(
  naam="Sittard-Geleen", gemeente="Sittard-Geleen", provincie="Limburg", bureaus=[],
  kern="Sittard-Geleen heeft een eigen prostitutiebeleid, afgestemd met de andere gemeenten in de Westelijke Mijnstreek. Een escortbedrijf heeft er een vergunning nodig.",
  regels=[
    "Het Prostitutiebeleid gemeente Sittard-Geleen geldt sinds 18 april 2007.",
    "Het beleid is afgestemd met de andere gemeenten in de Westelijke Mijnstreek, zodat de regio één lijn volgt.",
    "De gemeente verleent vergunningen voor escortbedrijven en kan die ook intrekken. De rechtbank heeft de intrekking van een escortvergunning wegens een vermoeden van mensenhandel toelaatbaar geacht.",
  ],
  duiding="Die rechtszaak laat zien dat een vergunning geen formaliteit is: de gemeente kan haar intrekken als er twijfel is over de veiligheid van de mensen die er werken.",
  bronnen=[("Prostitutiebeleid gemeente Sittard-Geleen", "https://lokaleregelgeving.overheid.nl/CVDR64516")],
  vragen=[
    ("Kan de gemeente Sittard-Geleen een escortvergunning intrekken?", "Ja. De rechtbank heeft de intrekking van een escortvergunning wegens een vermoeden van mensenhandel toelaatbaar geacht."),
  ]),

"/Heerlen/": dict(
  naam="Heerlen", gemeente="Heerlen", provincie="Limburg", bureaus=[],
  kern="Heerlen heeft in oktober 2023 vastgelegd wat er gebeurt met een escortbedrijf zonder vergunning: eerst een dwangsom van € 2.000, daarna € 5.000.",
  regels=[
    "Het Sanctiebeleid Heerlen voor (illegale) seksinrichtingen, escortbedrijven en thuisprostitutie geldt sinds 13 oktober 2023.",
    "Een escortbedrijf zonder vergunning krijgt bij de eerste constatering een last onder dwangsom van € 2.000. Bij de tweede constatering is dat € 5.000.",
    "Een seksinrichting zonder vergunning wordt bij de eerste constatering drie maanden gesloten.",
    "De gemeente staat een maximum aantal bedrijven toe en kan bij een aanvraag een Bibob-onderzoek doen.",
  ],
  duiding="Heerlen noemt de bedragen openlijk. Voor een bureau zonder vergunning lopen de kosten snel op, wat de kans vergroot dat zo'n bureau plotseling verdwijnt. Bij een bureau met vergunning speelt dat niet.",
  bronnen=[("Sanctiebeleid Heerlen, (illegale) seksinrichtingen, escortbedrijven en thuisprostitutie", "https://lokaleregelgeving.overheid.nl/CVDR701738"),
           ("Gemeente Heerlen, vergunning seksbedrijf", "https://en.heerlen.nl/vergunning-seksbedrijf")],
  vragen=[
    ("Wat is de sanctie voor een escortbedrijf zonder vergunning in Heerlen?", "Een last onder dwangsom van € 2.000 bij de eerste constatering en € 5.000 bij de tweede."),
    ("Geldt er in Heerlen een maximum aantal seksbedrijven?", "Ja. De gemeente staat een maximum aantal bedrijven toe."),
  ]),

"/roermond/": dict(
  naam="Roermond", gemeente="Roermond", provincie="Limburg", bureaus=[],
  kern="Roermond heeft in 2025 een nieuwe Beleidsnota sekswerk vastgesteld en de APV daarop aangepast.",
  regels=[
    "De Beleidsnota sekswerk Roermond is in 2025 gepubliceerd.",
    "De gemeenteraad heeft de APV gewijzigd op voorstel van het college van 12 november 2025. Afdeling 2 van hoofdstuk 3 regelt de vergunning voor een seksbedrijf.",
    "Bij een aanvraag kijkt de gemeente onder meer of de exploitant in de vijf jaar ervoor een vergunning is geweigerd of een vergunning is kwijtgeraakt.",
  ],
  duiding="Roermond heeft de regels nog maar net vernieuwd. Kijk voor de laatste stand bij de gemeente zelf.",
  bronnen=[("Wijziging Algemene plaatselijke verordening gemeente Roermond, Gemeenteblad 2025 nr. 537012", "https://zoek.officielebekendmakingen.nl/gmb-2025-537012.pdf"),
           ("Beleidsnota sekswerk Roermond", "https://repository.officiele-overheidspublicaties.nl/externebijlagen/exb-2025-45048/currentItem")],
  vragen=[
    ("Heeft Roermond recent nieuw sekswerkbeleid?", "Ja. In 2025 is de Beleidsnota sekswerk Roermond gepubliceerd en is de APV aangepast."),
  ]),
})

# ---------- Batch 4: Eindhoven, Helmond en Friesland (nagezocht op 25 november 2026) ----------
STEDEN.update({
"/eindhoven/": dict(
  naam="Eindhoven", gemeente="Eindhoven", provincie="Noord-Brabant", bureaus=[],
  kern="Eindhoven kent een vergunningstelsel voor seksinrichtingen. Vergunningen aan het Baekelandplein worden sinds eind 2023 via een vaste procedure verdeeld en gelden vijf jaar.",
  regels=[
    "Artikel 3.2.1 van de APV Eindhoven regelt de exploitatievergunning voor een seksinrichting.",
    "De burgemeester heeft op 20 december 2023 de Beleidsregels verdeling exploitatievergunningen Baekelandplein vastgesteld. Belangstellenden melden zich met een registratieformulier voor de loting.",
    "Een exploitatievergunning voor een seksinrichting aan het Baekelandplein wordt verleend voor vijf jaar.",
    "Bij de aanvraag hoort een ingevuld Bibob-formulier, waarmee de gemeente de integriteit van de aanvrager kan toetsen.",
  ],
  duiding="Deze regels gaan over seksinrichtingen op een vaste plek. Een aparte, actuele regeling voor escortbedrijven hebben we voor Eindhoven niet gevonden. Vraag een bureau daarom in welke gemeente het zijn vergunning heeft.",
  bronnen=[("Beleidsregels verdeling exploitatievergunningen Baekelandplein 2023, Gemeenteblad Eindhoven 2024 nr. 15575", "https://zoek.officielebekendmakingen.nl/gmb-2024-15575.pdf")],
  vragen=[
    ("Hoe lang geldt een vergunning voor een seksinrichting aan het Baekelandplein?", "Vijf jaar, volgens de beleidsregels van de burgemeester van Eindhoven uit december 2023."),
  ]),

"/helmond/": dict(
  naam="Helmond", gemeente="Helmond", provincie="Noord-Brabant", bureaus=[],
  kern="In Helmond is een vergunning verplicht voor een seksinrichting of escortbedrijf. Voor escortbedrijven heeft de gemeente een eigen handhavingsprotocol.",
  regels=[
    "Hoofdstuk 3 van de APV Helmond 2008, over seksinrichtingen, escortbedrijven, sekswinkels en straatprostitutie, geldt sinds 1 januari 2008.",
    "De Nadere regels seksinrichtingen en escortbedrijven Helmond 2008 werken dat hoofdstuk uit.",
    "Het handhavingsprotocol voor escortbedrijven beschrijft stap voor stap wat er gebeurt bij exploitatie zonder vergunning, na een geweigerde vergunning of na een ingetrokken vergunning.",
    "Sinds 2018 geldt een Bibob-beleidsregel voor de horeca- en prostitutiebranche.",
  ],
  duiding="Helmond is een van de weinige gemeenten met een apart handhavingsprotocol voor escortbedrijven. De regels zelf zijn al langer van kracht.",
  bronnen=[("Beleidsregel handhavingsprotocol escortbedrijven Helmond 2008", "https://lokaleregelgeving.overheid.nl/CVDR60056"),
           ("Nadere regels seksinrichtingen en escortbedrijven Helmond 2008", "https://lokaleregelgeving.overheid.nl/CVDR60064"),
           ("Beleidsregel Wet Bibob voor horeca- en prostitutiebranche Helmond 2018", "https://zoek.officielebekendmakingen.nl/gmb-2018-246497.pdf")],
  vragen=[
    ("Heeft een escortbureau in Helmond een vergunning nodig?", "Ja. De APV Helmond 2008 stelt een vergunning verplicht, en de gemeente heeft een apart handhavingsprotocol voor escortbedrijven."),
  ]),

"/leeuwarden/": dict(
  naam="Leeuwarden", gemeente="Leeuwarden", provincie="Friesland", bureaus=[],
  kern="Leeuwarden heeft een eigen prostitutiebeleid met een aangewezen concentratiegebied voor seksinrichtingen en nadere regels voor de arbeidsomstandigheden.",
  regels=[
    "Burgemeester en wethouders hebben op 15 december 2015 een concentratiegebied aangewezen. Alleen daarbinnen kan een vergunning voor een seksinrichting worden verleend.",
    "Het college heeft nadere regels vastgesteld voor de arbeidsomstandigheden in prostitutiebedrijven, met eisen aan inrichting en gebruik.",
    "De gemeente heeft laten onderzoeken of een intakegesprek en een pasjessysteem voor sekswerkers ingevoerd kunnen worden.",
    "In de consultatie over de landelijke Wet regulering sekswerk noemde Leeuwarden het wetsvoorstel onvoldragen en voor verbetering vatbaar.",
  ],
  duiding="Het concentratiegebied geldt voor seksinrichtingen op een vaste plek. Bij escort komt de escort naar jou toe. Vraag het bureau waar het gevestigd is en waar de vergunning is verleend.",
  bronnen=[("Aanwijzingsbesluit concentratiegebied seksinrichtingen, Gemeenteblad Leeuwarden 2015 nr. 122868", "https://zoek.officielebekendmakingen.nl/gmb-2015-122868.pdf"),
           ("Prostitutiebeleid gemeente Leeuwarden", "https://lokaleregelgeving.overheid.nl/CVDR23040")],
  vragen=[
    ("Waar mogen seksinrichtingen zich in Leeuwarden vestigen?", "Alleen binnen het concentratiegebied dat burgemeester en wethouders in december 2015 hebben aangewezen."),
  ]),

"/Heerenveen/": dict(
  naam="Heerenveen", gemeente="Heerenveen", provincie="Friesland", bureaus=[],
  kern="In Heerenveen is een vergunning verplicht voor een seksinrichting of escortbedrijf. De gemeente zei eind 2025 zelf dat haar prostitutiebeleid niet meer actueel is.",
  regels=[
    "De APV Heerenveen verbiedt het exploiteren of wijzigen van een seksinrichting of escortbedrijf zonder vergunning.",
    "In de APV-wijziging van 2016 is de geldigheidsduur van de vergunning op drie jaar gesteld.",
    "Straatprostitutie is in de hele gemeente verboden.",
    "In een brief aan de gemeenteraad van 11 november 2025 staat dat Heerenveen geen actueel prostitutiebeleid heeft en dat er in heel Fryslân onvoldoende zicht is op de aard en omvang van prostitutie.",
    "Als Heerenveen meedoet aan de pilot Toezicht en Handhaving Prostitutie, wordt de APV op dit punt aangepast.",
  ],
  duiding="De regels in Heerenveen kunnen dus binnenkort veranderen. Kijk voor de laatste stand bij de gemeente.",
  bronnen=[("Wijziging Algemene Plaatselijke Verordening Heerenveen, Gemeenteblad 2016 nr. 3634", "https://zoek.officielebekendmakingen.nl/gmb-2016-3634.pdf"),
           ("Brief aan de gemeenteraad Heerenveen, 11 november 2025", "https://heerenveen.bestuurlijkeinformatie.nl/Document/View/b72052d7-03d3-494c-b6b7-55a30e328b78")],
  vragen=[
    ("Heeft een escortbureau in Heerenveen een vergunning nodig?", "Ja. De APV Heerenveen verbiedt het exploiteren van een escortbedrijf zonder vergunning."),
    ("Is het prostitutiebeleid van Heerenveen actueel?", "Nee. In november 2025 meldde het gemeentebestuur zelf dat er geen actueel prostitutiebeleid is."),
  ]),

"/Sneek/": dict(
  naam="Sneek", gemeente="Súdwest-Fryslân", provincie="Friesland", bureaus=[],
  kern="Sneek hoort bij de gemeente Súdwest-Fryslân. Daar geldt een vergunningplicht voor seksbedrijven en een maximum van twee.",
  regels=[
    "De APV van Súdwest-Fryslân verbiedt het uitoefenen van een seksbedrijf zonder vergunning. De burgemeester beslist binnen twaalf weken op een aanvraag.",
    "Het aantal vergunningen is gemaximeerd: in de hele gemeente mogen twee seksbedrijven gevestigd zijn.",
    "Komt er een vergunning vrij, dan maakt de gemeente dat bekend in het Gemeenteblad. In 2025 gebeurde dat twee keer. Belangstellenden kregen vier weken om een aanvraag in te dienen, waarna één kandidaat in aanmerking kwam.",
    "Een exploitant moet een bedrijfsplan indienen.",
  ],
  duiding="Met twee vergunningen voor de hele gemeente is de kans klein dat een bureau in Sneek zelf gevestigd is. Vraag het bureau waar de vergunning is verleend.",
  bronnen=[("Vrijgekomen vergunning seksinrichting, Gemeenteblad Súdwest-Fryslân 2025 nr. 409481", "https://zoek.officielebekendmakingen.nl/gmb-2025-409481.pdf"),
           ("Prostitutie- en horecabepalingen APV, Gemeenteblad Súdwest-Fryslân 2016 nr. 26091", "https://zoek.officielebekendmakingen.nl/gmb-2016-26091.pdf"),
           ("Algemene Plaatselijke Verordening 2021 gemeente Súdwest-Fryslân", "https://lokaleregelgeving.overheid.nl/CVDR619964/")],
  vragen=[
    ("Onder welke gemeente valt Sneek?", "Onder de gemeente Súdwest-Fryslân."),
    ("Hoeveel seksbedrijven mogen er in Súdwest-Fryslân zijn?", "Twee. Het aantal vergunningen is aan dat maximum gebonden."),
  ]),

"/Drachten": dict(
  naam="Drachten", gemeente="Smallingerland", provincie="Friesland", bureaus=[],
  kern="Drachten hoort bij de gemeente Smallingerland. Voor een seksinrichting of escortbedrijf is daar een exploitatievergunning nodig.",
  regels=[
    "De exploitatievergunning voor een seksinrichting of escortbedrijf is geregeld in artikel 3:4 van de APV Smallingerland.",
    "De Notitie prostitutiebeleid Smallingerland geldt sinds 23 december 2000 en is afgestemd op het beleid van de omliggende gemeenten.",
    "De vergunning valt onder de Beleidsregels voor de Wet Bibob gemeente Smallingerland 2025. De gemeente kan dus de integriteit van de aanvrager onderzoeken.",
  ],
  duiding="Het beleid van Smallingerland dateert uit 2000. De Bibob-regels zijn wel recent, zodat een nieuwe aanvrager grondig kan worden beoordeeld.",
  bronnen=[("Notitie prostitutiebeleid Smallingerland", "https://lokaleregelgeving.overheid.nl/CVDR679455/1"),
           ("Beleidsregels voor de Wet Bibob gemeente Smallingerland 2025", "https://lokaleregelgeving.overheid.nl/CVDR734922/1")],
  vragen=[
    ("Onder welke gemeente valt Drachten?", "Onder de gemeente Smallingerland."),
    ("Heeft een escortbureau in Drachten een vergunning nodig?", "Ja. De APV Smallingerland regelt in artikel 3:4 de exploitatievergunning voor een seksinrichting of escortbedrijf."),
  ]),

"/Harlingen/": dict(
  naam="Harlingen", gemeente="Harlingen", provincie="Friesland", bureaus=[],
  kern="In Harlingen is een exploitatievergunning nodig voor een seksbedrijf. De gemeente heeft in 2026 nieuwe Bibob-beleidsregels vastgesteld die ook voor deze vergunning gelden.",
  regels=[
    "De exploitatievergunning voor een seksbedrijf is geregeld in artikel 3:3 van de APV gemeente Harlingen.",
    "De Beleidsregels Bibob gemeente Harlingen 2026 noemen deze vergunning uitdrukkelijk. De gemeente kan de integriteit van de aanvrager onderzoeken.",
  ],
  duiding="Harlingen is een kleine gemeente. Een bureau dat er afspraken maakt, kan ook elders gevestigd zijn. Vraag waar de vergunning is verleend.",
  bronnen=[("Beleidsregels Bibob gemeente Harlingen 2026, Gemeenteblad 2026 nr. 194029", "https://zoek.officielebekendmakingen.nl/gmb-2026-194029.odt")],
  vragen=[
    ("Heeft een seksbedrijf in Harlingen een vergunning nodig?", "Ja. De APV gemeente Harlingen regelt in artikel 3:3 de exploitatievergunning voor een seksbedrijf."),
  ]),
})

# ---------- Batch 5: Zeeland en Flevoland (nagezocht op 25 november 2026) ----------
STEDEN.update({
"/middelburg/": dict(
  naam="Middelburg", gemeente="Middelburg", provincie="Zeeland", bureaus=[],
  kern="Middelburg kent een vergunningstelsel voor seksinrichtingen en escortbedrijven, met nadere regels die sinds december 2000 gelden.",
  regels=[
    "De Algemene Plaatselijke Verordening van Middelburg heeft een vergunningstelsel ingevoerd voor het exploiteren van een seksinrichting of een escortbedrijf.",
    "De gemeenteraad stelde op 25 september 2000 de beleidsnota Prostitutiebeleid Gemeente Middelburg vast.",
    "De Nadere regels met betrekking tot seksinrichtingen en escortbedrijven gelden sinds 7 december 2000. Ze binden de aanvraag en de exploitatie aan voorwaarden.",
    "Sinds 2023 heeft Middelburg een Bibob-beleidslijn, waarmee de gemeente de integriteit van aanvragers kan toetsen.",
  ],
  duiding="De Middelburgse regels zijn oud, maar staan nog als geldend geregistreerd. Vraag een bureau waar de vergunning is verleend.",
  bronnen=[("Nadere regels met betrekking tot seksinrichtingen en escortbedrijven, gemeente Middelburg", "https://lokaleregelgeving.overheid.nl/CVDR42454"),
           ("Beleidsnota prostitutiebeleid gemeente Middelburg", "https://www.middelburg.nl/_flysystem/media/prostitutiebeleid-beleidsnota-en-beleidsregels.pdf")],
  vragen=[
    ("Heeft een escortbureau in Middelburg een vergunning nodig?", "Ja. De APV van Middelburg kent een vergunningstelsel voor seksinrichtingen en escortbedrijven."),
  ]),

"/vlissingen/": dict(
  naam="Vlissingen", gemeente="Vlissingen", provincie="Zeeland", bureaus=[],
  kern="In Vlissingen wordt de vergunning voor een seksinrichting of escortbedrijf voor maximaal drie jaar verleend. De gemeente toetst sinds 2026 ook het levensgedrag van aanvragers.",
  regels=[
    "De vergunning uit artikel 3:4 van de APV Vlissingen wordt verleend voor maximaal drie jaar. Zo kan de gemeente periodiek beoordelen hoe een bedrijf functioneert.",
    "Sinds oktober 2025 geldt de Beleidsregel Bibob gemeente Vlissingen 2025.",
    "De Beleidsregel beoordeling levensgedrag gemeente Vlissingen 2026 geldt ook voor aanvragen voor een seksbedrijf.",
  ],
  duiding="Door de korte looptijd wordt een Vlissings bureau regelmatig opnieuw beoordeeld.",
  bronnen=[("Beleidsregels seksinrichtingen en escortbedrijven, gemeente Vlissingen", "https://lokaleregelgeving.overheid.nl/CVDR23350"),
           ("Beleidsregel beoordeling levensgedrag gemeente Vlissingen 2026", "https://zoek.officielebekendmakingen.nl/gmb-2026-125082.pdf")],
  vragen=[
    ("Hoe lang is een vergunning voor een escortbedrijf in Vlissingen geldig?", "Maximaal drie jaar."),
  ]),

"/terneuzen/": dict(
  naam="Terneuzen", gemeente="Terneuzen", provincie="Zeeland", bureaus=[],
  kern="Terneuzen werkt met de Nota prostitutiebeleid 2013. Voor een seksinrichting of escortbedrijf is een exploitatievergunning nodig.",
  regels=[
    "De Nota prostitutiebeleid Terneuzen 2013 geldt sinds 21 november 2013 en vervangt het beleid uit 2006.",
    "De nota werkt de voorschriften uit hoofdstuk 3 van de APV Terneuzen verder uit.",
    "Volgens de nota kan een escortbedrijf ook een kantoor aan huis zijn. Het bemiddelt tussen klanten en sekswerkers.",
    "De GGD heeft een uitvoerende taak op het terrein van de volksgezondheid.",
    "De Beleidsregel Bibob Terneuzen 2026 noemt de exploitatievergunning voor een seksinrichting of escortbedrijf uitdrukkelijk.",
  ],
  duiding="Terneuzen heeft zijn Bibob-regels in 2026 vernieuwd. Een nieuwe aanvrager wordt dus volgens actuele regels beoordeeld.",
  bronnen=[("Nota prostitutiebeleid Terneuzen 2013", "https://lokaleregelgeving.overheid.nl/CVDR448182"),
           ("Beleidsregel Bibob Terneuzen 2026, Gemeenteblad 2026 nr. 138979", "https://zoek.officielebekendmakingen.nl/gmb-2026-138979.pdf")],
  vragen=[
    ("Welk beleid geldt er in Terneuzen?", "De Nota prostitutiebeleid Terneuzen 2013, samen met hoofdstuk 3 van de APV Terneuzen."),
  ]),

"/hulst/": dict(
  naam="Hulst", gemeente="Hulst", provincie="Zeeland", bureaus=[],
  kern="Hulst werkt met de Nota Seksinrichtingen 2007. Voor een seksinrichting of escortbedrijf is een exploitatievergunning nodig.",
  regels=[
    "De gemeenteraad stelde de Nota Seksinrichtingen 2007 vast op 24 mei 2007. De nota geldt sinds 7 juni 2007.",
    "De nota kwam er omdat na de gemeentelijke herindeling van 2003 nog geen beleid voor de nieuwe gemeente Hulst was vastgesteld.",
    "De Beleidsregel Wet Bibob Hulst 2023 geldt ook voor de exploitatievergunning voor een seksinrichting of escortbedrijf.",
  ],
  duiding="Hulst ligt aan de Belgische grens. De Nederlandse regels gelden alleen voor bureaus die in Nederland gevestigd zijn. Vraag een bureau waar de vergunning is verleend.",
  bronnen=[("Nota seksinrichtingen 2007, gemeente Hulst", "https://lokaleregelgeving.overheid.nl/CVDR26054"),
           ("Beleidsregel Wet Bibob Hulst 2023, Gemeenteblad 2023 nr. 250338", "https://zoek.officielebekendmakingen.nl/gmb-2023-250338.pdf")],
  vragen=[
    ("Heeft een escortbureau in Hulst een vergunning nodig?", "Ja. De Bibob-beleidsregel van Hulst uit 2023 noemt de exploitatievergunning voor een seksinrichting of escortbedrijf."),
  ]),

"/almere/": dict(
  naam="Almere", gemeente="Almere", provincie="Flevoland", bureaus=[],
  kern="Almere streeft naar een veilige seksbranche en heeft een beperkt aantal vergunningen uitgegeven. Escort geldt er als niet locatiegebonden seksbedrijf.",
  regels=[
    "De Beleidsnota prostitutie en seksbranche van Almere heeft vier speerpunten. Het eerste is een seksbranche die veilig is.",
    "Volgens de beleidsnota waren er in Almere drie escortbedrijven, twee erotische massagesalons en één club met een vergunning.",
    "In april 2024 is het beleid aangepast. Een escortbedrijf valt in de categorie niet locatiegebonden, en thuiswerken valt niet onder de term seksbedrijf.",
    "Een seksbedrijf moet voldoen aan hoofdstuk 3 van de APV en aan de voorwaarden in de vergunning. Bij overtreding kan de gemeente handhaven of de vergunning intrekken.",
    "De Beleidsregel Wet Bibob gemeente Almere 2026 geldt ook voor de vergunning voor een seksbedrijf of escortbedrijf.",
  ],
  duiding="Almere heeft voor een stad van deze omvang weinig bureaus met vergunning. Controleer daarom extra goed of een bureau dat in Almere adverteert een vergunning heeft, en waar.",
  bronnen=[("Beleidsnota prostitutie en seksbranche, gemeente Almere", "https://lokaleregelgeving.overheid.nl/CVDR628680"),
           ("Wijziging beleidsnota, Gemeenteblad Almere 2024 nr. 154691", "https://zoek.officielebekendmakingen.nl/gmb-2024-154691.pdf"),
           ("Beleidsregel Wet Bibob gemeente Almere 2026", "https://lokaleregelgeving.overheid.nl/CVDR767769")],
  vragen=[
    ("Hoeveel escortbedrijven hebben in Almere een vergunning?", "De beleidsnota van de gemeente noemt drie escortbedrijven, naast twee erotische massagesalons en één club."),
    ("Valt thuiswerken in Almere onder de regels voor seksbedrijven?", "Nee. Sinds de wijziging van april 2024 valt thuiswerken niet onder de term seksbedrijf."),
  ]),

"/Lelystad": dict(
  naam="Lelystad", gemeente="Lelystad", provincie="Flevoland", bureaus=[],
  kern="Lelystad heeft een eigen Nota prostitutie en seksbranche. Voor een seksbedrijf of escortbedrijf is een vergunning nodig, en zelfstandig werkende sekswerkers hebben een gelijkwaardige positie.",
  regels=[
    "Artikel 3:3 van de APV Lelystad regelt de exploitatievergunning voor een seksinrichting of escortbedrijf.",
    "De Nota prostitutie en seksbranche Lelystad handhaaft de weigerings- en intrekkingsgronden uit de APV.",
    "De nota benoemt de gelijkwaardige positie van zelfstandig werkende sekswerkers, waaronder de eenmanszaak.",
    "De Bibob-beleidslijn van 2025 geldt ook voor deze vergunning, bij een nieuwe vestiging en bij overname of wijziging van de exploitant.",
  ],
  duiding="Lelystad hoort bij de gemeenten die hun beleid hebben gemoderniseerd en zelfstandigen ruimte geven. Voor een escortbureau blijft de vergunning verplicht.",
  bronnen=[("Nota prostitutie en seksbranche Lelystad", "https://www.gemeentelelystad.nl/Documenten/Nota%20prostitutie%20en%20seksbranche%20Lelystad.pdf"),
           ("Beleidslijn Bibob, Gemeenteblad Lelystad 2025 nr. 112982", "https://zoek.officielebekendmakingen.nl/gmb-2025-112982.pdf")],
  vragen=[
    ("Heeft een escortbureau in Lelystad een vergunning nodig?", "Ja. Artikel 3:3 van de APV Lelystad regelt de exploitatievergunning voor een seksinrichting of escortbedrijf."),
  ]),

"/Zeewolde/": dict(
  naam="Zeewolde", gemeente="Zeewolde", provincie="Flevoland", bureaus=[],
  kern="Zeewolde staat ten hoogste één seksinrichting toe. De vergunning voor een escortbedrijf wordt verleend door het college van burgemeester en wethouders.",
  regels=[
    "Het Prostitutiebeleid Zeewolde 2022 en verder is in april 2022 gepubliceerd.",
    "Volgens artikel 3:3 van de APV kan ten hoogste aan één seksinrichting een vergunning worden verleend.",
    "De burgemeester verleent de exploitatievergunning voor een seksinrichting, het college die voor een escortbedrijf.",
    "Het beleid moet ook helpen om onvergunde prostitutie en mensenhandel aan te pakken.",
  ],
  duiding="Zeewolde stelde dit beleid vast terwijl er nog geen aanvragen waren. De regels liggen dus klaar voor het geval een bureau zich wil vestigen.",
  bronnen=[("Prostitutiebeleid Zeewolde 2022 en verder, Gemeenteblad 2022 nr. 158418", "https://zoek.officielebekendmakingen.nl/gmb-2022-158418.pdf")],
  vragen=[
    ("Wie verleent in Zeewolde de vergunning voor een escortbedrijf?", "Het college van burgemeester en wethouders. De burgemeester verleent de vergunning voor een seksinrichting."),
  ]),
})

# ---------- Batch 6: Groningen, Drenthe en Overijssel (nagezocht op 25 november 2026) ----------
STEDEN.update({
"/groningen/": dict(
  naam="Groningen", gemeente="Groningen", provincie="Groningen", bureaus=[],
  kern="In Groningen is een vergunning van de burgemeester nodig voor een prostitutie-inrichting of escortbedrijf. De stad heeft in het Noorden een regiofunctie voor deze branche.",
  regels=[
    "Uitgangspunt van het Groningse beleid is dat het verboden is om een prostitutie-inrichting of escortbedrijf te exploiteren zonder vergunning van de burgemeester.",
    "Burgemeester en wethouders hebben gebieden aangewezen voor prostitutie-inrichtingen, escortbedrijven en seksinrichtingen. Dat aanwijzingsbesluit is in juni 2016 gewijzigd.",
    "De gemeente schreef bij het nieuwe beleid dat zij streeft naar een veilige en schone seksbranche.",
    "Sinds 1 januari 2021 geldt de Algemene Plaatselijke Verordening Groningen 2021. De verordening uit 2009 is toen vervallen.",
  ],
  duiding="Veel bureaus die in Noord-Nederland werken, zijn in of rond de stad Groningen gevestigd. Vraag een bureau naar de gemeente waar de vergunning is verleend.",
  bronnen=[("Conceptstukken nieuw prostitutiebeleid, gemeente Groningen", "https://gemeenteraad.groningen.nl/Documenten/Collegebrief/Conceptstukken-nieuw-prostitutiebeleid-aan-de-raadscie-F-en-V.pdf"),
           ("Uitvoering nieuw prostitutiebeleid, gemeente Groningen", "https://gemeenteraad.groningen.nl/Documenten/Collegebrief/Uitvoering-nieuw-prostitutiebeleid.pdf"),
           ("Algemene Plaatselijke Verordening Groningen 2021", "https://zoek.officielebekendmakingen.nl/gmb-2020-297504.pdf")],
  vragen=[
    ("Heeft een escortbureau in Groningen een vergunning nodig?", "Ja. Het Groningse beleid gaat ervan uit dat een escortbedrijf niet zonder vergunning van de burgemeester mag worden geëxploiteerd."),
  ]),

"/delfzijl/": dict(
  naam="Delfzijl", gemeente="Eemsdelta", provincie="Groningen", bureaus=[],
  kern="Delfzijl hoort sinds 2021 bij de gemeente Eemsdelta. Voor een seksbedrijf is daar een vergunning nodig, en de gemeente kan de aanvrager laten toetsen op integriteit.",
  regels=[
    "De vergunning voor een seksbedrijf is geregeld in artikel 3.3 van de Algemene Plaatselijke Verordening gemeente Eemsdelta.",
    "De Bibob-beleidsregel van Eemsdelta uit 2021 noemt deze vergunning uitdrukkelijk.",
    "In de overgangsperiode na de herindeling werden aanvragen nog beoordeeld op basis van de APV van de voormalige gemeente Delfzijl.",
  ],
  duiding="Zoek je de regels voor Delfzijl, kijk dan bij de gemeente Eemsdelta.",
  bronnen=[("Beleidsregel voor de toepassing van de Wet Bibob, gemeente Eemsdelta", "https://lokaleregelgeving.overheid.nl/CVDR664010")],
  vragen=[
    ("Onder welke gemeente valt Delfzijl?", "Onder de gemeente Eemsdelta."),
  ]),

"/Hoogezand-Sappemeer/": dict(
  naam="Hoogezand-Sappemeer", gemeente="Midden-Groningen", provincie="Groningen", bureaus=[],
  kern="Hoogezand-Sappemeer hoort bij de gemeente Midden-Groningen. De regels van de voormalige gemeente stellen een vergunning verplicht voor een prostitutie- of escortbedrijf.",
  regels=[
    "De regels van de voormalige gemeente Hoogezand-Sappemeer stellen een vergunning verplicht voor het exploiteren van een prostitutie- of een escortbedrijf.",
    "Volgens dat beleid kan een escortbedrijf alleen worden toegestaan op een perceel met de bestemming horeca.",
    "De gemeente wilde met eigen beleid voorkomen dat praktijken die uit de stad Groningen worden geweerd zich hierheen verplaatsen.",
  ],
  duiding="Deze regels dateren van voor de herindeling. Kijk voor de actuele stand bij de gemeente Midden-Groningen.",
  bronnen=[("Prostitutiebeleid Hoogezand-Sappemeer", "https://lokaleregelgeving.overheid.nl/CVDR330184")],
  vragen=[
    ("Onder welke gemeente valt Hoogezand-Sappemeer?", "Onder de gemeente Midden-Groningen."),
  ]),

"/assen/": dict(
  naam="Assen", gemeente="Assen", provincie="Drenthe", bureaus=[],
  kern="Assen heeft in maart 2026 nieuwe beleidsregels voor prostitutie gepubliceerd. Op dat moment waren er geen seksbedrijven met een vergunning in de gemeente gevestigd.",
  regels=[
    "De Beleidsregels prostitutie gemeente Assen 2026 zijn op 12 maart 2026 in het Gemeenteblad gepubliceerd.",
    "Volgens die beleidsregels zijn er in Assen geen vergunde seksbedrijven gevestigd.",
    "Thuiswerkers hebben geen vergunning nodig. Assen was een van de eerste gemeenten met erkenningsbeleid voor thuiswerkers.",
    "Het Prostitutiebeleid gemeente Assen is in november 2019 vastgesteld, samen met drie buurgemeenten.",
    "In Assen is plaats voor twee vergunde seksinrichtingen. Een vergunning geldt vier jaar.",
  ],
  duiding="Omdat er in Assen geen bureau met een Asser vergunning is, komt een escort hier altijd van een bureau uit een andere gemeente. Vraag waar de vergunning is verleend.",
  bronnen=[("Beleidsregels prostitutie gemeente Assen 2026, Gemeenteblad 2026 nr. 114007", "https://zoek.officielebekendmakingen.nl/gmb-2026-114007.pdf"),
           ("Prostitutiebeleid gemeente Assen", "https://assen.bestuurlijkeinformatie.nl/Document/View/dd5bdc5f-2646-42bc-b690-d5c0b55284d3")],
  vragen=[
    ("Zijn er in Assen seksbedrijven met een vergunning?", "Volgens de beleidsregels van maart 2026 zijn er in Assen geen vergunde seksbedrijven gevestigd."),
    ("Hebben thuiswerkers in Assen een vergunning nodig?", "Nee. Voor thuiswerkers is geen vergunning vereist."),
  ]),

"/Emmen/": dict(
  naam="Emmen", gemeente="Emmen", provincie="Drenthe", bureaus=[],
  kern="In Emmen is de vergunning voor een seksbedrijf een schaarse vergunning. Komt er een vrij, dan maakt de burgemeester dat bekend.",
  regels=[
    "De regels voor seksbedrijven staan in hoofdstuk 3 van de APV Emmen.",
    "De Beleidsregels schaarse vergunningen gemeente Emmen gelden voor de vergunning voor een seksbedrijf.",
    "De burgemeester maakt via een kennisgeving bekend dat er een schaarse vergunning te vergeven is, onder meer op de website van de gemeente.",
  ],
  duiding="Een schaarse vergunning betekent dat niet elk bureau zich zomaar in Emmen kan vestigen. Een bureau dat hier afspraken maakt, kan ook elders gevestigd zijn.",
  bronnen=[("Beleidsregels schaarse vergunningen gemeente Emmen", "https://lokaleregelgeving.overheid.nl/CVDR608286/1")],
  vragen=[
    ("Wat is een schaarse vergunning?", "Een vergunning waarvan er maar een beperkt aantal is. In Emmen geldt dat voor de vergunning voor een seksbedrijf."),
  ]),

"/Hoogeveen/": dict(
  naam="Hoogeveen", gemeente="Hoogeveen", provincie="Drenthe", bureaus=[],
  kern="In Hoogeveen is een vergunning verplicht voor een prostitutiebedrijf of escortbedrijf. De gemeente heeft eind 2025 een nieuwe APV vastgesteld.",
  regels=[
    "De Hoogeveense verordening verbiedt het exploiteren of wijzigen van een prostitutiebedrijf of escortbedrijf zonder vergunning van de burgemeester of het college.",
    "Het aantal prostitutiebedrijven is volgens die verordening niet hoger dan één.",
    "De nieuwe Algemene Plaatselijke Verordening Hoogeveen is op 28 november 2025 gepubliceerd.",
    "Sinds 2026 geldt een beleidsregel voor de beoordeling van het levensgedrag van aanvragers.",
  ],
  duiding="Hoogeveen heeft zijn regels recent vernieuwd. Kijk voor de laatste stand bij de gemeente.",
  bronnen=[("Verordening bedrijfsmatig gelegenheid geven tot seksuele handelingen, gemeente Hoogeveen", "https://lokaleregelgeving.overheid.nl/CVDR2470"),
           ("Algemene Plaatselijke Verordening Hoogeveen, Gemeenteblad 2025 nr. 518487", "https://zoek.officielebekendmakingen.nl/gmb-2025-518487.pdf")],
  vragen=[
    ("Heeft een escortbureau in Hoogeveen een vergunning nodig?", "Ja. De Hoogeveense verordening verbiedt het exploiteren van een escortbedrijf zonder vergunning."),
  ]),

"/Meppel/": dict(
  naam="Meppel", gemeente="Meppel", provincie="Drenthe", bureaus=[],
  kern="Meppel heeft het aantal vergunningen voor prostitutiebedrijven, al dan niet met een escortbedrijf, teruggebracht van vier naar drie. Een vergunning geldt vijf jaar.",
  regels=[
    "De APV van Meppel verbiedt het exploiteren of wijzigen van een prostitutiebedrijf of escortbedrijf zonder vergunning.",
    "Het aantal prostitutiebedrijven, al dan niet in combinatie met een escortbedrijf, is niet hoger dan drie. Dat waren er vier.",
    "De vergunning wordt verleend voor een periode van vijf jaar.",
    "Komt er een vergunning vrij, dan maakt de burgemeester dat bekend en volgt een verdelingsprocedure volgens nadere regels uit 2022.",
    "Meppel wacht met nieuw prostitutiebeleid op landelijke wetgeving.",
  ],
  duiding="In Meppel worden aanvragen en besluiten in het Gemeenteblad gepubliceerd. Op officielebekendmakingen.nl kun je nagaan welke bedrijven een vergunning hebben aangevraagd of gekregen.",
  bronnen=[("Wijziging APV gemeente Meppel, Gemeenteblad 2022 nr. 93197", "https://zoek.officielebekendmakingen.nl/gmb-2022-93197.pdf"),
           ("Nadere regels verdeling vergunningen prostitutiebedrijven gemeente Meppel", "https://zoek.officielebekendmakingen.nl/gmb-2022-11628.pdf")],
  vragen=[
    ("Hoeveel prostitutiebedrijven mogen er in Meppel zijn?", "Niet meer dan drie, al dan niet in combinatie met een escortbedrijf."),
    ("Hoe lang geldt een vergunning in Meppel?", "Vijf jaar."),
  ]),

"/zwolle/": dict(
  naam="Zwolle", gemeente="Zwolle", provincie="Overijssel", bureaus=[],
  kern="Zwolle heeft sinds 10 maart 2022 een nieuw hoofdstuk 3 in de APV. Een escortbedrijf valt onder de term seksbedrijf en heeft een vergunning nodig.",
  regels=[
    "De gemeenteraad stelde op 17 januari 2022 een nieuw hoofdstuk 3 van de APV vast. Het geldt sinds 10 maart 2022.",
    "Onder een seksbedrijf verstaat Zwolle onder meer een escortbedrijf en een prostitutiebedrijf, waaronder een erotische massagesalon.",
    "Het is verboden een seksbedrijf uit te oefenen zonder vergunning.",
    "De gemeente beslist binnen twaalf weken op een aanvraag. Die termijn kan met ten hoogste twaalf weken worden verlengd.",
  ],
  duiding="In Zwolle valt ook erotische massage onder de vergunningplicht. Dat is goed om te weten als je een massage aan huis of in je hotel boekt.",
  bronnen=[("Wijziging Algemene Plaatselijke Verordening Zwolle, Gemeenteblad 2022 nr. 92000", "https://zoek.officielebekendmakingen.nl/gmb-2022-92000.pdf")],
  vragen=[
    ("Valt een erotische massagesalon in Zwolle onder de regels voor seksbedrijven?", "Ja. De APV noemt de erotische massagesalon als vorm van een prostitutiebedrijf, en dus van een seksbedrijf."),
    ("Heeft een escortbureau in Zwolle een vergunning nodig?", "Ja. Een escortbedrijf is een seksbedrijf en mag niet zonder vergunning worden uitgeoefend."),
  ]),

"/deventer/": dict(
  naam="Deventer", gemeente="Deventer", provincie="Overijssel", bureaus=[],
  kern="Deventer heeft sinds januari 2024 nieuw sekswerkbeleid. Zelfstandig sekswerk kan er deels zonder vergunning, maar voor een seksbedrijf blijft de vergunning verplicht.",
  regels=[
    "Het Sekswerkbeleid Deventer 2024 is in januari 2024 verschenen en vervangt het prostitutiebeleid uit 2000.",
    "De APV kent alleen een vergunningplicht voor seksbedrijven. Zelfstandig sekswerk kan voor een deel vergunningsvrij worden uitgeoefend.",
    "Een exploitant moet een bedrijfsplan hebben. Daarin beschrijft hij onder meer welke maatregelen hij neemt voor hygiëne.",
    "De Bibob-beleidsregel van Deventer geldt ook voor de vergunning voor een seksinrichting of escortbedrijf.",
  ],
  duiding="Deventer maakt onderscheid tussen een zelfstandig werkende sekswerker en een bedrijf. Een escortbureau is een bedrijf en heeft dus een vergunning nodig.",
  bronnen=[("Sekswerkbeleid Deventer 2024", "https://deventer.nl/sekswerk/sekswerkbeleid-deventer-2024"),
           ("Gemeente Deventer, bedrijfsplan prostitutiebedrijf", "https://www.deventer.nl/bedrijfsplan-prostitutiebedrijf"),
           ("Beleidsregel toepassing Wet Bibob gemeente Deventer", "https://lokaleregelgeving.overheid.nl/CVDR663768")],
  vragen=[
    ("Mag een zelfstandig sekswerker in Deventer zonder vergunning werken?", "Voor een deel wel. Het Sekswerkbeleid Deventer 2024 maakt zelfstandig sekswerk deels vergunningsvrij."),
    ("Heeft een escortbureau in Deventer een vergunning nodig?", "Ja. Voor seksbedrijven geldt in de APV een vergunningplicht."),
  ]),

"/enschede/": dict(
  naam="Enschede", gemeente="Enschede", provincie="Overijssel", bureaus=[],
  kern="Enschede heeft sinds 2001 een vergunningstelsel voor sekswerk. De vergunningplicht geldt voor de exploitant, en er zijn twaalf exploitatievergunningen voor seksinrichtingen.",
  regels=[
    "Het vergunningstelsel voor sekswerk in Enschede bestaat sinds 2001. Het doel is de veiligheid en gezondheid van de sekswerker en de bescherming van de leefomgeving.",
    "De vergunningplicht geldt alleen voor de exploitant.",
    "Enschede kent twaalf exploitatievergunningen voor seksinrichtingen.",
    "Het college heeft in december 2023 aan de raad gemeld dat is onderzocht of apart beleid voor zelfstandig sekswerk in Enschede toepasbaar is.",
  ],
  duiding="In Enschede is de exploitant verantwoordelijk voor de vergunning. Vraag een bureau dus wie de exploitant is en waar de vergunning is verleend.",
  bronnen=[("Brief aan de gemeenteraad over sekswerk, gemeente Enschede, 15 december 2023", "https://enschede.bestuurlijkeinformatie.nl/Document/View/c8cedf07-f92e-4cc5-a5b8-0009e11f080c"),
           ("Besluit prostitutiebedrijven, gemeente Enschede", "https://lokaleregelgeving.overheid.nl/CVDR93483/")],
  vragen=[
    ("Sinds wanneer heeft Enschede een vergunningstelsel voor sekswerk?", "Sinds 2001."),
    ("Voor wie geldt de vergunningplicht in Enschede?", "Alleen voor de exploitant."),
  ]),

"/hengelo/": dict(
  naam="Hengelo", gemeente="Hengelo", provincie="Overijssel", bureaus=[],
  kern="Hengelo verleent vergunningen voor escortbedrijven en publiceert elke aanvraag en elk besluit in het Gemeenteblad.",
  regels=[
    "De vergunning voor een seksinrichting of escortbedrijf is geregeld in artikel 3:4 van de APV.",
    "De gemeente publiceert kennisgevingen van aanvragen en besluiten. In juli 2023 is zo een vergunning voor een escortbedrijf toegekend.",
    "Vergunningen worden regelmatig verlengd. In 2022 werd een escortvergunning voor een jaar verlengd, en in maart 2026 kwam opnieuw een aanvraag voor verlenging binnen.",
  ],
  duiding="Hengelo is hierdoor goed te controleren: zoek op officielebekendmakingen.nl op het adres of de naam van een bureau om te zien of het een vergunning heeft.",
  bronnen=[("Kennisgeving besluit APV-vergunning escortbedrijf, Gemeenteblad Hengelo 2023 nr. 295005", "https://zoek.officielebekendmakingen.nl/gmb-2023-295005.pdf"),
           ("Kennisgeving aanvraag verlenging escortvergunning, Gemeenteblad Hengelo 2026 nr. 153089", "https://zoek.officielebekendmakingen.nl/gmb-2026-153089.pdf")],
  vragen=[
    ("Hoe controleer ik of een Hengelo's escortbureau een vergunning heeft?", "De gemeente publiceert aanvragen en besluiten in het Gemeenteblad. Je vindt ze op officielebekendmakingen.nl."),
  ]),

"/almelo/": dict(
  naam="Almelo", gemeente="Almelo", provincie="Overijssel", bureaus=[],
  kern="In Almelo kunnen ten hoogste drie exploitanten een vergunning voor een seksbedrijf krijgen. Een vergunning geldt maximaal vijf jaar.",
  regels=[
    "Volgens artikel 3:3 van de APV gemeente Almelo 2021 is het aantal seksbedrijven binnen de gemeente gelimiteerd tot drie.",
    "De burgemeester verleent de vergunning, voor maximaal vijf jaar.",
    "Sinds 2022 geldt een beleidsregel voor de aanvraag- en selectieprocedure.",
    "De burgemeester heeft in 2023 vastgelegd wat onder slecht levensgedrag wordt verstaan bij de beoordeling van een aanvrager.",
  ],
  duiding="Drie vergunningen voor de hele gemeente is weinig. Een bureau dat in Almelo afspraken maakt, kan ook in een andere gemeente gevestigd zijn.",
  bronnen=[("Beleidsregel aanvraag- en selectieprocedure vergunning seksbedrijf gemeente Almelo 2022", "https://zoek.officielebekendmakingen.nl/gmb-2022-402261.pdf")],
  vragen=[
    ("Hoeveel seksbedrijven mogen er in Almelo zijn?", "Drie. Aan maximaal drie exploitanten kan een vergunning worden verleend."),
    ("Hoe lang geldt een vergunning in Almelo?", "Maximaal vijf jaar."),
  ]),
})
