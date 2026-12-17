# Architectuurbesluiten (ADR's)

Een **architecture decision record** legt één besluit vast: de context waarin het speelde, de overwogen opties, het genomen besluit en de impact. Samen vormen ze het geheugen van de architectuur: waarom staat er in de specificaties wat er staat.

Waar een [principe](../principes/) richting geeft en een [kaderscenario](../kaderscenario's/) de keten beschrijft, beantwoordt een ADR één concrete vraag waarop de keten anders was doodgelopen. De specificaties in het releasepakket halen ze aan; wie een keuze wil begrijpen of aanvechten, begint hier.

Elk besluit draagt een datum en een status. **Actief** betekent dat het besluit geldt. **Vervallen** betekent dat het niet meer geldt; de status zegt dan waarom, bijvoorbeeld welk besluit het vervangt. Een vervallen besluit blijft staan, zodat verwijzingen ernaar blijven werken en de afweging na te lezen blijft.

## De besluiten

| Nr | Datum | Besluit |
| --- | --- | --- |
| [0004](0004-leeruitkomsten-sbu-ec-logistieke-containergrootte.md) | 2026-03-27 | Leeruitkomsten met SBU of EC als maat voor de logistieke omvang |
| [0005](0005-student-keuze-systeem-zelfstandige-referentiecomponent.md) | 2026-03-27 | Het studentkeuzesysteem is een zelfstandige referentiecomponent |
| [0006](0006-studentorientatie-trechter-ketenfase.md) | 2026-03-31 | Studentoriëntatie is een eigen ketenfase, met een trechter naar leeruitkomsten |
| [0007](0007-student-keuze-criteria-als-query-parameters-onderwijs-aanbod.md) | 2026-03-31 | Keuzecriteria zijn gestructureerde queryparameters op de vraag naar aanbod |
| [0008](0008-scope-planning-eerst-intra-instelling.md) | 2026-03-31 | Eerst binnen één instelling; samenwerking over instellingen heen gefaseerd |
| [0009](0009-sks-svs-rollenverdeling-keuze-vs-resultaat-voortgang.md) | 2026-03-31 | Het SKS draagt de keuze, het SVS de resultaatstructuur en de voortgang |
| [0011](0011-keuzeniveau-leeractiviteit.md) | 2026-04-13 | De student kiest op het niveau van de leeractiviteit |
| [0012](0012-leerroute-en-leertraject.md) | 2026-04-13 | De leerroute bestaat los van een instelling; het leertraject ontstaat erbinnen |
| [0013](0013-definitie-microcredential-buiten-scope.md) | 2026-04-13 | OKx bepaalt niet wat een microcredential of leeruitkomst is |
| [0014](0014-splitsing-inschrijving-rodkrs-en-studentkeuze-sks.md) | 2026-04-20 | Inschrijving en onderwijskundige keuze zijn gescheiden processtappen |
| [0015](0015-request-for-offering-haalbaarheidstoets-tussen-sks-en-planning.md) | 2026-04-20 | Een verzoek tot aanbod toetst de haalbaarheid tussen keuze en planning |
| [0016](0016-ontwikkelingswallet-eigenaarschap-en-toestemming.md) | 2026-04-20 | De ontwikkelingswallet is van het individu; inzage vraagt toestemming |
| [0017](0017-hierarchisch-datamodel-onderwijsaanbod.md) | 2026-04-20 | Onderwijsaanbod is een hiërarchie, met leeruitkomsten en studielast per niveau |
| [0018](0018-enterprise-messaging-patronen-voor-betrouwbare-koppelvlakken.md) | 2026-04-20 | Een minimumset messagingpatronen: aflevering, idempotentie, dead letter, volgorde |
| [0019](0019-gelaagdheid-kwalificatie-specificatie-aanbod.md) | 2026-05-01 | Drie lagen: kwalificatiekader, onderwijsspecificatie en onderwijsaanbod |
| [0021](0021-koppeling-versus-koppelvlak-terminologie.md) | 2026-07-23 | Koppeling tegenover koppelvlak |
| [0022](0022-resultaatbegrippen-conform-rosa-koi.md) | 2026-07-23 | Een onderwijsresultaat wordt behaald op leeruitkomsten, conform ROSA KOI |
| [0025](0025-requirementsboom-als-koppeling-business-techniek.md) | 2026-08-06 | De requirementsboom is de koppeling tussen business en techniek |
| [0026](0026-leeruitkomst-als-verbindende-sleutel.md) | 2026-08-07 | De leeruitkomst is de verbindende sleutel |
| [0027](0027-eisen-voor-techniekkeuze.md) | 2026-08-28 | Eisen komen vóór de techniekkeuze |
| [0028](0028-orientatie-mag-anoniem.md) | 2026-03-31 | Studentoriëntatie mag anoniem |
| [0029](0029-sks-vertaalt-leervraag-naar-queryparameters.md) | 2026-03-31 | Het SKS vertaalt de leervraag naar queryparameters |
| [0030](0030-rollen-gescheiden-in-interfaces-ook-in-een-product.md) | 2026-03-31 | Rollen blijven gescheiden in de interfaces, ook in één product |
| [0031](0031-leervormen-als-aanbodkenmerk.md) | 2026-04-13 | Leervormen zijn een kenmerk van het aanbod |
| [0032](0032-hierarchie-programma-leertaak-leeractiviteit-lesopdracht.md) | 2026-04-13 | De hiërarchie programma, leertaak, leeractiviteit en lesopdracht |
| [0033](0033-keuzegate-nominaal-of-maatwerk-omkeerbaar.md) | 2026-04-13 | Keuzegate tussen nominale route en maatwerk, omkeerbaar |
| [0034](0034-instelling-is-issuer-van-microcredentials.md) | 2026-04-13 | De instelling is de issuer van microcredentials |
| [0035](0035-credentialcontrole-bij-intake-uit-de-wallet.md) | 2026-04-13 | Credentialcontrole bij de intake, uit de wallet |
| [0036](0036-ontsluiting-wallet-via-eduid.md) | 2026-04-20 | De ontwikkelingswallet wordt ontsloten via eduID |
| [0037](0037-aggregatie-invariant-studielast.md) | 2026-04-20 | De studielast van de onderdelen telt op tot die van het geheel |
| [0038](0038-plaatsing-van-leeruitkomsten.md) | 2026-05-01 | Leeruitkomsten hangen aan het werkproces, niet aan het dossier |
| [0039](0039-naamgeving-volgens-rosa-en-koi.md) | 2026-05-01 | De namen van specificatie- en aanbodobjecten volgen ROSA en KOI |
| [0040](0040-wijzigingen-specificaties-via-publish-subscribe.md) | 2026-05-01 | Wijzigingen in specificaties via publish-subscribe |
| [0041](0041-federatie-adopteren-of-klonen.md) | 2026-05-01 | Extern aanbod adopteren of klonen, herleidbaar |
| [0043](0043-verbintenis-hoort-bij-het-aanbod.md) | 2026-07-23 | Een verbintenis hoort bij het aanbod |
| [0044](0044-nominaal-template-en-individuele-structuur.md) | 2026-07-23 | Nominaal template plus keuzedelen, ook voor het examenplan |
| [0045](0045-korrelgrootte-van-leeruitkomsten.md) | 2026-07-23 | Leeruitkomsten zijn voor nu de eenheden uit het SBB-kwalificatiekader |
| [0046](0046-stories-eindigen-bij-de-techniek.md) | 2026-08-06 | Een story eindigt bij de techniek |
| [0047](0047-eis-ids-en-scenarios-gefaseerd.md) | 2026-08-06 | Identificatienummers en uitvoerbare scenario's komen gefaseerd |
| [0048](0048-maker-en-beheerder-van-een-object.md) | 2026-12-17 | Een object heeft een maker en een beheerder |
| [0049](0049-curriculum-ontwerptool-maakt-en-beheert-de-onderwijsspecificaties.md) | 2026-12-17 | De curriculum-ontwerptool maakt en beheert de onderwijsspecificaties tot en met het leeronderdeel |
| [0050](0050-curriculum-ontwerptool-maakt-en-beheert-de-summatieve-resultaatstructuur.md) | 2026-12-17 | De curriculum-ontwerptool maakt en beheert de summatieve resultaatstructuur |
| [0051](0051-leermanagementsysteem-maakt-en-beheert-de-lesspecificatie.md) | 2026-12-17 | Het leermanagementsysteem maakt en beheert de lesspecificatie |
| [0052](0052-leermanagementsysteem-maakt-de-formatieve-resultaatstructuur.md) | 2026-12-17 | Het leermanagementsysteem maakt en beheert de formatieve resultaatstructuur, afgeleid van de summatieve |
| [0053](0053-studentvolgsysteem-beheert-de-resultaten-en-volgt-de-structuren.md) | 2026-12-17 | Het studentvolgsysteem beheert de resultaten en volgt de structuren |
| [0054](0054-aanbod-rijpt-van-catalogus-via-planning-naar-rooster.md) | 2026-12-17 | Onderwijsaanbod rijpt van onderwijscatalogus via planningssysteem naar roostersysteem, met een maker per stap |
| [0055](0055-verbintenis-ontstaat-in-drie-stappen-intekening-aanmelding-inschrijving.md) | 2026-12-17 | Een verbintenis op opleiding tot en met onderwijseenheid en examen ontstaat in drie stappen: intekening, aanmelding en inschrijving |
| [0056](0056-krs-beheert-verbintenissen-tot-en-met-onderwijseenheid-en-examen.md) | 2026-12-17 | De kernregistratie beheert de verbintenissen tot en met onderwijseenheid en examen |
| [0057](0057-planning-en-rooster-beheren-de-verbintenissen-onder-de-onderwijseenheid.md) | 2026-12-17 | Het planningssysteem en het roostersysteem beheren de verbintenissen onder de onderwijseenheid |
| [0058](0058-studentvolgsysteem-meldt-de-afronding-aan-de-krs.md) | 2026-12-17 | Het studentvolgsysteem meldt de afronding van opleiding en onderwijseenheid aan de kernregistratie |
| [0059](0059-catalogus-vraagt-een-wijziging-aan-bij-de-curriculum-ontwerptool.md) | 2026-12-17 | De onderwijscatalogus vraagt een wijziging in het ontwerp aan bij de curriculum-ontwerptool |
| [0060](0060-intekening-is-verzoek-tot-aanbod-op-grofmazig-aanbod.md) | 2026-12-17 | Een intekening is een verzoek tot aanbod en hangt aan grofmazig aanbod |
| [0061](0061-resultaat-rijpt-van-beoordeling-naar-vastgesteld-resultaat.md) | 2026-12-17 | Een resultaat rijpt van beoordeling naar vastgesteld resultaat, bijgehouden in het studentvolgsysteem |

## Vervallen besluiten

| Nr | Datum | Besluit | Waarom vervallen |
| --- | --- | --- | --- |
| [0001](0001-publieke-repo-en-samenwerkingsmodel.md) | 2026-03-25 | Publieke repository als bron van waarheid | Een werkafspraak; staat onder Bijdragen in het README |
| [0002](0002-prioriteitsketen-catalogus-drielagen-fundament.md) | 2026-03-25 | Eerst de keten curriculumontwerp naar catalogus | Een projectprioritering |
| [0003](0003-student-kiest-leeruitkomsten-domeinprincipes.md) | 2026-03-25 | Domeinprincipes: student kiest, leeruitkomsten | Domeinprincipes en werkwijze; de gevolgen staan in eigen besluiten |
| [0010](0010-archimatemodel-werkafspraken.md) | 2026-03-31 | Werkafspraken rond het ArchiMate-model | Een werkafspraak voor de meta-repository |
| [0020](0020-happy-flow-curriculumontwerp-onderwijscatalogus.md) | 2026-05-01 | Curriculumontwerp en catalogus: hergebruik op leeruitkomsten, publicatie door de catalogus | Vervangen door ADR 0049 en 0059: de curriculum-ontwerptool beheert het ontwerp |
| [0023](0023-leeruitkomsten-als-opaque-sleutels-in-koppeling-oc-p-en-r.md) | 2026-07-23 | Leeruitkomsten als opaque sleutels | Vervangen door 0026 |
| [0024](0024-consolidatie-architectuurprincipes.md) | 2026-04-09 | Consolidatie van de architectuurprincipes | Het verslag van een herziening; de uitkomst staat in de principes |
| [0042](0042-documentindeling-per-koppeling.md) | 2026-07-23 | Koppelingspecificaties per koppeling in een eigen map | De repository deelt in per interactieketen |

## Een besluit toevoegen

Kopieer [`template.md`](template.md) en noem het bestand `NNNN-korte-titel.md`, met het eerstvolgende vrije nummer, en zet het met zijn datum in de tabel met besluiten. Een ADR draagt een datum, een status en vier delen: Context, Overwogen opties, Besluit en Impact. De impact omvat ook de gevolgen voor het ArchiMate-model in de meta-repository. Een ADR legt één besluit vast; komen er twee besluiten uit één overleg, dan zijn het twee ADR's.

Vervangt een nieuw besluit een bestaand besluit, zet het oude dan in dezelfde pull request op `vervallen`, met een verwijzing naar het nieuwe, en verplaats het naar de tabel met vervallen besluiten. Een nummer wordt niet opnieuw uitgegeven.

Elke pull request wordt aan de besluiten getoetst door [`scripts/check-adr.py`](../../scripts/check-adr.py). Die controleert de opbouw en de status van elk besluit, en of de tabellen hierboven elk besluit noemen met de datum die het zelf draagt. Een actief besluit krijgt daar in dezelfde pull request een plek in het register: de regels die nagaan wat het besluit vastlegt, de reden waarom er niets na te gaan is, of een open punt als het toetsbaar is maar de repository het nog niet volgt. Een vervallen besluit gaat uit het register, want het geldt niet meer. Zonder die plek faalt de controle.

## Nummering

De besluiten 0001 tot en met 0023 komen uit één doorlopende reeks. Nummer **0024** is een uitzondering: dat besluit droeg in de bron het nummer 0006, maar dat nummer was daar al bezet door *Studentoriëntatie als ketenfase*. In de meta-repository leven die twee besluiten op verschillende branches, waardoor de botsing daar niet opviel. Bij het samenbrengen kon één van beide zijn nummer houden; de doorlopende reeks won, en *Consolidatie architectuurprincipes* kreeg het eerstvolgende vrije nummer. Verwijzingen naar "ADR 0006" in ouder materiaal kunnen dus twee dingen betekenen. Binnen deze repository is 0006 altijd *Studentoriëntatie als ketenfase*.

De besluiten 0028 tot en met 0047 zijn in december 2026 afgesplitst uit besluiten die meer dan één besluit bevatten. Ze dragen de datum van het oorspronkelijke besluit, en zijn daardoor ouder dan hun nummer doet vermoeden.
