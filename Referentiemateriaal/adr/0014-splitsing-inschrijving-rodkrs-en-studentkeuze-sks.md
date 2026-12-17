# Inschrijving en onderwijskundige keuze zijn gescheiden processtappen

Datum: 2026-04-20

Status: actief

## Context

In het [kernteamoverleg over keuzecriteria en plaatsing van 9 april 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260409_okx_kernteam_inhoud_verdiepen_student_keuze_criteria_en_plaatsing/summary.md) is herbevestigd dat de keten een duidelijk onderscheid maakt tussen twee dingen: de formele inschrijving, onder meer voor de bewijsvoering richting ROD en de administratieve borging, en de onderwijskundige keuze en samenstelling van het leertraject, inclusief het onderscheid tussen LLO of maatwerk en een programmastudent.

Zonder die scheiding lopen keuze-interactie, administratieve bewijsvoering en logistieke plaatsing door elkaar. De verantwoordelijkheden tussen referentiecomponenten worden dan onduidelijk, vooral rond het studentkeuzesysteem (SKS), het kernregistratiesysteem (KRS) en eventuele stappen voor intake en plaatsing.

## Overwogen opties

- **Keuze als onderdeel van de inschrijving.** Minder processtappen in één flow, maar bewijsvoering en administratie raken vermengd met keuze-interactie, met meer kans op een onduidelijke bron van waarheid en herstelwerk bij wijzigende keuzes.
- **Keuze vóór inschrijving als harde voorwaarde.** Dwingt vroeg richting af, maar past slecht bij een iteratief keuzeproces en bij intake en plaatsing, en kan drempels verhogen bij LLO en maatwerk.
- **Strikte scheiding tussen inschrijving (ROD en KRS) en keuze (SKS) (gekozen).** Heldere verantwoordelijkheden die beter te modelleren en te specificeren zijn, en ondersteuning van iteratieve keuze na inschrijving. Het vraagt expliciete koppelvlakken en overdracht van minimale context tussen de stappen.

## Besluit

Het OKx-proces en de koppelvlakspecificaties behandelen inschrijving en onderwijskundige keuze als gescheiden processtappen, elk met eigen informatie en verantwoordelijkheden. De inschrijving (ROD en KRS) is een administratieve stap die de student formeel registreert, inclusief de bewijsvoering richting ROD waar dat relevant is. De studentkeuze (SKS) is de stap, en de iteratieve interactie, waarin de student zijn leervraag of leerroute concretiseert naar keuzes op het afgesproken keuzeniveau ([ADR 0011](0011-keuzeniveau-leeractiviteit.md)), en waarin onderscheid ontstaat tussen soorten trajecten: LLO, maatwerk of programma.

## Impact

- Het procesmodel laat zien dat na de formele inschrijving de keuze en uitwerking van het traject volgt, inclusief de keuzegate tussen nominale route en maatwerk ([ADR 0033](0033-keuzegate-nominaal-of-maatwerk-omkeerbaar.md)).
- Specificaties rond de studentkeuze hoeven niet aan de eisen voor ROD-bewijsvoering te voldoen; omgekeerd hoeft de inschrijving niet alle keuze-interacties te bevatten.
- Van inschrijving naar keuze gaat alleen de noodzakelijke sleutel en context, zoals student-id en inschrijfcontext. De inhoud van de keuze, leerroute of leertraject, blijft bij de keuze.
- Wat geldt als één product beide stappen uitvoert, staat in [ADR 0030](0030-rollen-gescheiden-in-interfaces-ook-in-een-product.md).
- In het ArchiMate-model in de meta-repository worden de processtappen en de relaties tussen KRS en inschrijving en tussen SKS en studentkeuze in de relevante views expliciet gesplitst.
