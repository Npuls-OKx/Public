# Studentoriëntatie is een eigen ketenfase, met een trechter naar leeruitkomsten

Datum: 2026-03-31

Status: actief

## Context

Zonder bewuste stap vóór een brede vraag naar onderwijsaanbod lopen student en keten vast op onbeheersbare resultaten uit de catalogus, in het overleg omschreven als "tienduizenden modules", en op vage leervragen die niet te matchen zijn met gestandaardiseerd aanbod.

In het [kernteamoverleg over de kaderstelling van studentkeuze en criteria van 31 maart 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260331_okx_kernteam_inhoud_uitwerken_kaderstelling_student_keuze_criteria/summary.md) is de studentoriëntatie benoemd als de fase waarin de student een leervraag articuleert en die vertaalt naar leeruitkomsten en parameters die het onderwijs kan verwerken. De student definieert die niet vrij in eigen woorden; de leervraag wordt gedistilleerd naar termen die in sector en catalogus voorkomen. De oriëntatie werkt als een trechter op de vraag naar aanbod: de vertaalde leervraag levert queryparameters op die over de koppelvlakken naar de onderwijscatalogus worden meegegeven.

[ADR 0005](0005-student-keuze-systeem-zelfstandige-referentiecomponent.md) positioneert het SKS; dit besluit beschrijft het procespatroon (oriëntatie, keuze, inschrijving en planning) dat in model en koppelvlakken herkenbaar moet zijn.

## Overwogen opties

- **Geen aparte oriëntatiefase, direct een brede query op de catalogus.** Minder stappen in de gebruikersinterface, maar een overmaat aan resultaten en geen vertaling van een vage vraag naar de standaard.
- **Alleen marketing en gebruikerservaring, zonder ketenmodel.** Snel te communiceren, maar zonder afdwingbare interoperabiliteit tussen instellingen.
- **Oriëntatie als gemodelleerde fase, met een trechter via queryparameters naar leeruitkomsten en criteria (gekozen).** Sluit aan bij de doelen van Npuls en OKx; de afstemming met een sectorstandaard voor leeruitkomsten blijft een randvoorwaarde.

## Besluit

Studentoriëntatie is een eigen fase in de OKx-keten. Vóór inschrijving en vóór een brede vraag naar aanbod in de onderwijscatalogus wordt de leervraag vertaald naar gestandaardiseerde leeruitkomsten en randvoorwaarden, zoals geografische reikwijdte, tijd en planningshorizon, beschikbaarheid, en instroom of kwalificatie. Die vertaling levert queryparameters op die als trechter werken op de koppelvlakken naar de catalogus ([ADR 0007](0007-student-keuze-criteria-als-query-parameters-onderwijs-aanbod.md)).

Eigen ad-hoc leeruitkomsten van de student zijn niet de enige bron: de keten helpt de leervraag te mappen naar het gedeelde begrippenkader van de instellingen, inclusief de omvang in SBU of EC waar dat van toepassing is ([ADR 0004](0004-leeruitkomsten-sbu-ec-logistieke-containergrootte.md)).

## Impact

- Instellingen stemmen het articuleren van de leervraag en de queryparameters op de koppelvlakken op elkaar af; leveranciers krijgen duidelijke grenzen tussen de stromen voor oriëntatie, keuze en inschrijving.
- Procesdiagrammen en MOKA-views houden naamgeving en volgorde van de fasen consistent met dit besluit.
- Of de oriëntatie anoniem kan verlopen, staat in [ADR 0028](0028-orientatie-mag-anoniem.md).
- In het ArchiMate-model in de meta-repository krijgt de studentoriëntatie een eigen proces of fase, met relaties naar de vraag naar aanbod (inclusief queryparameters) en naar leeruitkomsten. Informatieobjecten zijn de leervraag, de gemapte leeruitkomsten, de queryparameters als uitkomst van de oriëntatie, en de oriëntatiecontext. MOKA-koppelvlakspecificatieviews en ketenviews worden in samenspraak bijgewerkt.
