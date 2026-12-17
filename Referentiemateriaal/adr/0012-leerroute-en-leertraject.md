# De leerroute bestaat los van een instelling; het leertraject ontstaat binnen de instelling

Datum: 2026-04-13

Status: actief

## Context

[ADR 0006](0006-studentorientatie-trechter-ketenfase.md) beschrijft de oriëntatiefase en [ADR 0008](0008-scope-planning-eerst-intra-instelling.md) zet de uitwerking binnen één instelling voorop. In het [kernteamoverleg over StudentKiest van 13 april 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260413_okx_kernteam_inhoud_uitwerken_studentkiest/summary.md) is besproken hoe de globale leerroute, over instellingen heen, zich verhoudt tot het gedetailleerde leertraject binnen een instelling.

Uit het kernteam kwam de inbreng dat een student een globaal uitgewerkte leerroute moet kunnen hebben, mogelijk voor de rest van zijn leven, waarmee hij bij meerdere scholen kan rondkijken. De leerroute bestaat dan vóór de inschrijving bij een instelling. Het team stemde in: het procesmodel ondersteunt meerdere parallelle trajecten bij verschillende instellingen, elk gevoed vanuit dezelfde leerroute. Het gedetailleerde leertraject (welke dag, welke locatie, welke logistiek) ontstaat pas binnen de instelling; die kan pas op dat niveau plannen als de student "door de poort" is.

## Overwogen opties

- **De leerroute ontstaat pas na inschrijving.** Een eenvoudiger procesmodel, maar de student kan niet rondkijken bij meerdere instellingen, en werken over instellingen heen is onmogelijk.
- **Geen onderscheid tussen leerroute en leertraject.** Eenvoudiger terminologie, maar verwarring over wat over instellingen heen kan en wat per instelling geldt.
- **Een leerroute los van de instelling, en een leertraject binnen de instelling (gekozen).** Maximale flexibiliteit voor de student en consistent met de visie op een leven lang ontwikkelen. Daar staan een complexer informatiemodel tegenover en afstemming over hoe leerroutes federatief worden gedeeld.

## Besluit

De leerroute is in informatiemodel en procesarchitectuur een entiteit die los van een specifieke instelling kan bestaan. Een student kan een leerroute opstellen en daarmee bij één of meer instellingen uitkomen. De leerroute bevat globale leeruitkomsten, een tijdshorizon en randvoorwaarden, maar geen logistieke details.

Het leertraject (gedetailleerde planning, roostering, toewijzing van leeractiviteiten aan periodes en locaties) wordt pas na inschrijving bij een instelling uitgewerkt. Eén leerroute kan leiden tot meerdere parallelle leertrajecten bij verschillende instellingen.

"Leerroute" betekent dus globaal en over instellingen heen; "leertraject" betekent gedetailleerd en binnen een instelling. Specificaties en model gebruiken de termen zo.

## Impact

- Het informatiemodel kent twee onderscheiden entiteiten, leerroute en leertraject, met een relatie van één leerroute naar meerdere leertrajecten.
- De leerroute sluit aan op de ontwikkelingswallet, waar leeruitkomsten en credentials worden bijgehouden ([ADR 0016](0016-ontwikkelingswallet-eigenaarschap-en-toestemming.md)).
- Het studentkeuzesysteem ondersteunt het samenstellen van de globale leerroute.
- Voor jonge studenten op mbo-niveau 1 tot en met 3 is de leerroute vaak impliciet, omdat ouders of begeleiders meebeslissen. Het systeem ondersteunt dan advisering, zo is in het overleg ingebracht.
- De repository volgt deze terminologie nog niet: het informatiemodel kent alleen het objecttype `Nominale Leerroute`, en "leertraject" komt alleen in ADR's en een persona voor. Of het model wordt aangepast of dit besluit herzien, is nog niet besloten.
- Hoe de student binnen een instelling kiest tussen een nominale route en maatwerk, staat in [ADR 0033](0033-keuzegate-nominaal-of-maatwerk-omkeerbaar.md).
- In het ArchiMate-model in de meta-repository zijn leerroute en leertraject onderscheiden informatieobjecten met een expliciete relatie. Scenario's over instellingen heen tonen de leerroute als entiteit buiten de context van één instelling; views binnen één instelling tonen het leertraject.
