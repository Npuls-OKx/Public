# Het studentkeuzesysteem vertaalt de leervraag naar queryparameters voor de catalogus

Datum: 2026-03-31

Status: actief

## Context

ADR 0007 legt vast dat keuzecriteria als gestructureerde queryparameters op de vraag naar aanbod gaan. Open bleef welk systeem de vaak vage leervraag uit de oriëntatie ([ADR 0006](0006-studentorientatie-trechter-ketenfase.md)) omzet in parameters die de onderwijscatalogus kan interpreteren. Het [kernteamoverleg van 31 maart 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260331_okx_kernteam_inhoud_uitwerken_kaderstelling_student_keuze_criteria/summary.md) is de bron.

## Overwogen opties

De bron legt voor dit punt geen afzonderlijke alternatieven vast.

## Besluit

Het studentkeuzesysteem (SKS, [ADR 0005](0005-student-keuze-systeem-zelfstandige-referentiecomponent.md)) is de bouwsteen in de keten die de leervraag uit de oriëntatie vertaalt naar queryparameters die de onderwijscatalogus kan interpreteren. Het SKS regelt daarmee de trechter richting de catalogus. De catalogus zelf wordt niet belast met keuze-interactie of met het interpreteren van leervragen die niet gestandaardiseerd zijn.

## Impact

- Koppelvlakken tussen SKS en catalogus dragen gestructureerde parameters, geen ruwe leervraag.
- In het ArchiMate-model in de meta-repository wordt de relatie tussen het SKS en de vraagdiensten van de catalogus expliciet gemaakt.
