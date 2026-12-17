# Het studentkeuzesysteem draagt de keuze, het studentvolgsysteem de resultaatstructuur en de voortgang

Datum: 2026-03-31

Status: actief

## Context

[ADR 0005](0005-student-keuze-systeem-zelfstandige-referentiecomponent.md) maakt het studentkeuzesysteem (SKS) een eigen referentiecomponent, met een bewuste relatie met het studentvolgsysteem (SVS). In het [kernteamoverleg over de kaderstelling van studentkeuze en criteria van 31 maart 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260331_okx_kernteam_inhoud_uitwerken_kaderstelling_student_keuze_criteria/summary.md) is een nadere splitsing besproken: het SKS voor alle keuze-interacties van de student; het SVS gebruikt de catalogus vooral om te bepalen welke resultaatstructuren nodig zijn, en haalt resultaten en voortgang uit het leermanagementsysteem. De overige interacties rond "student kiest" hoeven niet in het SVS te landen.

Dit besluit verfijnt ADR 0005 zonder het te vervangen. Het vult gedrag en datastromen aan, waar het kernteam wil voorkomen dat verantwoordelijkheden door elkaar gaan lopen: de flexibiliteit van de keuze tegenover de logica van volgen en resultaten.

## Overwogen opties

- **Het SVS doet alles voor de student, inclusief alle keuze-interfaces.** Eén systeem voor een kleine instelling, maar wrijving met flexibele keuze en met de keten naar catalogus en SKS.
- **Geen onderscheid in de specificaties.** Minder tekst, maar integratiefouten en twee bronnen van waarheid.
- **Heldere rollen voor SKS en SVS (gekozen).** Sluit aan op het overleg van 31 maart. Afstemming met bestaande installaties en migratiepaden per instelling blijven nodig.

## Besluit

Het SKS is het primaire component voor keuzemomenten en voor het articuleren van de leervraag richting aanbod, ook voor iteratieve keuzes na inschrijving waar het proces daarom vraagt, zoals het herhaald ophalen van aanbod. Het SVS richt zich op de kern van het volgen: resultaatstructuren die volgen uit de koppeling met de catalogus, en voortgang en resultaten uit het leermanagementsysteem. Niet alle functionaliteit buiten de keuze hoeft in het SVS te zitten, maar de koppelvlakbeschrijvingen trekken de grens wel duidelijk.

## Impact

- Specificaties voor de stromen catalogus naar SVS, SKS naar SVS en SVS naar leermanagementsysteem worden op consistentie met deze verdeling gereviewd.
- Leveranciers van SVS en SKS zien duidelijker welke gebeurtenissen en gegevens waar thuishoren.
- Wat geldt als één product beide rollen vervult, staat in [ADR 0030](0030-rollen-gescheiden-in-interfaces-ook-in-een-product.md).
- In het ArchiMate-model in de meta-repository zijn de relaties SKS naar onderwijscatalogus, SKS naar SVS en SVS naar leermanagementsysteem expliciet, zonder impliciet "alles gaat via het SVS". Views waarin SKS en SVS nog samenvallen worden via een pull request herzien, met een verwijzing naar dit besluit.
