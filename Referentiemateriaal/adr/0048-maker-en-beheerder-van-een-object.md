# Een object heeft een maker en een beheerder

Datum: 2026-12-17

Status: actief

## Context

[U3](../../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap) kent een bezitter per resource: de enige bron, die een wijziging meldt en de resource levert. De vraag komt uit afstemming met leveranciers, die hier anoniem blijft. Een object ontstaat vaak in een andere component dan waar het daarna wordt bijgehouden. Een toetsresultaat kan ontstaan in het leermanagementsysteem of een toetsapplicatie, en wordt bijgehouden in het studentvolgsysteem. Een term dekt die twee niet.

## Overwogen opties

- **Een bezitter per object.** De stand in U3. Tegen: de component waar een object ontstaat, valt dan weg uit de beschrijving, en de herkomst is niet te volgen.
- **Twee rollen: maker en beheerder.** Voor: herkomst en bijhouden liggen elk bij een benoemde component. Tegen: twee termen naast de bestaande rollen aanbieder en afnemer van een koppelvlakdienst.

## Besluit

Elk object heeft een maker en een beheerder.

| Rol | Betekenis |
|---|---|
| maker | de component waar het object ontstaat |
| beheerder | de component die het object bijhoudt en als enige wijzigt; de bron uit U3 |

Maakt een component uit een object een nieuw object, dan is zij maker van het nieuwe object; het eerste blijft bij zijn beheerder. De kernregistratie maakt uit een aanmelding een inschrijving; de aanmelding blijft bij het systeem dat haar maakte.

Maker en beheerder zijn vaak dezelfde component. Wie een object wil laten wijzigen en geen beheerder is, vraagt de wijziging aan bij de beheerder. Aanbieder en afnemer blijven de rollen per koppelvlakdienst: een beheerder biedt zijn objecten aan, een afnemer haalt ze op.

## Impact

- U3 gaat mee: "bezitter" wordt "beheerder", en de maker komt erbij.
- [ADR 0049](0049-curriculum-ontwerptool-maakt-en-beheert-de-onderwijsspecificaties.md) tot en met [ADR 0059](0059-catalogus-vraagt-een-wijziging-aan-bij-de-curriculum-ontwerptool.md) gebruiken deze rollen.
- Open: deze rollen naast de termen in ROSA en MORA leggen, en ze opnemen in de begrippenlijst.
- ArchiMate-model in de meta-repository: geen wijziging.

### Toetsing

`Informatie-en-gegevensmodellen/eigenaarschap.json` draagt per objecttype de velden `maker` en `beheerder`, met een component uit de lijst `componenten`. `scripts/check-adr.py` faalt bij een onbekende component of een ander veld.
