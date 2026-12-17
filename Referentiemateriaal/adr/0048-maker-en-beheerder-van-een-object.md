# Een object heeft een maker en een beheerder

Datum: 2026-12-17

Status: actief

## Context

[U3](../../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap) kent een bezitter per resource: de enige bron, die een wijziging meldt en de resource levert. Een object ontstaat vaak in een andere component dan waar het daarna wordt bijgehouden. Een toetsresultaat kan ontstaan in het leermanagementsysteem (LMS) of een toetsapplicatie, en wordt bijgehouden in het studentvolgsysteem (SVS). Daarvoor zijn twee termen nodig. Bron: anonieme afstemming met leveranciers.

## Overwogen opties

- **Een bezitter per object.** De stand in U3. Tegen: de component waar een object ontstaat, valt dan weg uit de beschrijving, en de herkomst is niet te volgen.
- **Twee rollen: maker en beheerder.** Voor: herkomst en bijhouden liggen elk bij een benoemde component. Tegen: twee termen naast de bestaande rollen aanbieder en afnemer van een koppelvlakdienst.

## Besluit

Elk object heeft een maker en een beheerder.

| Rol | Betekenis |
|---|---|
| maker | de component waar het object ontstaat |
| beheerder | de component die het object bijhoudt en als enige wijzigt; de bron uit U3 |

Maakt een component uit een object een nieuw object, dan is zij maker van het nieuwe object; het eerste blijft bij zijn beheerder. De kernregistratie (KRS) maakt uit een aanmelding een inschrijving; de aanmelding blijft bij het systeem dat haar maakte.

Bij een specialisatie bepaalt het meest specifieke objecttype de maker en de beheerder. Maker en beheerder zijn vaak dezelfde component. Wie een object wil laten wijzigen, vraagt dat aan bij de beheerder. Aanbieder en afnemer blijven de rollen per koppelvlakdienst: de beheerder biedt zijn objecten aan, zelf of via een component die ze verspreidt, zoals de onderwijscatalogus ([ADR 0059](0059-catalogus-vraagt-een-wijziging-aan-bij-de-curriculum-ontwerptool.md)).

## Impact

- U3 noemt een bezitter. Tot U3 meegaat, spreekt het dit besluit tegen.
- [ADR 0049](0049-curriculum-ontwerptool-maakt-en-beheert-de-onderwijsspecificaties.md) tot en met [ADR 0061](0061-resultaat-rijpt-van-beoordeling-naar-vastgesteld-resultaat.md) gebruiken deze rollen.
- Open: de maker van een deel van de objecttypen. In `Informatie-en-gegevensmodellen/eigenaarschap.json` staat die maker leeg. De maker volgt later uit de regeltabel van de leerroute-uitwerking.
- Open: worden stappen in het logisch of technisch gegevensmodel toestanden van een object ([ADR 0054](0054-aanbod-rijpt-van-catalogus-via-planning-naar-rooster.md), [ADR 0055](0055-verbintenis-ontstaat-in-drie-stappen-intekening-aanmelding-inschrijving.md)), dan beheert elke component de gegevens die haar stap toevoegt, en wordt de betekenis van beheerder aangescherpt.
- Open: deze rollen naast de termen in ROSA en MORA leggen, en ze opnemen in de begrippenlijst.
- ArchiMate-model in de meta-repository: geen wijziging.

### Toetsing

`Informatie-en-gegevensmodellen/eigenaarschap.json` draagt per objecttype een `beheerder` en, waar besloten, een `maker`, elk een component uit de lijst `componenten`. `scripts/check-adr.py` faalt bij een objecttype zonder beheerder, bij een onbekende component of bij een ander veld.
