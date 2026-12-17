# Een intekening hangt aan grofmazig aanbod; het verzoek tot aanbod is het mechanisme voor vraaggestuurd werken

Datum: 2026-12-17

Status: actief

## Context

Het informatiemodel kent een objecttype `Verzoek tot Aanbod / Intekening op specificatie`. Het is "Input voor" vanuit de specificaties en "Leidt tot" het aanbod. Daarmee vallen twee dingen samen: het verzoek tot aanbod uit [ADR 0015](0015-request-for-offering-haalbaarheidstoets-tussen-sks-en-planning.md), waarmee een vraag van de student tot nieuw aanbod leidt, en de intekening, de eerste fase van de verbintenis ([ADR 0055](0055-verbintenis-kent-fasen-intekening-aanmelding-inschrijving.md)). Een verbintenis hoort bij het aanbod ([ADR 0043](0043-verbintenis-hoort-bij-het-aanbod.md)). De vraag komt uit afstemming met leveranciers, die hier anoniem blijft.

## Overwogen opties

- **Een objecttype voor beide, aan de specificatie.** De stand in het model. Tegen: een verbintenis hangt dan aan een specificatie, in strijd met ADR 0043, en het vraaggestuurde mechanisme is niet te onderscheiden van een gewone intekening.
- **Twee begrippen.** De intekening hangt aan grofmazig aanbod en is een fase van de verbintenis. Het verzoek tot aanbod vertrekt vanaf de specificatie en leidt tot aanbod; het is het mechanisme voor vraaggestuurd werken. Voor: elk begrip heeft een eigen plek, en ADR 0043 blijft gelden.

## Besluit

Een student tekent in op grofmazig aanbod. Die intekening is de eerste fase van de onderwijsverbintenis. Het verzoek tot aanbod is een eigen begrip: het mechanisme waarmee een vraag op een specificatie tot aanbod leidt, voor vraaggestuurd werken.

## Impact

- ArchiMate-model in de meta-repository: `Verzoek tot Aanbod / Intekening op specificatie` splitst in een intekening aan het aanbod en een verzoek tot aanbod aan de specificatie. Dat is een voorstel voor de modelleur.
- Tot die splitsing verwijst de fase intekening in `Informatie-en-gegevensmodellen/eigenaarschap.json` naar het bestaande objecttype.
- De begrippenlijst krijgt beide begrippen met een definitie.

### Toetsing

Open: `scripts/check-adr.py` meldt dit besluit tot het informatiemodel een intekening kent die aan aanbod hangt. Dan wordt het een regel: de intekening heeft een relatie met een aanbod en geen relatie met een specificatie.
