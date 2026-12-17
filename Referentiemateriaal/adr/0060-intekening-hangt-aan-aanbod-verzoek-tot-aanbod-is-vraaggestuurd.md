# Een intekening hangt aan grofmazig aanbod

Datum: 2026-12-17

Status: actief

## Context

Het informatiemodel kent een objecttype `Verzoek tot Aanbod / Intekening op specificatie`. Het is "Input voor" vanuit de specificaties en "Leidt tot" het aanbod. Daarin vallen twee begrippen samen: het verzoek tot aanbod uit [ADR 0015](0015-request-for-offering-haalbaarheidstoets-tussen-sks-en-planning.md), waarmee een vraag van de student tot nieuw aanbod leidt, en de intekening, de eerste fase van de verbintenis ([ADR 0055](0055-verbintenis-kent-fasen-intekening-aanmelding-inschrijving.md)). Een verbintenis hoort bij het aanbod ([ADR 0043](0043-verbintenis-hoort-bij-het-aanbod.md)). Bron: anonieme afstemming met leveranciers.

## Overwogen opties

- **De intekening hangt aan de specificatie.** De stand in het model, en in ontwerpkeuze 13 van het [informatiemodel](https://github.com/Npuls-OKx/meta/blob/fe7db93f7f4efac0618f18c2c2425ca8aba4c7ab/architecture/model/informatiemodel/informatiemodel.md): intekenen kan op de specificatie en op aanbod in elke fase. Tegen: een verbintenis hangt dan aan een specificatie, in strijd met ADR 0043.
- **De intekening hangt aan grofmazig aanbod.** Voor: de intekening is een fase van de verbintenis en hoort bij het aanbod, zoals ADR 0043 vraagt.

## Besluit

Een student tekent in op grofmazig aanbod.

## Impact

- Het verzoek tot aanbod blijft het mechanisme uit ADR 0015 voor vraaggestuurd werken: een vraag op een specificatie die tot aanbod leidt.
- Ontwerpkeuze 13 en de definitie in de begrippenlijst laten intekenen ook op de specificatie toe. Tot die tekst meegaat, spreken zij dit besluit tegen.
- ArchiMate-model in de meta-repository: `Verzoek tot Aanbod / Intekening op specificatie` splitst in een intekening aan het aanbod en een verzoek tot aanbod aan de specificatie. Dat is een voorstel voor de modelleur. Tot die splitsing verwijst de fase intekening in `Informatie-en-gegevensmodellen/eigenaarschap.json` naar het bestaande objecttype.
- Open: beide begrippen met een definitie in de begrippenlijst.

### Toetsing

Open: `scripts/check-adr.py` meldt dit besluit tot het informatiemodel een intekening kent die aan aanbod hangt. Dan wordt het een regel: de intekening heeft alleen relaties met aanbod.
