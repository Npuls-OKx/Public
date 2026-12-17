# Een resultaat rijpt van beoordeling naar vastgesteld resultaat, vastgesteld in het studentvolgsysteem

Datum: 2026-12-17

Status: actief

## Context

[ADR 0053](0053-studentvolgsysteem-beheert-de-resultaten-en-volgt-de-structuren.md) laat het studentvolgsysteem (SVS) de resultaten beheren, maar zegt niet waar een resultaat ontstaat. Het informatiemodel kent `Formatieve beoordeling` en `Summatieve beoordeling` naast `Formatief resultaat` en `Summatief resultaat`. Een resultaat is een beoordeling tot het is vastgesteld: door een docent bij een formatieve toets, en bij een examen vaak door de examencommissie of een systeem. De vraag komt uit afstemming met leveranciers, die hier anoniem blijft.

## Overwogen opties

- **Het SVS maakt en beheert het resultaat vanaf de beoordeling.** Tegen: de docent beoordeelt in het LMS en de examinator in de examineringsketen; het SVS zou dan een beoordeling bijhouden die elders ontstaat en nog kan wijzigen.
- **Een resultaat rijpt in twee stappen.** De beoordeling ontstaat en wordt bijgehouden waar beoordeeld wordt; het vastgestelde resultaat ontstaat in het SVS. Voor: elke stap heeft een maker en een beheerder ([ADR 0048](0048-maker-en-beheerder-van-een-object.md)), en het SVS houdt alleen vastgestelde resultaten bij.

## Besluit

Een resultaat rijpt van beoordeling naar vastgesteld resultaat.

| Soort | Beoordeling: maker en beheerder | Vastgesteld resultaat: maker en beheerder |
|---|---|---|
| formatief | LMS. De docent beoordeelt en mag meteen vaststellen; het LMS legt de beoordeling vast en stuurt haar naar het SVS | SVS |
| summatief (examen) | het systeem in de examineringsketen (OKE) | SVS (studentinformatiesysteem), na vaststelling door de examencommissie of een systeem |

## Impact

- ADR 0053 geldt voor het vastgestelde resultaat; de beoordeling valt onder dit besluit.
- ArchiMate-model in de meta-repository: de stromen van LMS en examineringsketen naar het SVS zijn een voorstel voor de hoofdplaat.
- Open: de aansluiting op de OKE-keten, die de examinering beschrijft.

### Toetsing

`scripts/check-adr.py` faalt wanneer `Informatie-en-gegevensmodellen/eigenaarschap.json` voor het formatieve of het summatieve resultaat andere stappen of makers noemt dan in de tabel hierboven, of wanneer `Formatieve beoordeling` en `Summatieve beoordeling` een andere maker of beheerder hebben dan LMS en OKE.
