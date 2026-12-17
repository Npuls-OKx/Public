# De onderwijscatalogus vraagt een wijziging in het ontwerp aan bij de curriculum-ontwerptool

Datum: 2026-12-17

Status: actief

## Context

De curriculum-ontwerptool (CO) maakt en beheert het ontwerp ([ADR 0049](0049-curriculum-ontwerptool-maakt-en-beheert-de-onderwijsspecificaties.md), [ADR 0050](0050-curriculum-ontwerptool-maakt-en-beheert-de-summatieve-resultaatstructuur.md)); de onderwijscatalogus (OC) verspreidt het. Volgens [ADR 0048](0048-maker-en-beheerder-van-een-object.md) wijzigt alleen de beheerder een object. De vraag is wat de OC doet wanneer zij een fout of een gewenste wijziging in het ontwerp ziet. Bron: anonieme afstemming met leveranciers.

## Overwogen opties

- **De OC wijzigt het ontwerp zelf en meldt het terug.** De richting van [ADR 0020](0020-happy-flow-curriculumontwerp-onderwijscatalogus.md), waar de OC de specificatie uitwerkt. Voor: snel. Tegen: twee componenten wijzigen hetzelfde object, en de CO kan niet toetsen of de wijziging in het ontwerp past.
- **De OC vraagt de wijziging aan bij de CO.** Voor: een plek waar het ontwerp wijzigt, en de CO toetst de wijziging tegen het geheel, zoals leeruitkomsten en examenplan. Tegen: een kleine correctie duurt langer.

## Besluit

Objecten uit het ontwerp maakt en wijzigt alleen de CO. Een gewenste wijziging stuurt de OC als verzoek naar de CO, met de reden erbij. De CO beoordeelt het verzoek, wijzigt het ontwerp of wijst het verzoek af, en de OC verspreidt het resultaat.

## Impact

- ADR 0020 liet de CO een verzoek indienen bij de OC, en de OC uitwerken en publiceren. Dit besluit en [ADR 0049](0049-curriculum-ontwerptool-maakt-en-beheert-de-onderwijsspecificaties.md) vervangen ADR 0020; dat besluit is vervallen.
- [U3](../../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap) noemt de OC bezitter van de onderwijsspecificaties. Tot U3 meegaat, spreekt het dit besluit tegen.
- Het verzoek tot wijziging is een nieuwe interactie van de OC naar de CO.
- Open: welke gegevens de OC zelf beheert, zoals de publicatiestatus en de zichtbaarheid voor de student.
- ArchiMate-model in de meta-repository: de stroom van de OC naar de CO is een voorstel voor de hoofdplaat.

### Toetsing

`scripts/check-adr.py` faalt wanneer de OC in `Informatie-en-gegevensmodellen/eigenaarschap.json` maker of beheerder is van een objecttype in de families onderwijsspecificatie of resultaatstructuur, of van een objecttype uit [ADR 0049](0049-curriculum-ontwerptool-maakt-en-beheert-de-onderwijsspecificaties.md) of [ADR 0050](0050-curriculum-ontwerptool-maakt-en-beheert-de-summatieve-resultaatstructuur.md). Of de interactie bestaat, wordt een regel zodra de koppeling tussen OC en CO is gespecificeerd.
