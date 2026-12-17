# Een onderwijsverbintenis kent drie fasen: intekening, aanmelding en inschrijving

Datum: 2026-12-17

Status: actief

## Context

Een student verbindt zich op meer momenten aan onderwijs: met een intekening, met een aanmelding en met een inschrijving. Het informatiemodel kent `Aanmelding` en `Verzoek tot Aanbod / Intekening op specificatie` buiten de begrippenfamilies, en `Inschrijving` in de familie onderwijsverbintenis. Ontwerpkeuze 13 van het [informatiemodel](https://github.com/Npuls-OKx/meta/blob/fe7db93f7f4efac0618f18c2c2425ca8aba4c7ab/architecture/model/informatiemodel/informatiemodel.md) noemt intekenen, aanmelden en inschrijven drie stappen: de aanmelding wordt een inschrijving. Bron: anonieme afstemming met leveranciers.

## Overwogen opties

- **Drie losse objecttypen, waarvan twee buiten de familie onderwijsverbintenis.** De stand in het model. Tegen: de samenhang tussen intekening, aanmelding en inschrijving van dezelfde student op hetzelfde onderwijs ligt dan nergens vast.
- **Drie fasen van de onderwijsverbintenis.** Voor: een verbintenis rijpt van intekening naar inschrijving, en elke fase kan in een andere component ontstaan.

## Besluit

Intekening, aanmelding en inschrijving zijn fasen van de onderwijsverbintenis, in die volgorde. Per fase:

| Fase | Maker | Beheerder |
|---|---|---|
| intekening | studentkeuzesysteem (SKS) | SKS |
| aanmelding | voorziening voor centraal aanmelden, of het aanmeldsysteem van de instelling | dezelfde als de maker |
| inschrijving | kernregistratie (KRS) | KRS |

Welk systeem de aanmelding maakt, hangt af van hoe de instelling is aangesloten. De KRS maakt uit de aanmelding een inschrijving op opleiding tot en met onderwijseenheid en examen ([ADR 0056](0056-krs-beheert-inschrijvingen-tot-en-met-onderwijseenheid-en-examen.md)). Verbintenissen daaronder maken het planningssysteem en het roostersysteem ([ADR 0057](0057-planning-en-rooster-beheren-de-verbintenissen-onder-de-onderwijseenheid.md)).

## Impact

- [U3](../../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap) legt alle verbintenissen bij het studentinformatiesysteem. De intekening bij het SKS en de aanmelding bij het aanmeldsysteem spreken dat tegen tot U3 meegaat.
- De intekening hangt aan grofmazig aanbod ([ADR 0060](0060-intekening-hangt-aan-aanbod-verzoek-tot-aanbod-is-vraaggestuurd.md)).
- Open: of de fasen toestanden van een object zijn of eigen objecten die elkaar opvolgen. Ontwerpkeuze 13 en [ADR 0048](0048-maker-en-beheerder-van-een-object.md) lezen de aanmelding als een eigen object dat een inschrijving wordt.
- Open: de naam van het aanmeldsysteem van de instelling als component.
- ArchiMate-model in de meta-repository: `Aanmelding` en het intekenobject krijgen een plek in de familie onderwijsverbintenis, als fase of als subtype. Dat is een voorstel voor de modelleur.

### Toetsing

`scripts/check-adr.py` faalt wanneer `Informatie-en-gegevensmodellen/eigenaarschap.json` voor de onderwijsverbintenis andere fasen, een andere volgorde of een andere maker of beheerder noemt, of een fase aan een objecttype hangt dat het informatiemodel niet kent.
