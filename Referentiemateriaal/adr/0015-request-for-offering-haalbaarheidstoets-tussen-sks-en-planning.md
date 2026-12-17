# Een verzoek tot aanbod (Request for Offering) toetst de haalbaarheid tussen keuze en planning

Datum: 2026-04-20

Status: actief

## Context

In het [kernteamoverleg over studentkeuze, roostering, planning en proofs of concept van 17 april 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260417_okx_kernteam_inhoud_uitwerken_studentkeuze_roostering_planning_pocs/summary.md) is een processtap benoemd: het verzoek tot aanbod, Request for Offering (RFO). Een student, of het studentkeuzesysteem (SKS), dient op basis van leerroute of leervraag een verzoek in. De planner of de planningscomponent toetst de haalbaarheid op schaarse middelen, zoals ruimte, docenten en tijdsloten, vóórdat er sprake is van plaatsing.

Een keuze van de student, zeker bij maatwerk en iteratieve keuze, betekent niet vanzelf dat de instelling de capaciteit heeft om haar te realiseren. Zonder haalbaarheidstoets worden keuzes als plaatsbaar verondersteld, of moet de planning alle keuzelogica opvangen, of krijgt de student pas laat terugkoppeling op een onrealistische combinatie.

## Overwogen opties

- **Direct plaatsen op basis van de keuze.** Conceptueel eenvoudig, met minder stappen, maar schaarste en roosterbeperkingen worden genegeerd; dat geeft teleurstelling en herstelwerk, en planning blust achteraf brandjes.
- **Planning beslist impliciet, zonder expliciet verzoek.** Minder modellering, maar ondoorzichtig, lastig te specificeren en te testen, en moeilijk te hergebruiken tussen instellingen en leveranciers.
- **Volledig automatisch plaatsen met een optimalisator, zonder interactie met een planner.** Op termijn mogelijk efficiënt, maar het vraagt hoge datakwaliteit en volwassen beperkingen; niet realistisch als MVP, met het risico van onverklaarbare beslissingen.
- **Het verzoek tot aanbod als expliciete processtap (gekozen).** Een heldere stap en verantwoordelijkheid in de keten, die iteratieve keuze ondersteunt en aansluit bij planning binnen één instelling ([ADR 0008](0008-scope-planning-eerst-intra-instelling.md)). Het vraagt expliciete koppelvlakken en definities voor verzoek en antwoord.

## Besluit

Het OKx-proces bevat een expliciete stap, het verzoek tot aanbod, als brug tussen studentkeuze en planning en roostering:

![Request for Offering: het SKS vertaalt de keuze van de student naar een verzoek, planning toetst de haalbaarheid en het SKS toont het resultaat](../../Algemeen/src/diagrammen/architectuurbesluiten/request-for-offering-tussen-sks-en-planning.png)

1. Het SKS start het verzoek op basis van leerroute of leervraag en de gekozen leeractiviteiten ([ADR 0011](0011-keuzeniveau-leeractiviteit.md)).
2. De planning toetst de haalbaarheid op schaarse middelen en planningsbeperkingen, zoals beschikbaarheid, doorlooptijd en horizon, en belastbaarheid in SBU of EC waar dat relevant is ([ADR 0004](0004-leeruitkomsten-sbu-ec-logistieke-containergrootte.md)).
3. De planning meldt de uitkomst terug aan het SKS als ten minste acceptatie, afwijzing of een alternatief voorstel, bijvoorbeeld een andere periode, locatie of variant, zodat de student zijn route of keuzes kan bijstellen.

Dit besluit legt het patroon in proces en informatiemodel vast. De technische vorm, zoals API of gebeurtenissen en synchroon of asynchroon, volgt in de koppelvlakspecificaties.

## Impact

- Tussen keuze en plaatsing komt een herkenbare stap, bruikbaar bij nominale routes met weinig variatie en bij maatwerk met veel combinaties.
- Een verzoek heeft ten minste nodig: de context van student en route (pseudoniem of identificerend, afhankelijk van de fase), de gewenste leeractiviteiten, randvoorwaarden (criteria en trechterparameters) en de gewenste tijdshorizon. Het antwoord bevat een status met motivatie, en eventueel alternatieven.
- De haalbaarheidstoets kan in eerste instantie binnen één instelling worden ingericht.
- In het ArchiMate-model in de meta-repository komen de processtap "Request for Offering" en de informatieobjecten "OfferingRequest" en "OfferingResponse", met een expliciete relatie van het SKS naar planning en de terugkoppeling.
