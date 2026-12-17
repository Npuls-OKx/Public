# Een koppeling is de informatiestroom tussen twee componenten; een koppelvlak is alles wat één component raakt

Datum: 2026-07-23

Status: actief

## Context

Bij het uitwerken van de eerste koppelingspecificatie, van onderwijscatalogus naar planning, en van de payloadspecificaties bleek de term "koppelvlak" op twee manieren gebruikt te worden: voor de gestandaardiseerde informatiestroom tussen twee componenten, en voor de technische aansluiting van één component. De AMIGO-ladder (informatiestroom, koppeling, koppelvlak) in de [werkwijze van de meta-repository](https://github.com/Npuls-OKx/meta/blob/fe7db93f7f4efac0618f18c2c2425ca8aba4c7ab/.agents/skills/amigo-aanpak/SKILL.md) maakte dat onderscheid al deels, maar de documenten en mapnamen niet.

## Overwogen opties

- **"Koppelvlak" blijven gebruiken voor beide betekenissen.** Afgewezen: het geeft spraakverwarring zodra een component meerdere koppelingen heeft.
- **Twee termen, koppeling en koppelvlak (gekozen).**

## Besluit

Een **koppeling** is de gestandaardiseerde informatiestroom tussen twee referentiecomponenten, zoals onderwijscatalogus naar planning en roostering, onderwijscatalogus naar studentinformatiesysteem, of onderwijscatalogus naar leermanagementsysteem. Een **koppelingspecificatie** beschrijft die koppeling: procesbeeld, interactiepatronen, conceptueel informatiemodel, sequentiediagrammen, payloadspecificaties en endpoints.

Een **koppelvlak** is de verzameling van alle koppelingspecificaties, endpoints en operaties die één component raken. Het koppelvlak van de onderwijscatalogus is dus de optelsom van de koppelingen naar planning en roostering, naar het studentinformatiesysteem, naar het leermanagementsysteem, enzovoort.

## Impact

- Documenten die één koppeling beschrijven, heten koppelingspecificatie, niet koppelvlakspecificatie. `scripts/check-adr.py` toetst dat voor de pagina's in `Koppelvlakspecificaties/<keten>/Koppelingen/`.
- De AMIGO-werkwijze in de meta-repository hanteert dezelfde definities.
- De interfacespecificatie per component (AMIGO-stap 6) voegt de koppelingspecificaties samen tot het koppelvlak van dat component.
- Hoe de documenten over koppelingen in mappen zijn ingedeeld, stond in [ADR 0042](0042-documentindeling-per-koppeling.md); dat besluit is vervallen.
- In het ArchiMate-model in de meta-repository zijn er koppelvlakviews per component, zoals `Koppelvlak: Onderwijscatalogus (obv 1.7)`.
