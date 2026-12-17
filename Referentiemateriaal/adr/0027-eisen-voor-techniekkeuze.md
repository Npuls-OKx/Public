# Eisen komen vóór de techniekkeuze; een mismatch met een standaard is een signalering, geen afwijzing

Datum: 2026-08-28

Status: actief

## Context

OKx bouwt de koppelvlakspecificaties op bestaande standaarden en referentiemodellen: OEAPI voor onderwijsgegevens, Edukoppeling voor transport en authenticatie, ROSA en KOI als semantisch kader. Dat is bewust beleid, met AMIGO als standaardiseringsroute ([OKx-AP03](../principes/principes.md)): aansluiten bij wat er is, in plaats van iets nieuws bouwen.

Bij het uitwerken van eisen blijkt soms dat een bestaande standaard een onderwijs- of ketenbehoefte niet of onhandig ondersteunt. Zonder afspraak ontstaat een sluipend risico: de eis wordt stilzwijgend afgezwakt tot wat de standaard toevallig toelaat, en de onderwijslogistiek gaat de techniek volgen in plaats van andersom. Voor instellingen is dat onzichtbaar: de specificatie oogt compleet, maar beschrijft de mogelijkheden van een standaard in plaats van de behoefte van het onderwijs.

Deze werkafspraak leefde al in de [werkomgeving van het OKx-team](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/AGENTS.md); dit besluit legt haar vast op de plek waar afnemers lezen.

## Overwogen opties

- **De standaard is leidend: eisen aanpassen aan wat de standaard kan.** Afgewezen. De keten bestaat om flexibilisering van het onderwijs te dragen; een specificatie die de behoefte afzwakt naar de techniek lost het verkeerde probleem op en maakt de beperking onzichtbaar voor instellingen.
- **Een eigen standaard, los van OEAPI en Edukoppeling.** Afgewezen. Dat verplaatst de beheerlast naar OKx, breekt met de AMIGO-route en ondergraaft de adoptie door leveranciers die de landelijke standaarden al implementeren.
- **Per geval beslissen, zonder vaste regel.** Afgewezen. Onvoorspelbaar voor leveranciers en instellingen: precies de willekeur die een afsprakenstelsel moet wegnemen.
- **Eisen vóór techniek, met een signalering bij een mismatch (gekozen).**

## Besluit

Eisen worden vastgesteld op de behoefte van onderwijs en keten, vóór en los van de vraag of een technische standaard ze ondersteunt. Dat geldt voor keteneisen, functionele eisen en de stories in de [requirementsboom](../requirementsboom/README.md). Een eis sneuvelt nooit omdat een standaard hem niet toestaat. Past een standaard niet, dan blijft de eis staan, en wordt de mismatch vastgelegd en als signalering ingebracht bij de beheerder van die standaard, bijvoorbeeld de OEAPI-werkgroep. Tot de standaard meebeweegt, kiest OKx een expliciet gedocumenteerde tussenoplossing: een profiel, een extensie of een afgebakende afwijking, nooit een stilzwijgende afzwakking van de eis.

## Impact

- Voor informatiemanagers van instellingen beschrijven de eisen in het releasepakket de behoefte van het onderwijs, niet de beperkingen van een leveranciers- of sectorstandaard. Waar een standaard tekortschiet, is dat zichtbaar als gedocumenteerde signalering.
- Signaleringen richting een standaardbeheerder krijgen een vaste, navolgbare plek: een verwijzing bij de betrokken eis en een issue in deze repository, zodat te volgen is wat ermee gebeurt.
- Het principe staat als OKx-AP14 in de [principes](../principes/principes.md), in dezelfde reeks als AP02 (semantiek vóór techniek) en AP03 (AMIGO), die dit besluit flankeren. `scripts/check-adr.py` toetst dat de reeks doorloopt tot en met AP14.
- Het ArchiMate-model in de meta-repository verandert niet.
