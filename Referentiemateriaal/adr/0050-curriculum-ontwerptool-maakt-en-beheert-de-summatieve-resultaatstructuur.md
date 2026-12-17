# De curriculum-ontwerptool maakt en beheert de summatieve resultaatstructuur

Datum: 2026-12-17

Status: actief

## Context

De summatieve resultaatstructuur legt vast welke resultaten samen een leeruitkomst afdekken, gewogen volgens het examenplan ([ADR 0022](0022-resultaatbegrippen-conform-rosa-koi.md)). [ADR 0009](0009-sks-svs-rollenverdeling-keuze-vs-resultaat-voortgang.md) laat het studentvolgsysteem (SVS) de structuren volgen "uit de koppeling met de catalogus". Bron: anonieme afstemming met leveranciers.

## Overwogen opties

- **De onderwijscatalogus beheert de structuur.** De stand in de koppelvlakspecificatie bijsturen. Tegen: de structuur ontstaat in het curriculumontwerp, samen met de specificaties die zij afdekt.
- **Het SVS maakt de structuur.** Tegen: het SVS vult de structuur met resultaten; het ontwerp ligt bij de curriculum-ontwerptool ([ADR 0053](0053-studentvolgsysteem-beheert-de-resultaten-en-volgt-de-structuren.md)).
- **De curriculum-ontwerptool (CO) maakt en beheert de structuur.** Voor: specificatie en summatieve structuur ontstaan in hetzelfde ontwerp en houden dezelfde beheerder ([ADR 0049](0049-curriculum-ontwerptool-maakt-en-beheert-de-onderwijsspecificaties.md)).

## Besluit

De CO maakt en beheert de summatieve resultaatstructuur, het examenplan en de wegingen: `Summatieve resultaat structuur`, `Examenplan`, `Examenonderdeel weging`, `Toetsonderdeel weging` en `Summatief Afrondingscriterium`.

## Impact

- Het SVS en het leermanagementsysteem (LMS) halen de summatieve structuur op bij de onderwijscatalogus, die het ontwerp van de CO verspreidt ([ADR 0048](0048-maker-en-beheerder-van-een-object.md)).
- `Examenplan` staat in het model buiten de scope van de uitwisseling, en ontwerpkeuze 10 van het [informatiemodel](https://github.com/Npuls-OKx/meta/blob/fe7db93f7f4efac0618f18c2c2425ca8aba4c7ab/architecture/model/informatiemodel/informatiemodel.md) noemt het het document dat de examencommissie vaststelt. Dit besluit legt de maker en beheerder vast zonder het examenplan in de uitwisseling te brengen.
- `Toetsonderdeel weging` hangt in het model ook onder de formatieve structuur. Een weging in een formatieve structuur maakt het LMS ([ADR 0052](0052-leermanagementsysteem-maakt-de-formatieve-resultaatstructuur.md)); of dat een eigen objecttype vraagt, is een vraag voor de modelleur.
- Open: de maker en beheerder van `Persoonlijke ontwikkeling`, in de familie resultaatstructuur.
- ArchiMate-model in de meta-repository: geen wijziging.

### Toetsing

`scripts/check-adr.py` faalt wanneer een objecttype uit het besluit in `Informatie-en-gegevensmodellen/eigenaarschap.json` een andere maker of beheerder heeft dan CO.
