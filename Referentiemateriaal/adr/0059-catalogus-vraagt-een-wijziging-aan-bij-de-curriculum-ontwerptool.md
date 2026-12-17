# De catalogus vraagt een wijziging in het ontwerp aan bij de curriculum-ontwerptool

Datum: 2026-12-17

Status: actief

## Context

De curriculum-ontwerptool (CO) maakt en beheert het ontwerp ([ADR 0049](0049-curriculum-ontwerptool-maakt-en-beheert-de-onderwijsspecificaties.md), [ADR 0050](0050-curriculum-ontwerptool-maakt-en-beheert-de-summatieve-resultaatstructuur.md)); de onderwijscatalogus publiceert en verspreidt het. Volgens [ADR 0048](0048-maker-en-beheerder-van-een-object.md) wijzigt alleen de beheerder een object. De vraag komt uit afstemming met leveranciers, die hier anoniem blijft. De vraag is wat de catalogus doet wanneer zij een fout of een gewenste wijziging in het ontwerp ziet.

## Overwogen opties

- **De catalogus wijzigt het ontwerp zelf en meldt het terug.** Voor: snel. Tegen: twee componenten wijzigen hetzelfde object, en de CO kan niet toetsen of de wijziging in het ontwerp past.
- **De catalogus vraagt de wijziging aan bij de CO.** Voor: een plek waar het ontwerp wijzigt, en de CO toetst de wijziging tegen het geheel, zoals leeruitkomsten en examenplan. Tegen: een kleine correctie duurt langer.

## Besluit

De catalogus maakt en wijzigt geen objecten uit het ontwerp. Een gewenste wijziging stuurt zij als verzoek naar de CO, met de reden erbij. De CO beoordeelt het verzoek, wijzigt het ontwerp of wijst het verzoek af, en de catalogus verspreidt het resultaat.

## Impact

- Het verzoek tot wijziging is een nieuwe interactie tussen catalogus en CO, in de omgekeerde richting van [ADR 0020](0020-happy-flow-curriculumontwerp-onderwijscatalogus.md).
- Open: welke gegevens de catalogus zelf beheert, zoals de publicatiestatus en de zichtbaarheid voor de student.
- ArchiMate-model in de meta-repository: de stroom van de catalogus naar de CO is een voorstel voor de hoofdplaat.

### Toetsing

`scripts/check-adr.py` faalt wanneer de catalogus in `Informatie-en-gegevensmodellen/eigenaarschap.json` maker of beheerder is van een objecttype waarvan de CO maker of beheerder is volgens [ADR 0049](0049-curriculum-ontwerptool-maakt-en-beheert-de-onderwijsspecificaties.md) of [ADR 0050](0050-curriculum-ontwerptool-maakt-en-beheert-de-summatieve-resultaatstructuur.md). Of de interactie bestaat, wordt een regel zodra de koppeling tussen catalogus en CO is gespecificeerd.
