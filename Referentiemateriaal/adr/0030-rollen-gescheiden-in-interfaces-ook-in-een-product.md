# Rollen blijven gescheiden in de interfaces, ook als één product ze combineert

Datum: 2026-03-31

Status: actief

## Context

De aanleiding is dat leveranciers en instellingen in de praktijk één product of één gebruikersinterface gebruiken voor taken die in de referentiearchitectuur bij verschillende componenten horen. De bronnen zijn het [kernteamoverleg van 31 maart 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260331_okx_kernteam_inhoud_uitwerken_kaderstelling_student_keuze_criteria/summary.md) en het [kernteamoverleg van 9 april 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260409_okx_kernteam_inhoud_verdiepen_student_keuze_criteria_en_plaatsing/summary.md).

## Overwogen opties

- **Geen onderscheid in de specificaties.** Minder tekst, maar integratiefouten en twee bronnen van waarheid.
- **Implementaties mogen combineren, de interfaces blijven per rol gescheiden (gekozen).** Heldere verantwoordelijkheden die te modelleren en te specificeren zijn, tegen de eis van expliciete koppelvlakken en overdracht van context tussen de rollen.

## Besluit

Een implementatie mag de rollen van verschillende referentiecomponenten in één product of gebruikersinterface combineren, zoals SKS en SVS, of inschrijving en keuze. In de referentiearchitectuur en in de externe interfaces (API's en berichten) blijven het afzonderlijke verantwoordelijkheden, met herleidbare datastromen. Specificaties halen de referentiecomponenten niet door elkaar.

## Impact

- Leveranciers met één product voor meerdere rollen implementeren de interfaces van elke rol afzonderlijk.
- In het ArchiMate-model in de meta-repository blijven de componenten gescheiden, ook waar een instelling ze in één product afneemt.
