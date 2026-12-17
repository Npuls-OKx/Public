# Een resultaat rijpt van beoordeling naar vastgesteld resultaat, bijgehouden in het studentvolgsysteem

Datum: 2026-12-17

Status: actief

## Context

[ADR 0053](0053-studentvolgsysteem-beheert-de-resultaten-en-volgt-de-structuren.md) laat het studentvolgsysteem (SVS) de vastgestelde resultaten beheren en laat open waar een resultaat ontstaat. Een resultaat is een beoordeling tot het is vastgesteld: door een docent bij een formatieve toets, en bij een examen vaak door de examencommissie of een systeem. Vaststellen speelt vooral bij examens. Het informatiemodel kent `Formatieve beoordeling` en `Summatieve beoordeling` als specialisaties van `Toetsgelegenheid resultaat` en `Examengelegenheid resultaat`. Bron: anonieme afstemming met leveranciers.

## Overwogen opties

- **Het SVS maakt en beheert het resultaat vanaf de beoordeling.** Tegen: de docent beoordeelt in het leermanagementsysteem (LMS), en de examinator in de keten examinering; het SVS zou dan een beoordeling bijhouden die elders ontstaat en nog kan wijzigen.
- **Een resultaat rijpt in twee stappen.** De beoordeling ontstaat en wordt bijgehouden waar beoordeeld wordt; het vastgestelde resultaat houdt het SVS bij. Voor: elke stap heeft een maker en een beheerder ([ADR 0048](0048-maker-en-beheerder-van-een-object.md)), en het SVS houdt de vastgestelde resultaten bij.

## Besluit

Een resultaat rijpt van beoordeling naar vastgesteld resultaat.

| Soort | Beoordeling: maker en beheerder | Vastgesteld resultaat |
|---|---|---|
| formatief | LMS | maker LMS, beheerder SVS |
| summatief (examen) | keten examinering (OKE) | maker en beheerder SVS |

Bij een formatieve toets beoordeelt de docent en stelt het resultaat meteen vast; het LMS stuurt het naar het SVS. Formeel vastgelegd is het resultaat zodra het in het SVS staat. Bij een examen beoordeelt de examinator in de keten examinering (OKE); de examencommissie of een systeem stelt vast, en het SVS legt het vastgestelde resultaat vast.

## Impact

- [U3](../../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap) en de beschrijving van het [studentinformatiesysteem](../../Algemeen/Applicatiecomponenten/studentinformatiesysteem.md) leggen alle resultaten bij dat systeem. De beoordeling in het LMS en in de keten examinering spreekt dat tegen tot U3 meegaat.
- In het model is een beoordeling een specialisatie van een resultaat; dit besluit behandelt haar als de stap voor de vaststelling. Of zij een eigen objecttype blijft, is een vraag voor de modelleur; de familie onderwijsresultaat omvat volgens ROSA-KOI vastgelegde en geformaliseerde beoordelingen.
- Open: summatief toetsen buiten het examen, zoals een beoordeling van de beroepspraktijkvorming.
- OKE staat als keten op de hoofdplaat, met het `Toets- en examen afname systeem` en het `Toets- en examenplanning- en inschrijfsysteem` als componenten.
- ArchiMate-model in de meta-repository: de stromen van het LMS en de keten examinering naar het SVS zijn een voorstel voor de hoofdplaat.

### Toetsing

`scripts/check-adr.py` faalt wanneer `Informatie-en-gegevensmodellen/eigenaarschap.json` voor het formatieve of het summatieve resultaat andere stappen of rollen noemt dan de tabel hierboven, of wanneer `Formatieve beoordeling`, `Summatieve beoordeling`, `Formatief resultaat` en `Summatief resultaat` daar een andere maker of beheerder hebben dan de tabel noemt.
