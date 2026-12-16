# Koppelvlakdiensten

Een koppelvlakdienst is het contract waarmee een component een deel van zijn gedrag over een koppeling aanbiedt of afneemt. Diensten zijn de bouwstenen waaruit een [koppeling](../Koppelingen/README.md) wordt samengesteld. De dienst zegt wát er moet kunnen, niet welk systeem het doet: elk component kan hem implementeren, en een component implementeert er meestal meer dan één. Op elke dienstpagina is de handelende partij daarom het component dat de dienst implementeert, en niemand anders; waar die dienst voor dient blijkt uit de koppeling die hem inzet, onder **Gebruikt in**.

Een aanbieder zorgt dat hij een gegeven of een functionaliteit levert; een afnemer zorgt dat hij die kan afnemen. Dat zijn **twee losse diensten**, niet twee kanten van één, en op een pagina staan daarom alleen verplichtingen van één van beide richtingen. Een component dat onderwijsspecificaties publiceert implementeert `onderwijsspecificatiestructuur-aanbieder`; een component dat ze wil gebruiken implementeert `onderwijsspecificatiestructuur-afnemer`. Beide zijn zelfstandig te implementeren; een versie draagt alleen de koppeling die ze inzet ([release management §4.2](../release-management/release-management.md#42-een-koppeling-draagt-haar-eigen-versie)).

**Wie gegevens aanneemt, heeft een endpoint.** Krijgt een component gegevens toegestuurd, dan heeft het een endpoint nodig: de verzender moet ze ergens heen sturen. Een dienst zonder eigen endpoint neemt dus niets aan; het component haalt op of verstuurt alleen. Haalt het op, dan staat op de dienstpagina dat ophalen vereist is.

Met welk patroon een dienst wordt gebruikt is een keuze van de berichtstroom die hem inzet, niet een eigenschap van de dienst.

Een dienst staat in de map van de interactieketen die hem als eerste nodig heeft; een latere keten verwijst ernaar. Hier staan alleen de diensten die elke keten gebruikt.

| Interactieketen | Aanbieder | Afnemer | Waarover |
|---|---|---|---|
| [Onderwijsaanbod](../../Koppelvlakspecificaties/onderwijsaanbod/README.md) | [onderwijsspecificatiestructuur](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/onderwijsspecificatiestructuur-aanbieder.md) | [onderwijsspecificatiestructuur](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/onderwijsspecificatiestructuur-afnemer.md) | De vastgestelde specificatiestructuur met haar versies |
| [Onderwijsaanbod](../../Koppelvlakspecificaties/onderwijsaanbod/README.md) | [onderwijsspecificatie-inname](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/onderwijsspecificatie-inname-aanbieder.md) | [onderwijsspecificatie-inname](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/onderwijsspecificatie-inname-afnemer.md) | Een elders ontworpen specificatie vaststellen en opnemen |
| [Onderwijsaanbod](../../Koppelvlakspecificaties/onderwijsaanbod/README.md) | [planbaar-onderwijsaanbod](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/planbaar-onderwijsaanbod-aanbieder.md) | [planbaar-onderwijsaanbod](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/planbaar-onderwijsaanbod-afnemer.md) | Aanbod in het stadium tussen specificatie en rooster |
| [Onderwijsaanbod](../../Koppelvlakspecificaties/onderwijsaanbod/README.md) | [aanmeldbaar-onderwijsaanbod](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/aanmeldbaar-onderwijsaanbod-aanbieder.md) | [aanmeldbaar-onderwijsaanbod](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/aanmeldbaar-onderwijsaanbod-afnemer.md) | Aanbod waarvoor aanmelding openstaat, in de snede die aanmelden vraagt |
| [Onderwijsaanbod](../../Koppelvlakspecificaties/onderwijsaanbod/README.md) | [leermiddelkoppeling](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/leermiddelkoppeling-aanbieder.md) | [leermiddelkoppeling](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/leermiddelkoppeling-afnemer.md) | De gelegde koppeling naar leermiddelen |
| [Student-instroom](../../Koppelvlakspecificaties/student-instroom/README.md) | [geroosterd-onderwijsaanbod](../../Koppelvlakspecificaties/student-instroom/Koppelvlakdiensten/geroosterd-onderwijsaanbod-aanbieder.md) | [geroosterd-onderwijsaanbod](../../Koppelvlakspecificaties/student-instroom/Koppelvlakdiensten/geroosterd-onderwijsaanbod-afnemer.md) | Aanbod in het laatste stadium, per periode |
| [Student-instroom](../../Koppelvlakspecificaties/student-instroom/README.md) | [verbintenistoestand](../../Koppelvlakspecificaties/student-instroom/Koppelvlakdiensten/verbintenistoestand-aanbieder.md) | [verbintenistoestand](../../Koppelvlakspecificaties/student-instroom/Koppelvlakdiensten/verbintenistoestand-afnemer.md) | De toestand van de onderwijsverbintenis per niveau |
| [Student-instroom](../../Koppelvlakspecificaties/student-instroom/README.md) | [resultaatstructuur](../../Koppelvlakspecificaties/student-instroom/Koppelvlakdiensten/resultaatstructuur-aanbieder.md) | [resultaatstructuur](../../Koppelvlakspecificaties/student-instroom/Koppelvlakdiensten/resultaatstructuur-afnemer.md) | Toetsonderdelen, weging en aggregatie |
| [Student-instroom](../../Koppelvlakspecificaties/student-instroom/README.md) | [aanmelding-inname](../../Koppelvlakspecificaties/student-instroom/Koppelvlakdiensten/aanmelding-inname-aanbieder.md) | [aanmelding-inname](../../Koppelvlakspecificaties/student-instroom/Koppelvlakdiensten/aanmelding-inname-afnemer.md) | Een elders gedane aanmelding aannemen en haar toestand opvraagbaar houden |
| [Student-instroom](../../Koppelvlakspecificaties/student-instroom/README.md) | [plaatsingsgroep](../../Koppelvlakspecificaties/student-instroom/Koppelvlakdiensten/plaatsingsgroep-aanbieder.md) | [plaatsingsgroep](../../Koppelvlakspecificaties/student-instroom/Koppelvlakdiensten/plaatsingsgroep-afnemer.md) | De plaatsingsgroepen met de studenten erin |
| [Student-instroom](../../Koppelvlakspecificaties/student-instroom/README.md) | [roosteropdracht-inname](../../Koppelvlakspecificaties/student-instroom/Koppelvlakdiensten/roosteropdracht-inname-aanbieder.md) | [roosteropdracht-inname](../../Koppelvlakspecificaties/student-instroom/Koppelvlakdiensten/roosteropdracht-inname-afnemer.md) | Een roosteropdracht aannemen en haar toestand opvraagbaar houden |
| Gedeeld | [verwerkingsuitkomst](verwerkingsuitkomst-aanbieder.md) | [verwerkingsuitkomst](verwerkingsuitkomst-afnemer.md) | Wat een verwerking heeft opgeleverd, met referentie naar het aangemaakte |
| Gedeeld | [afleverabonnement](afleverabonnement-aanbieder.md) | [afleverabonnement](afleverabonnement-afnemer.md) | Vastleggen waar en waarvoor een partij meldingen wil ontvangen |
| [Nog geen keten](../../Koppelvlakspecificaties/nog-geen-keten/README.md) | [keuzeregelset](../../Koppelvlakspecificaties/nog-geen-keten/Koppelvlakdiensten/keuzeregelset-aanbieder.md) | [keuzeregelset](../../Koppelvlakspecificaties/nog-geen-keten/Koppelvlakdiensten/keuzeregelset-afnemer.md) | De regels die keuzeruimte begrenzen, los van de items |
| [Nog geen keten](../../Koppelvlakspecificaties/nog-geen-keten/README.md) | [onderwijsaanbod-zoekvraag](../../Koppelvlakspecificaties/nog-geen-keten/Koppelvlakdiensten/onderwijsaanbod-zoekvraag-aanbieder.md) | [onderwijsaanbod-zoekvraag](../../Koppelvlakspecificaties/nog-geen-keten/Koppelvlakdiensten/onderwijsaanbod-zoekvraag-afnemer.md) | Aanbod doorzoeken op criteria uit de leervraag |
| [Nog geen keten](../../Koppelvlakspecificaties/nog-geen-keten/README.md) | [onderwijsaanbod-haalbaarheidstoets](../../Koppelvlakspecificaties/nog-geen-keten/Koppelvlakdiensten/onderwijsaanbod-haalbaarheidstoets-aanbieder.md) | [onderwijsaanbod-haalbaarheidstoets](../../Koppelvlakspecificaties/nog-geen-keten/Koppelvlakdiensten/onderwijsaanbod-haalbaarheidstoets-afnemer.md) | Een voorstel beoordelen vóór vastlegging |
| [Nog geen keten](../../Koppelvlakspecificaties/nog-geen-keten/README.md) | [kiesbaarheidsbepaling](../../Koppelvlakspecificaties/nog-geen-keten/Koppelvlakdiensten/kiesbaarheidsbepaling-aanbieder.md) | [kiesbaarheidsbepaling](../../Koppelvlakspecificaties/nog-geen-keten/Koppelvlakdiensten/kiesbaarheidsbepaling-afnemer.md) | Wat een student op elk niveau mag kiezen |
| [Nog geen keten](../../Koppelvlakspecificaties/nog-geen-keten/README.md) | [behaalde-leeruitkomst](../../Koppelvlakspecificaties/nog-geen-keten/Koppelvlakdiensten/behaalde-leeruitkomst-aanbieder.md) | [behaalde-leeruitkomst](../../Koppelvlakspecificaties/nog-geen-keten/Koppelvlakdiensten/behaalde-leeruitkomst-afnemer.md) | Wat een student heeft behaald, met bewijsvoering |

## Hoe een operatie beschreven staat

Een operatie is een pad met een methode erop, of een melding: `GET /onderwijsspecificaties/{id}` is er een, `specificatie-beschikbaar` een andere. Een dienstpagina beschrijft onder **Operaties** per operatie de parameters, de lading en wat elke statuscode betekent. Het contract staat bij de dienst die het endpoint bouwt; de tegenhanger verwijst ernaar.

Wie het endpoint bouwt verschilt per patroon. Bij een melding is dat omgekeerd aan wat de naam doet verwachten.

| Patroon | Wie levert het gegeven | Wie bouwt het endpoint | Wie roept aan |
|---|---|---|---|
| Ophalen | de aanbieder | de aanbieder | de afnemer |
| Aanleveren | de afnemer | de aanbieder | de afnemer |
| Melden | de aanbieder | de afnemer, op zijn afleveradres | de aanbieder |

Wat voor elke operatie geldt, staat hier en niet op elke pagina opnieuw.

- **Een opvraag is alleen-lezen.** Een `GET` heeft geen neveneffect, en herhalen levert hetzelfde resultaat. Een parameter verandert het endpoint niet: het pad blijft gelijk en de parameters staan in de query string.
- **Een melding is een `POST` naar het afleveradres van de afnemer.** Dat adres is de `callbackUrl` die de afnemer heeft vastgelegd met [Afleverabonnement registreren](../Koppelingen/afleverabonnement-registreren.md).
- **`200 OK` op een melding bevestigt de ontvangst, niet het oordeel.** Het antwoord draagt geen lading. Wat de ontvanger van de inhoud vindt, meldt hij waar de koppeling daarin voorziet met [verwerkingsuitkomst](verwerkingsuitkomst-aanbieder.md).
- **Blijft de bevestiging uit, dan herhaalt de verzender.** Hij doet dat met oplopende tussenpozen (exponential backoff) en zet de melding daarna apart (dead letter queue). De afnemer haalt wat hij miste alsnog op met [Reconciliatie](../Koppelingen/reconciliatie.md).
- **Een herhaalde melding heeft geen extra effect.** Draagt het schema van de melding een `eventId`, dan herkent de ontvanger de herhaling daaraan. Draagt het dat niet, dan herkent hij haar aan de inhoud: dezelfde verwijzing met dezelfde versie of dezelfde overgang.
- **Een fout op een opvraag draagt nog geen lading.** `400` zegt dat een parameter niet klopt, `404` dat het gevraagde niet bestaat; de aanroeper corrigeert en bepaalt zelf of hij het opnieuw probeert. Een foutmodel voor deze antwoorden volgt. Waar een operatie wel een foutlading draagt, staat dat bij de operatie.

## Wat op elke dienst drukt

Deze eisen gelden voor elke dienst in de tabel:

- Betrouwbare aflevering, idempotente verwerking, dead letter-afhandeling en volgorde waar die semantisch telt ([ADR 0018](../../Referentiemateriaal/adr/0018-enterprise-messaging-patronen-voor-betrouwbare-koppelvlakken.md)).
- Authenticatie via OAuth 2.0 Client Credentials, met een eigen token-endpoint per aanbieder ([auth-standaard](../auth-standaard.md)).
- Hoogstens twee gelijktijdig actieve majors per koppeling, zodat een afnemer tijd heeft om over te stappen.
- Het bericht ligt vast, het kanaal niet ([U5](../uitgangspunten.md#u5-bericht-versus-kanaal)).
