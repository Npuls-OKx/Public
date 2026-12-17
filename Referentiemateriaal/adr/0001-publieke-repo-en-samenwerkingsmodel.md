# Publieke repository als bron van waarheid, met pull requests, issues en review

Datum: 2026-03-25

Status: vervallen — geen architectuurbesluit maar een werkafspraak over de repository en het samenwerken. De afspraak staat in [Bijdragen](../../README.md#bijdragen) in het README van deze repository.

## Context

OKx heeft traceerbare besluitvorming nodig, versiebeheer van kennis en modellen, en gedeeld eigenaarschap tussen instellingen, leveranciers en het kernteam. Zonder centrale plek dreigen versnippering, besluiten die niet terug te voeren zijn, en lokale optima: oplossingen die elders in de keten problemen geven.

In de [afstemming met het SI-team van 24 maart 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260324_okx_si_team_afstemming_josvdarend/okx_si_team_afstemming_josvdarend_aanhaken_voortgang_okx_240326_summary.md) is de centrale GitHub-repository benadrukt als openbare kennisbank voor modellen en specificaties, met pull requests en review door het kernteam. In het [kernteamoverleg van 25 maart 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260325_okx_kernteam_inhoud_uitwerken_studentkiest_flexibelonderwijs_overeenkomst/summary.md) is GitHub ook genoemd als backlog voor technische behoeften en issues.

Dit besluit ging over hoe OKx vastlegt en wijzigt. Wat OKx eerst uitwerkt stond in [ADR 0002](0002-prioriteitsketen-catalogus-drielagen-fundament.md), de domeinprincipes in [ADR 0003](0003-student-kiest-leeruitkomsten-domeinprincipes.md). De drie kwamen voort uit één eerder gecombineerd voorstel.

## Overwogen opties

- **Een wiki of losse documenten, zonder strikte review.** Snel te schrijven, maar zonder eenduidig versiebeheer en met besluiten die moeilijk te herleiden zijn.
- **Alleen een interne, niet-publieke repository.** Meer vrijheid, maar minder transparant voor de sector, en het haakt af bij de OKx-principes over open kennis.
- **Een publieke repository met pull requests, issues en merge door het kernteam (gekozen).** Traceerbaar, een gedeeld beeld en bestuurbare wijzigingen. Daar staan proceslast tegenover en de eis dat deelnemers Git en GitHub begrijpen of daarin begeleid worden.

## Besluit

1. De publieke GitHub-repository is de primaire bron voor OKx-kennis die onder versiebeheer hoort, onder meer het ArchiMate-model, de koppelvlakrichting, proces- en informatie-inzichten, ADR's en relevante documentatie.
2. Wijzigingen aan die artefacten verlopen via pull requests en worden beoordeeld door het kernteam, en waar afgesproken door de kerngroep techniek, zoals beschreven onder [Bijdragen](../../README.md#bijdragen).
3. Issues dienen voor vragen, backlog, onduidelijkheden en de koppeling aan feedback van leveranciers en instellingen.
4. Grote wijzigingen aan het hoofdmodel gaan niet zonder review: elke wijziging is navolgbaar via een pull request, en waar het team dat hanteert via release notes.

## Impact

- Instellingen en leveranciers kunnen issues indienen; het kernteam houdt de regie over wat in de officiële lijn wordt gemerged.
- Toegang en bijdragen worden gedocumenteerd, onder meer in [Bijdragen voor beginners](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/doc/Bijdragen-voor-beginners.md), en de begrijpelijkheid voor niet-architecten wordt bewaakt.
- De repository kan als te onrustig worden ervaren als ze vaak wijzigt zonder duidelijke releases. Daartegen helpen een heldere branchstrategie en release notes.
- Wijzigingen aan het ArchiMate-model in de meta-repository lopen via hetzelfde proces van pull request en review. Bij een inhoudelijk grote wijziging leggen de pull request en eventueel een ADR uit wat er verandert en waarom.
