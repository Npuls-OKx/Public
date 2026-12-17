# Wijzigingen in onderwijsspecificaties bereiken afnemers via publish-subscribe, niet alleen via ophalen

Datum: 2026-05-01

Status: actief

## Context

In het [overleg over informatiestromen en de hoofdplaat van 1 mei 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260501_nde_nvd_informatie_stromen_hoofdplaat/summary.md) is vastgesteld dat voor mutaties op specificaties in de onderwijscatalogus (OC) een punt-tot-puntkoppeling waarbij de afnemer op verzoek ophaalt, onvoldoende is. Het gewenste patroon is publish-subscribe: een publisher plaatst gebeurtenissen op een topic op een message bus, en abonnees ontvangen die. Zo krijgen de curriculumontwerptool (CO) en andere deelnemers een gebeurtenis wanneer relevante uuid's in hun programma's wijzigen. Samenwerking over instellingen heen via een broker is genoemd als verlengstuk.

## Overwogen opties

- **Alleen ophalen via REST door de CO.** Eenvoudig, maar wijzigingen worden gemist, er ontstaan race conditions, en de integriteit is onduidelijk bij langlopende curriculumprojecten.
- **Gebeurtenisgedreven synchronisatie via publish-subscribe (gekozen).** Het vraagt een bus met topics, idempotentie en monitoring ([ADR 0018](0018-enterprise-messaging-patronen-voor-betrouwbare-koppelvlakken.md)).

## Besluit

Voor wijzigingen in onderwijsspecificaties, en vergelijkbare kernobjecten van de OC, is het doelpatroon gebeurtenisgedreven synchronisatie via publish-subscribe op een bus, niet uitsluitend ophalen. Het patroon sluit aan op de messagingeisen voor de hele keten in ADR 0018.

De curriculum-ontwerptool (CO) publiceert de wijzigingen in het ontwerp, en de OC is abonnee die het ontwerp verder verspreidt ([ADR 0049](0049-curriculum-ontwerptool-maakt-en-beheert-de-onderwijsspecificaties.md)). Wijzigingen in wat de OC zelf beheert, zoals de publicatiestatus, publiceert de OC.

## Impact

- Bijgesteld op 2026-12-17: de richting volgt [ADR 0049](0049-curriculum-ontwerptool-maakt-en-beheert-de-onderwijsspecificaties.md) en [ADR 0059](0059-catalogus-vraagt-een-wijziging-aan-bij-de-curriculum-ontwerptool.md).
- Dit besluit past de patronen van ADR 0018 toe op de synchronisatie tussen CO en OC.
- Publish-subscribe binnen één ecosysteem sluit aan bij de gefaseerde scope van [ADR 0008](0008-scope-planning-eerst-intra-instelling.md).
- Een melding draagt de aanleiding en een verwijzing; de afnemer haalt de resource zelf op. Dat staat als [U4 Event notification](../../Algemeen/uitgangspunten.md#u4-event-notification) in de uitgangspunten.
- In het ArchiMate-model in de meta-repository worden integratie en messaging (topic, abonnement) voor gebeurtenissen over gewijzigde specificaties toegevoegd of gelabeld.
