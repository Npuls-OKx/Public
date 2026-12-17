# Een intekening is een verzoek tot aanbod en hangt aan grofmazig aanbod

Datum: 2026-12-17

Status: actief

## Context

Het informatiemodel kent een objecttype `Verzoek tot Aanbod / Intekening op specificatie`. Het is "Input voor" vanuit de specificaties en "Leidt tot" het aanbod. [ADR 0015](0015-request-for-offering-haalbaarheidstoets-tussen-sks-en-planning.md) gebruikt het verzoek tot aanbod om een vraag van de student te toetsen bij het planningssysteem. Een verbintenis hoort bij het aanbod ([ADR 0043](0043-verbintenis-hoort-bij-het-aanbod.md)), en de intekening is de eerste stap van de verbintenis ([ADR 0055](0055-verbintenis-ontstaat-in-drie-stappen-intekening-aanmelding-inschrijving.md)). Bron: anonieme afstemming met leveranciers.

## Overwogen opties

- **Intekening en verzoek tot aanbod als twee begrippen.** Voor: een vraag op een specificatie en een plaatsing op aanbod liggen apart. Tegen: in de praktijk is het een handeling van de student, en het model draagt al een objecttype.
- **Een begrip, aan de specificatie.** De stand in het model en in ontwerpkeuze 13 van het [informatiemodel](https://github.com/Npuls-OKx/meta/blob/fe7db93f7f4efac0618f18c2c2425ca8aba4c7ab/architecture/model/informatiemodel/informatiemodel.md). Tegen: een verbintenis hangt dan aan een specificatie, in strijd met ADR 0043.
- **Een begrip, aan grofmazig aanbod.** Voor: de intekening hoort als verbintenis bij het aanbod, en leidt als verzoek tot gepland aanbod; zo werkt vraaggestuurd plannen.

## Besluit

Een intekening is een verzoek tot aanbod. De student tekent in op grofmazig aanbod, en de intekening leidt tot gepland aanbod ([ADR 0054](0054-aanbod-rijpt-van-catalogus-via-planning-naar-rooster.md)).

## Impact

- ADR 0015 blijft gelden: het planningssysteem toetst het verzoek op haalbaarheid.
- Ontwerpkeuze 13 en de begrippenlijst laten intekenen ook op de specificatie toe. Tot die tekst meegaat, spreken zij dit besluit tegen.
- ArchiMate-model in de meta-repository: het objecttype blijft een geheel. De relatie "Input voor" vanuit de specificaties wordt een relatie vanuit het grofmazig aanbod, en de naam van het objecttype gaat mee. Dat is een voorstel voor de modelleur.

### Toetsing

Open: `scripts/check-adr.py` meldt dit besluit tot het informatiemodel de intekening aan aanbod verbindt. Dan wordt het een regel: de intekening heeft alleen relaties met aanbod.
