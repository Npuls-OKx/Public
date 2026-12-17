# Een onderwijsverbintenis kent drie fasen: intekening, aanmelding en inschrijving

Datum: 2026-12-17

Status: actief

## Context

Een student verbindt zich op meer momenten aan onderwijs: met een verzoek tot aanbod ([ADR 0015](0015-request-for-offering-haalbaarheidstoets-tussen-sks-en-planning.md)), met een aanmelding en met een inschrijving ([ADR 0014](0014-splitsing-inschrijving-rodkrs-en-studentkeuze-sks.md)). Het informatiemodel kent `Verzoek tot Aanbod / Intekening op specificatie`, `Aanmelding` en `Inschrijving` als losse objecttypen, buiten de familie onderwijsverbintenis.

## Overwogen opties

- **Drie losse objecttypen naast de verbintenis.** De stand in het model. Tegen: de samenhang tussen intekening, aanmelding en inschrijving van dezelfde student op hetzelfde onderwijs is dan nergens vastgelegd.
- **Drie fasen van de onderwijsverbintenis.** Voor: een verbintenis rijpt van intekening naar inschrijving, en elke fase kan in een andere component ontstaan.

## Besluit

Intekening (verzoek tot aanbod), aanmelding en inschrijving zijn fasen van de onderwijsverbintenis, in die volgorde. Elke fase ontstaat in haar eigen component: de intekening in het studentkeuzesysteem, de aanmelding en de inschrijving in de kernregistratie (KRS).

## Impact

- ArchiMate-model in de meta-repository: de drie objecttypen verhuizen naar de familie onderwijsverbintenis, als fase of als subtype. Dat is een voorstel voor de modelleur.
- Open: `Verzoek tot Aanbod / Intekening op specificatie` hangt aan een specificatie, terwijl een verbintenis bij het aanbod hoort ([ADR 0043](0043-verbintenis-hoort-bij-het-aanbod.md)).
- Open: of de aanmelding ontstaat in de voorziening voor centraal aanmelden of in de KRS.

### Toetsing

`scripts/check-adr.py` faalt wanneer `Informatie-en-gegevensmodellen/eigenaarschap.json` voor de onderwijsverbintenis andere fasen, een andere volgorde of andere bronnen noemt, of een fase aan een objecttype hangt dat het informatiemodel niet kent.
