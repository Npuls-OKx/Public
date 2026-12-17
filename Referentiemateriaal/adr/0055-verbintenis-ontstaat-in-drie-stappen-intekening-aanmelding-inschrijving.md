# Een onderwijsverbintenis ontstaat in drie stappen: intekening, aanmelding en inschrijving

Datum: 2026-12-17

Status: actief

## Context

Een student verbindt zich op meer momenten aan onderwijs: met een intekening, met een aanmelding en met een inschrijving. Het informatiemodel kent `Verzoek tot Aanbod / Intekening op specificatie` en `Aanmelding` buiten de begrippenfamilies, en `Inschrijving` in de familie onderwijsverbintenis. Ontwerpkeuze 13 van het [informatiemodel](https://github.com/Npuls-OKx/meta/blob/fe7db93f7f4efac0618f18c2c2425ca8aba4c7ab/architecture/model/informatiemodel/informatiemodel.md) noemt intekenen, aanmelden en inschrijven drie stappen: de aanmelding wordt een inschrijving. Bron: anonieme afstemming met leveranciers.

## Overwogen opties

- **Drie losse objecttypen zonder vastgelegde volgorde.** De stand in het model. Tegen: de samenhang tussen intekening, aanmelding en inschrijving van dezelfde student op hetzelfde onderwijs ligt dan nergens vast.
- **Drie stappen die elkaar opvolgen, elk met een eigen maker en beheerder.** Voor: elke stap ontstaat in de component waar zij in de praktijk ontstaat, en [ADR 0048](0048-maker-en-beheerder-van-een-object.md) geeft de overgang: wie uit een object een nieuw object maakt, is maker van het nieuwe.

## Besluit

Een onderwijsverbintenis ontstaat in drie stappen die elkaar opvolgen: intekening, aanmelding en inschrijving. Per stap:

| Stap | Maker | Beheerder |
|---|---|---|
| intekening | studentkeuzesysteem (SKS) | SKS |
| aanmelding | Voorziening Centraal Aanmelden (CAMBO), of het aanmeldsysteem van de instelling | dezelfde als de maker |
| inschrijving | kernregistratie (KRS) | KRS |

Welk systeem de aanmelding maakt, hangt af van hoe de instelling is aangesloten. De KRS maakt uit de aanmelding een inschrijving op opleiding tot en met onderwijseenheid en examen ([ADR 0056](0056-krs-beheert-inschrijvingen-tot-en-met-onderwijseenheid-en-examen.md)). Verbintenissen daaronder maken het planningssysteem en het roostersysteem ([ADR 0057](0057-planning-en-rooster-beheren-de-verbintenissen-onder-de-onderwijseenheid.md)).

## Impact

- [U3](../../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap) legt alle verbintenissen bij het studentinformatiesysteem. De intekening bij het SKS en de aanmelding bij het aanmeldsysteem spreken dat tegen tot U3 meegaat.
- De intekening is het verzoek tot aanbod ([ADR 0060](0060-intekening-is-verzoek-tot-aanbod-op-grofmazig-aanbod.md)).
- Open: hoe de stappen in het logisch en het technisch gegevensmodel (MIM 3 en 4) vorm krijgen: als verbintenissen met een status, of als eigen objecten die naar elkaar verwijzen.
- ArchiMate-model in de meta-repository: geen wijziging; de volgorde van de stappen volgt de relaties `Aanmelding` `wordt` `Inschrijving` die er al staan.

### Toetsing

`scripts/check-adr.py` faalt wanneer `Informatie-en-gegevensmodellen/eigenaarschap.json` voor de onderwijsverbintenis andere stappen, een andere volgorde of een andere maker of beheerder noemt, of een stap aan een objecttype hangt dat het informatiemodel niet kent.
