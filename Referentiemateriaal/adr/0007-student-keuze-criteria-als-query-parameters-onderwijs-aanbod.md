# Keuzecriteria van de student zijn gestructureerde queryparameters op de vraag naar aanbod

Datum: 2026-03-31

Status: actief

## Context

Zonder afbakening van de queryparameters op de vraag naar aanbod raken studenten en systemen overweldigd door de schaal van modulair aanbod. Tegelijk moet de keten genoeg structuur bieden om aanbod te matchen op leeruitkomsten, planning en kwalificatie of instroom.

In het [kernteamoverleg over de kaderstelling van studentkeuze en criteria van 31 maart 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260331_okx_kernteam_inhoud_uitwerken_kaderstelling_student_keuze_criteria/summary.md) zijn trechters genoemd: geografische reikwijdte (bijvoorbeeld een regio), bekostiging en budget, tijd en planningshorizon (beschikbaarheid, doorlooptijd), kwalificatie- en instroomeisen, en uitstroomniveau of type leeruitkomst. Ook contenttype, zoals fysiek of digitaal, kwam aan bod. Deze criteria vormen de brug tussen de oriëntatie uit [ADR 0006](0006-studentorientatie-trechter-ketenfase.md) en de onderwijscatalogus als bron.

Uniforme definities van leeruitkomsten over instellingen heen blijven kritisch voor automatisering, zo staat in het verslag. Dit besluit gaat uit van voortschrijdende standaardisatie, en van studielast als logistieke maat ([ADR 0004](0004-leeruitkomsten-sbu-ec-logistieke-containergrootte.md)).

## Overwogen opties

- **Alleen vrije tekst zoeken in de catalogus.** Eenvoudig te bouwen, maar zonder betrouwbare logistiek en planning, en zonder borging van instroomeisen.
- **Vaste menu's per instelling, zonder sectorale afspraak.** Snel lokaal, maar niet uitwisselbaar tussen ketenpartijen.
- **Gestandaardiseerde trechterparameters als queryparameters op koppelvlakken, gekoppeld aan de catalogus (gekozen).** Ondersteunt de oriëntatie en aggregatie over de sector, zoals besproken rond Edubroker. De kwaliteit van de data en ontbrekende metadata bij het aanbod blijven een risico.

## Besluit

OKx-specificaties en het informatiemodel kunnen de genoemde categorieën keuzecriteria dragen als gestructureerde queryparameters op de vraag naar aanbod, niet alleen als vrije tekst. Een minimumset wordt in MVP's afgesproken. De parameters zijn samen te stellen, bijvoorbeeld regio en horizon en instroom tegelijk; cardinaliteit en standaardwaarden volgen in de technische uitwerking van de koppelvlakken. Elk criterium is herleidbaar naar wat in de metadata van de catalogus en in de uitwerking van de leeruitkomsten beschikbaar moet zijn.

## Impact

- Beheerders van catalogi leveren de metadata die deze queryparameters ondersteunen; OKx beschrijft de minimumset in de koppelvlakspecificaties.
- Een koppeling met werkgevers of UWV, genoemd in het overleg, blijft optioneel en valt buiten dit besluit, behalve waar die sets van leeruitkomsten raakt.
- Welk systeem de leervraag naar deze parameters vertaalt, staat in [ADR 0029](0029-sks-vertaalt-leervraag-naar-queryparameters.md).
- In het ArchiMate-model in de meta-repository komen informatie-elementen voor queryparameters en de vraag naar aanbod, met hun relatie tot aanbod, curriculumonderdeel en leeruitkomst. In de applicatielaag worden de relaties expliciet waar SKS en catalogus elkaar bevragen.
