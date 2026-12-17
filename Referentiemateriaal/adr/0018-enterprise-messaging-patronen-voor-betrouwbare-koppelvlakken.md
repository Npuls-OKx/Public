# Koppelvlakken voldoen aan een minimumset messagingpatronen: aflevering, idempotentie, dead letter en volgorde

Datum: 2026-04-20

Status: actief

## Context

In het [kernteamoverleg van 25 maart 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260325_okx_kernteam_inhoud_uitwerken_studentkiest_flexibelonderwijs_overeenkomst/summary.md) is besproken dat OKx-koppelvlakken niet alleen inhoudelijk moeten kloppen, maar ook robuust moeten zijn bij fouten, herhaalpogingen en asynchrone verwerking. Daarbij zijn enterprise integration patterns genoemd:

- **Guaranteed delivery**: berichten blijven bewaard tot de aflevering is bevestigd.
- **Dead letter channel**: mislukte berichten worden apart afgehandeld, zonder het hoofdproces te blokkeren.
- **Idempotent receiver**: ontvangers kunnen dubbele berichten veilig verwerken.
- **Ordering (FIFO)**: een strikte berichtvolgorde voorkomt synchronisatiefouten.

Die patronen waren genoemd als randvoorwaarde, maar niet vastgelegd als niet-functionele eis voor de hele keten.

## Overwogen opties

- **Berichtenverkeer op basis van best effort, zonder garanties voor aflevering en volgorde.** Snel te bouwen, maar onbetrouwbaar: fouten worden laat zichtbaar, herstel is duur, en het is ongeschikt voor kritische ketenprocessen.
- **Per koppelvlak een eigen keuze, zonder uniforme eisen.** Flexibel per leverancier, maar versnipperd, moeilijk te testen en samen te laten werken, met inconsistent gedrag in de keten.
- **Alleen synchrone API's, zonder messagingpatronen.** Eenduidig verzoek en antwoord, maar het past niet bij processen met herhaalpogingen en asynchronie, vergroot de koppeling en schaalt slechter.
- **Uniforme messagingpatronen als niet-functionele eis voor de keten (gekozen).** Voorspelbaar gedrag en betere interoperabiliteit. Het vraagt expliciete implementatierichtlijnen en toetsbare criteria per stroom.

## Besluit

OKx-koppelvlakken, events en API-interacties waar asynchronie, herhaalpogingen of distributie optreden, voldoen aan een minimumset eisen:

1. Betrouwbare aflevering (guaranteed delivery) voor berichten die kritisch zijn voor de keten: verzending en ontvangst zijn zo ingericht dat berichten niet stil verloren gaan.
2. Idempotente verwerking bij de ontvanger: afnemers herkennen duplicaten en kunnen die veilig negeren of herhalen.
3. Dead-letterafhandeling: foutgevallen worden geïsoleerd en blijven herleidbaar, zodat operationele problemen het ketenproces niet onzichtbaar aantasten.
4. Berichtvolgorde (FIFO) waar de procesvolgorde inhoudelijk telt, zoals bij statusovergangen en mutaties op dezelfde entiteit, route of plaatsing.

Het besluit is technologieneutraal (broker, queue, eventbus, API met outbox), maar niet vrijblijvend: leveranciers en instellingen tonen voor de relevante stromen aan dat hun implementatie deze eigenschappen heeft.

## Impact

- Koppelvlakspecificaties noemen per stroom of volgorde vereist is en welke sleutel voor idempotentie of entiteit geldt.
- Implementaties hebben monitoring en herleidbaarheid nodig, onder meer het beheer van dead letter queues, om problemen in de keten te kunnen diagnosticeren.
- De eisen zijn vooral kritisch bij stromen rond keuze, plaatsing, planning en voortgang, waar een fout in de afhandeling direct inconsistenties geeft, zoals het verzoek tot aanbod ([ADR 0015](0015-request-for-offering-haalbaarheidstoets-tussen-sks-en-planning.md)).
- In het ArchiMate-model in de meta-repository worden de messagingeisen vastgelegd bij de relevante interfaces en stromen, en wordt gemodelleerd waar dead-letterafhandeling en monitoring conceptueel horen in de technologie- en integratielaag.
