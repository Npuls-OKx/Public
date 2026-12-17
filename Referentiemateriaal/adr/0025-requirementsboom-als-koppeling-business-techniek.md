# De requirementsboom is de getoonde koppeling tussen business en techniek, en elke rij draagt een bron

Datum: 2026-08-06

Status: actief

## Context

De businesskant (persona's, kaderscenario's, principes, besluiten) en de techniekkant (koppelingspecificaties, payloads, datamodellen, endpointtabellen) stonden in de OKx-repositories naast elkaar, zonder iets dat ze aan elkaar bindt. Een wijziging in een kaderscenario maakte niet zichtbaar welke specificatie meebeweegt, en een endpoint was niet herleidbaar naar de eis waar het uit voortkomt.

[Onderzoek in de meta-repository](https://github.com/Npuls-OKx/meta/tree/fe7db93f7f4efac0618f18c2c2425ca8aba4c7ab/architecture/agent-artifacts/research), drie verslagen en een [synthese](https://github.com/Npuls-OKx/meta/blob/fe7db93f7f4efac0618f18c2c2425ca8aba4c7ab/architecture/agent-artifacts/research/20260804_1700_oplossingsrichtingen-business-techniek.md), vergeleek hoe HL7 FHIR, TM Forum, SEMIC, Logius, VNG Realisatie en Haal Centraal dit oplossen, wat AMIGO v1.1.0 voorschrijft en welk gereedschap past. Een sparsessie op 5 augustus 2026 voegde de vorm toe die functionele en businessstakeholders wel kunnen dragen; de [extractie van de requirementsboom](https://github.com/Npuls-OKx/meta/blob/fe7db93f7f4efac0618f18c2c2425ca8aba4c7ab/architecture/agent-artifacts/research/20260806_0837_requirementsboom-extractie.md) noemt die sessie als bron.

## Overwogen opties

- **Het identificatienummer draagt de koppeling** (Logius API Design Rules, notatie van OpenFastTrace). De sterkste herleidbaarheid per regel, maar te technisch als primaire laag: functionele en businessstakeholders herkennen "id gekoppeld aan id op de implementatielaag" niet, en volledige synchronisatie blijkt in de praktijk niet vol te houden. FHIR heeft het veld `Requirements.statement.satisfiedBy`, met nul invullingen tegenover 6760 profielen. Blijft als achtergrondmechaniek in beeld ([ADR 0047](0047-eis-ids-en-scenarios-gefaseerd.md)).
- **Het model draagt de koppeling** (AMIGO paragraaf 5.4: technische modellen gegenereerd uit logische modellen). Volledig conform de methode, maar het vraagt een generatieketen en gereedschap die er nu niet zijn; SEMIC laat zien hoe een expressief bronformaat samengaat met een verschraalde praktijk. AMIGO-principe I1 staat gefaseerde invoering toe; dit blijft de stip op de horizon voor de gegevensanalyse.
- **De test draagt de koppeling** (Haal Centraal: het scenario is specificatie, test en publicatie tegelijk). De sterkste borging dat een eis blijft werken, maar het toont de businesslaag niet als leesbare ingang en vraagt een implementatie om tegen te draaien. Volgt gefaseerd, samen met de identificatienummers ([ADR 0047](0047-eis-ids-en-scenarios-gefaseerd.md)).
- **ArchiMate-relaties tussen businesslaag en implementatie.** Afgewezen: het onderzoek laat zien dat dit patroon in de praktijk doodbloedt zodra de last van synchroniseren stijgt, en het model is voor niet-architecten onleesbaar.
- **Een gelaagde requirementsboom met een bron per rij (gekozen).**

## Besluit

De requirementsboom is de getoonde koppeling tussen business en techniek: een gelaagde uitsplitsing van de opdracht (Leren zonder Drempels) via epics en features naar stories, met één document per laag en een index. Hij staat in deze repository onder [`Referentiemateriaal/requirementsboom/`](../requirementsboom/README.md), naast de koppelvlakspecificaties die de stories aanwijzen.

Elke rij draagt een bron: een vastgesteld document, een ADR of een meetingverslag. Wat niet herleidbaar is, staat op een parkeerlijst, niet in de boom.

## Impact

- De boom bestaat uit documenten met harde omvangslimieten: overzicht gaat voor volledigheid. Uitbreiding gebeurt vanuit de parkeerlijst, per pull request, bewaakt door de navigatiecontrole in de CI (`scripts/validate-requirementsboom-navigatie.py`). `scripts/check-adr.py` toetst de lagen, de bron per rij en de navigatiecontrole.
- De product owner leest de bovenste twee lagen, opdracht en epics; de technische werkgroep en leveranciers lezen features en stories met de verwijzingen naar de koppelvlakken.
- Stories wijzen de koppelvlakspecificaties aan, en die wijzen terug: elke functionele eis draagt een kolom met de stories die hem dragen. Nieuwe interacties horen een story als tegenhanger te hebben. Hoe ver een story gaat, staat in [ADR 0046](0046-stories-eindigen-bij-de-techniek.md).
- Het beheer na de proof of concept is een open vraag, belegd bij het kernteam: wie onderhoudt de boom, en kan de business de doorverwijzingen (interacties, later identificatienummers van eisen) zelf definiëren en bijhouden? Het voorstel is dat de boom in git de bron voor planning wordt: een omzetting door een agent vertaalt de vastgestelde boom naar milestones en issues, waarbij een epic een milestone wordt en features en stories issues met een terugverwijzing, zodat de product owner in issues werkt zonder de boom te bewerken. Dat voorstel is nog geen besluit.
- Richting AMIGO geldt "comply or explain": de herleidbaarheidsrelaties uit paragraaf 5.4 worden deels ingevuld door de boom met zijn bronplicht; de generatie uit logische modellen is uitgesteld, met de uitleg hierboven.
- Het ArchiMate-model in de meta-repository verandert niet; de boom staat bewust los van het model.
