# Werkafspraken rond het ArchiMate-model en het MOKA-informatiemodel

Datum: 2026-03-31

Status: vervallen — geen architectuurbesluit maar een werkafspraak over het ArchiMate-model in de meta-repository. De afspraak hoort in het [README van dat model](https://github.com/Npuls-OKx/meta/blob/fe7db93f7f4efac0618f18c2c2425ca8aba4c7ab/architecture/model/README.md); dat verwijst voor de volledige mergeprocedure nog naar dit document.

## Context

Het bestand `architecture/model/model.archimate` in de meta-repository is de centrale architectuurvoorstelling van OKx. Het groeit mee met de MOKA-koppelvlakspecificatieviews en het informatiemodel. In het [kernteamoverleg over de kaderstelling van studentkeuze en criteria van 31 maart 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260331_okx_kernteam_inhoud_uitwerken_kaderstelling_student_keuze_criteria/summary.md) is afgesproken dat de eigenaren van het model het informatiemodel, in relatie tot de MOKA-view, verder bijwerken. Gelijktijdige wijzigingen aan het model riskeren technische corruptie en mergeconflicten; daarom gelden werkafspraken voor branches en timing.

In juli 2026 gebeurde precies dat. Bij een handmatige merge van `dev` in een feature branch vielen 276 elementdefinities weg terwijl alle views bleven staan. Dat leverde 295 dode verwijzingen op, verspreid over negen views, waaronder hoofdplaat 1.7, alle vijf de koppelvlakviews en de view `Definitiemapping OEAPI vs OKx` (97% dood). Het is hersteld door `dev` in zijn geheel te nemen en de eigen view via Archi te importeren.

## Overwogen opties

- **Vrij bewerken zonder afspraken.** Individueel maximaal snel, maar mergeconflicten, corrupte XML en verlies van reviewbaarheid.
- **Eén persoon mag het model wijzigen.** Geen conflicten, maar een knelpunt en een enkel punt van falen.
- **Coördinatie en pull requests, en geen parallel werk zonder afstemming (gekozen).** Een balans tussen snelheid en kwaliteit, die discipline en een agenda voor modelsessies vraagt.

## Besluit

1. Geen gelijktijdige, ongecoördineerde wijzigingen aan `model.archimate`, in dezelfde of in verschillende feature branches, zonder voorafgaande afstemming tussen de eigenaren van het model.
2. Wijzigingen lopen via een pull request met review, bij voorkeur in kleine, reviewbare commits.
3. Het MOKA-informatiemodel en de data-objecten onder de koppelvlakspecificatieview worden in een aparte sessie gesynchroniseerd met proceswijzigingen, onder meer uit [ADR 0006](0006-studentorientatie-trechter-ketenfase.md) en [ADR 0007](0007-student-keuze-criteria-als-query-parameters-onderwijs-aanbod.md), vastgelegd via een pull request met een verwijzing naar deze afspraak.
4. Een `*.archimate`-bestand wordt nooit regelgebaseerd gemerged, niet door git en niet met de hand. Dat is technisch afgedwongen met `-merge` in `.gitattributes`. Bij een conflict geldt de procedure hieronder.
5. Vóór een commit is `python3 scripts/validate-archimate.py architecture/model/model.archimate` schoon: geen dode verwijzingen, geen dubbele id's, welgevormde XML.

### Mergeprocedure bij een conflict op `model.archimate`

Het model is één XML-boom waarin views via id's verwijzen naar elementen elders in het bestand. Een regelgebaseerde merge kan elementdefinities laten wegvallen terwijl de views blijven staan. Het resultaat is geldige XML met dode verwijzingen. Een reviewer ziet dat niet in een diff van 5 MB, en Archi gooit die objecten bij de eerstvolgende save stilzwijgend weg; herstelbaar verlies wordt dan definitief.

Bij een conflict:

1. Kies één kant in zijn geheel, nooit handmatig samenvoegen: `git checkout --theirs -- architecture/model/model.archimate` (of `--ours`).
2. Breng de andere kant terug via Archi, niet via git; Archi merget op id-niveau. Zet de andere versie als los bestand klaar (`git show <ref>:architecture/model/model.archimate > architecture/model/_import_<naam>.archimate`, genegeerd door `.gitignore`) en gebruik in Archi *File → Import → Another model into the selected model*. Zet daarbij het vervangen of bijwerken van bestaande objecten uit: alleen nieuwe objecten toevoegen.
3. Valideer met `scripts/validate-archimate.py` en open het model in Archi om te zien dat de views renderen. Commit pas daarna.
4. Ruim het tijdelijke `_import_*.archimate`-bestand op.

Het automatische `.bak`-bestand van Archi is geen herstelpad bij een mergeconflict. Het bevat de staat van de vorige lokale save en mist doorgaans het werk van de andere branch. De betrouwbare bronnen zijn de commits zelf (`HEAD` en `MERGE_HEAD`), die onveranderlijk in de historie liggen.

## Impact

- Het kernteam stemt modelwerk kort af, in een stand-up of met een afspraak in een issue of pull request.
- Bijdragers buiten het kernteam melden grote wijzigingen aan het model vroeg, en openen bij twijfel een issue.
- `.gitattributes` bevat `architecture/model/*.archimate -merge`. Git weigert het bestand samen te voegen en dwingt een keuze voor één kant af; de afspraak hangt daarmee niet meer van discipline af.
- Wie lang op een branch doorwerkt met modelwijzigingen, moet de andere kant met de hand via Archi terugbrengen. Dat is een reden om modelwerk kort en gecoördineerd te houden.
- De afspraak verandert de inhoud van het model niet, wel hoe het wordt gewijzigd. Zie ook het [document over informatiestromen, ArchiMate en de MOKA-view](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/doc/OKx_Informatiestromen-ArchiMate-en-MOKA-view.md).
