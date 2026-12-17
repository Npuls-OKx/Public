# Curriculumontwerp en onderwijscatalogus: hergebruik op leeruitkomsten, publicatie door de catalogus

Datum: 2026-05-01

Status: vervallen — vervangen door [ADR 0049](0049-curriculum-ontwerptool-maakt-en-beheert-de-onderwijsspecificaties.md) en [ADR 0059](0059-catalogus-vraagt-een-wijziging-aan-bij-de-curriculum-ontwerptool.md): de curriculum-ontwerptool maakt en beheert het ontwerp, de catalogus verspreidt het en vraagt een wijziging aan.

## Context

In het [overleg over informatiestromen en de hoofdplaat van 1 mei 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260501_nde_nvd_informatie_stromen_hoofdplaat/summary.md) ([transcript](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260501_nde_nvd_informatie_stromen_hoofdplaat/transcript.md)) is de happy flow tussen de curriculumontwerptool (CO) en de onderwijscatalogus (OC) doorgesproken, naast eerdere lijnen uit het [overleg over SKS, examens en resultaatstructuren van 28 april 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260428_okx_nde_nvd_sks_examens_resultaat_structuren/summary.md) over het verzoek tot aanbod en de planning. De kern:

- **Hergebruik.** De CO vraagt de OC op basis van leeruitkomsten welke bestaande onderwijsspecificaties beschikbaar zijn. Het antwoord is onder meer een set uuid's. De CO wil niet alles fijnmazig binnenhalen, maar wel een verwijzing met genoeg metadata (titels, studielast, herkenbare informatie) om te kiezen.
- **Geen eigen leeruitkomsten van docenten in deze flow.** Een nieuwe of ontbrekende uitwerking gaat via een verzoek om een gedetailleerde specificatie binnen de OC. Het fijnmazig uitwerken en valideren, zoals sommen en consistentie, is interne logica van de OC, niet van de CO.
- **Publicatie.** De OC beslist of iets publiceerbaar is: geen halffabricaten, tenzij beleid dat toestaat. De CO hoeft niet de publicatiebeheerder te zijn, maar heeft wel terugkoppeling over de status nodig, na uitwerking en na publicatie.

In hetzelfde overleg is overwogen de volledige OEAPI-specificatie in de ontwikkelomgeving beschikbaar te hebben, om het attribuutniveau en de gevolgen voor OEAPI te borgen. Dat is een keuze over werkwijze en hulpmiddelen, geen ketenstandaard.

## Overwogen opties

- **De CO beheert de publicatierechten.** Minder stappen in het diagram, maar wrijving met de catalogus als bron van waarheid, en inconsistente publicatie van halffabricaten.
- **Hergebruik via uuid's, met de catalogus als eigenaar van uitwerking en publicatie (gekozen).** Sluit aan bij de besproken integriteit en schaalbaarheid.

## Besluit

De happy flow tussen ontwerp en catalogus is:

1. De CO vraagt de OC op leeruitkomsten, niet primair op de sleutel van het kwalificatiedossier als benadering.
2. De OC antwoordt met herbruikbare specificaties, onder meer als uuid's met kopmetadata.
3. Voor wat ontbreekt maakt de CO een specificatie aan en dient een verzoek om een gedetailleerde specificatie in bij de OC.
4. Na de interne uitwerking meldt de OC de status terug aan de CO. Publicatie gebeurt uitsluitend volgens de regels van de OC.

Na publicatie sluit de keten aan op het verzoek tot aanbod en de haalbaarheid in de planning ([ADR 0015](0015-request-for-offering-haalbaarheidstoets-tussen-sks-en-planning.md)). Dat valt buiten deze happy flow, maar de volgorde ligt vast: specificatie gereed, publicatie in de OC, en dan de stappen richting planning.

## Impact

- Koppelvlakspecificaties onderscheiden endpoints of gebeurtenissen voor aanmaken, uitwerken, publiceren en wijzigen, met aandacht voor idempotentie en volgorde waar dat van toepassing is ([ADR 0018](0018-enterprise-messaging-patronen-voor-betrouwbare-koppelvlakken.md)).
- Leveranciers van CO en OC krijgen een referentieproces voor proofs of concept, eerst binnen één instelling ([ADR 0008](0008-scope-planning-eerst-intra-instelling.md)).
- De mapping van de flow naar bestaande OEAPI-concepten blijft een verplicht uitgangspunt ([ADR 0017](0017-hierarchisch-datamodel-onderwijsaanbod.md), [principes](../principes/principes.md)). Hulpmiddelen om de volledige OEAPI-specificatie te laden, helpen auteurs bij de implementatie.
- De objecten die CO en OC uitwisselen, respecteren de scheiding tussen specificatie en aanbod ([ADR 0019](0019-gelaagdheid-kwalificatie-specificatie-aanbod.md)).
- [ADR 0007](0007-student-keuze-criteria-als-query-parameters-onderwijs-aanbod.md) bevraagt de catalogus op dezelfde manier, op gestructureerde criteria, maar met het SKS als actor en het aanbod voor de student als doel. Dit besluit betreft de CO en het hergebruik van curriculum: hetzelfde patroon in een andere context.
- Hoe wijzigingen in specificaties de CO bereiken, staat in [ADR 0040](0040-wijzigingen-specificaties-via-publish-subscribe.md); hoe extern aanbod wordt overgenomen, in [ADR 0041](0041-federatie-adopteren-of-klonen.md).
- In het ArchiMate-model in de meta-repository worden de interacties tussen curriculumontwerp en onderwijscatalogus uitgebreid en aangescherpt: sequenties, data-objecten voor sets van uuid's, en de terugmelding van status naar de CO.
