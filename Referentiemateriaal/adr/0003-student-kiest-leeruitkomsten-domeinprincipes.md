# Domeinprincipes: student kiest, leeruitkomsten als sleutel, en de onderwijskundige laag

Datum: 2026-03-25

Status: vervallen — geen architectuurbesluit maar een set domeinprincipes en een werkwijze. De toetsbare gevolgen staan in [ADR 0004](0004-leeruitkomsten-sbu-ec-logistieke-containergrootte.md) en [ADR 0026](0026-leeruitkomst-als-verbindende-sleutel.md); het doel dat de student kiest staat als [doel-0003](../requirementsboom/opdracht.md#doel-0003) in de requirementsboom.

## Context

Flexibilisering en "student kiest" vragen dat onderwijskundige en logistieke informatie samen worden ontworpen. Alleen stromen tussen systemen volstaan niet om keuzes te articuleren, voor een leven lang ontwikkelen (LLO), en voor de examen- en resultaatketen. In het [kernteamoverleg van 25 maart 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260325_okx_kernteam_inhoud_uitwerken_studentkiest_flexibelonderwijs_overeenkomst/summary.md) is dit gekoppeld aan een ontwikkelingswallet voor de student (eigendom, toestemming, eduID), aan een studentkeuzesysteem (SKS) en een modulaire onderwijsovereenkomst, aan enterprise messaging-patronen (onder meer guaranteed delivery, dead letter, idempotentie en berichtvolgorde), en aan student journeys bij pilotinstellingen en mockups om draagvlak te creëren.

[ADR 0001](0001-publieke-repo-en-samenwerkingsmodel.md) beschreef waar dit wordt vastgelegd, [ADR 0002](0002-prioriteitsketen-catalogus-drielagen-fundament.md) de eerste technische keten waarin deze principes landen. De drie kwamen voort uit één eerder gecombineerd voorstel.

## Overwogen opties

- **Alleen logistieke koppelvlakken, zoals rooster, inschrijving en cijfers.** Sneller te bouwen en minder discussie, maar het past niet bij flexibilisering en LLO, en keuze en kwaliteit blijven onderbelicht.
- **Alleen onderwijskundige visiedocumenten, zonder technische binding.** In het begin breed draagvlak, maar geen afdwingbare interoperabiliteit.
- **Onderwijskundige en logistieke uitwerking samen, met leeruitkomsten als sleutel (gekozen).** Samenhang tussen beleid, onderwijs en ICT, tegen een hoge complexiteit en de noodzaak van afstemming met de examen- en kwaliteitsketen.

## Besluit

1. "Student kiest" is een leidend uitgangspunt voor de OKx-uitwerking: architectuur en koppelvlakken ondersteunen keuze, personalisering en ketenoverstijgende routes, binnen wettelijke en kwaliteitskaders. Het betekent niet dat alles vrij is zonder onderwijskundige structuur.
2. Leeruitkomsten zijn de sleutel om flexibel onderwijs inhoudelijk te ordenen en te koppelen aan de logistiek: wat in de catalogus staat, wat wordt gepland, wat wordt getoetst.
3. Onderwijskundige aspecten worden expliciet meegenomen naast de logistiek; abstracte architectuur alleen geeft onvoldoende draagvlak bij instellingen, docenten en planners.
4. Tastbare communicatie, zoals student journeys, mockups en scenario's in verschillende volwassenheidsgraden, is bewust deel van de aanpak, parallel aan de technische specificatie.
5. De randvoorwaarden (wallet, SKS, overeenkomst, berichtpatronen) worden in specificaties en model herkenbaar waar ze de keten raken; de uitwerking volgt in eigen documenten of latere ADR's.

## Impact

- Instellingen brengen zowel onderwijs als ICT aan tafel; leveranciers krijgen duidelijker functionele kaders dan alleen API's.
- Er is extra scenario- en journeywerk nodig, en een evolutionaire aansluiting op de bestaande kwalificatie- en examenstructuur.
- De breedte van "student kiest" kan de scope laten uitdijen. Mijlpalen zoals pilots en journeys, en de backlog in GitHub, houden dat beheersbaar.
- In het ArchiMate-model zijn leeruitkomsten, keuzemomenten en rollen (student, planner, docent) herkenbaar in de relevante views, of herleidbaar naar documentatie. Berichten- en integratiepatronen zijn consistent met foutafhandeling en procesvolgorde. Het informatiemodel rond catalogus en curriculum kan leeruitkomsten en onderwijsstructuur dragen.
- Wat uit deze principes volgde, landde in eigen besluiten: [ADR 0004](0004-leeruitkomsten-sbu-ec-logistieke-containergrootte.md) (studielast bij leeruitkomsten), [ADR 0005](0005-student-keuze-systeem-zelfstandige-referentiecomponent.md) (het SKS), [ADR 0016](0016-ontwikkelingswallet-eigenaarschap-en-toestemming.md) (de wallet), [ADR 0018](0018-enterprise-messaging-patronen-voor-betrouwbare-koppelvlakken.md) (berichtpatronen) en [ADR 0026](0026-leeruitkomst-als-verbindende-sleutel.md) (de leeruitkomst als sleutel).
