# Verwerkingsuitkomst-aanbieder

Het implementerende component maakt bekend wat zijn verwerking van een aangeleverde structuur heeft opgeleverd, met een referentie naar wat daarbij is aangemaakt. Aan de andere kant staat een component dat [verwerkingsuitkomst-afnemer](verwerkingsuitkomst-afnemer.md) implementeert.

## Verplichtingen

Een component dat deze dienst implementeert:

- meldt de uitkomst: ontvangen, gestart, gelukt, niet gelukt of afgekeurd, tenzij de koppeling eigen statussen vastlegt.
- onderscheidt niet-terminale van terminale uitkomsten, zodat de afnemer weet wanneer hij zijn eigen status mag bijstellen.
- draagt bij een geslaagde verwerking een referentie naar wat is aangemaakt, en niet de instantie zelf ([U3](../uitgangspunten.md#u3-resource-eigenaarschap)).
- draagt bij afkeuring of falen de reden, in een vorm die de afnemer kan verwerken.
- behandelt afkeuring als geldige uitkomst: niet kunnen of niet willen verwerken is een antwoord, geen fout.

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

Geen eigen endpoint: het component verstuurt de uitkomst alleen. De endpoints die haar aannemen staan bij [verwerkingsuitkomst-afnemer](verwerkingsuitkomst-afnemer.md); welk endpoint een koppeling gebruikt, staat in de tabel hieronder.

## De uitkomsten

| Status | Sluit de verwerking af | Wat de aanbieder meldt | Wat de afnemer daarop doet |
|---|---|---|---|
| `ontvangen` | nee | wat is aangeleverd of opgehaald, is aangenomen | wacht de uitkomst af |
| `gestart` | nee | de verwerking loopt | wacht de uitkomst af |
| `gelukt` | ja | de verwerking is geslaagd, met de verwijzing naar wat is aangemaakt | gebruikt de verwijzing, en haalt het aangemaakte op wanneer hij de inhoud nodig heeft |
| `nietGelukt` | ja | de verwerking liep vast, met de reden of de verwijzing naar waar die te lezen is | leest de reden en biedt zo nodig opnieuw aan |
| `afgekeurd` | ja | wat is aangeboden, is afgekeurd, met de reden | herstelt en biedt opnieuw aan; wat hij aanbood blijft beschikbaar |

Welk endpoint de uitkomst aanneemt en welke verwijzing zij draagt, hangt af van de koppeling.

| Koppeling | Endpoint | Lading | Wat de uitkomst draagt |
|---|---|---|---|
| [Specificatie ter vaststelling aanbieden](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/specificatie-ter-vaststelling-aanbieden.md) | `verwerkingsuitkomst` | [intake-outcome.json](../../Informatie-en-gegevensmodellen/schemas/intake-outcome.json) | het `leveringId`; bij `gelukt` de toegekende identiteit en versie, bij `afgekeurd` en `nietGelukt` de bevindingen. Zie [de toestanden van een levering](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/onderwijsspecificatie-inname-aanbieder.md#de-toestanden-van-een-levering) |
| [Opleidingsaanbod aanmaken](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/opleidingsaanbod-aanmaken.md) | `verwerkingsuitkomst` | [processing-status.json](../../Informatie-en-gegevensmodellen/schemas/processing-status.json) | de verwijzing naar de specificatie; bij `gelukt` en `nietGelukt` het `opleidingsaanbodId`. De knelpunten staan niet in de melding maar per laag in het aanbod, dat de afnemer ophaalt bij [planbaar-onderwijsaanbod-aanbieder](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/planbaar-onderwijsaanbod-aanbieder.md) |
| [Aanmelding aanleveren](../../Koppelvlakspecificaties/student-instroom/Koppelingen/aanmelding-aanleveren.md) | `aanmelding-verwerkt` | nog niet vastgelegd | de toestand van de aanmelding; bij aanname de verbintenissen die zijn ontstaan, bij afwijzing de reden |
| [Leergelegenheden roosteren](../../Koppelvlakspecificaties/student-instroom/Koppelingen/leergelegenheden-roosteren.md) | `roosteropdracht-verwerkt` | [scheduling-result.json](../../Informatie-en-gegevensmodellen/schemas/scheduling-result.json) | in plaats van de statussen hierboven `geroosterd`, `deelsGeroosterd` of `nietRealiseerbaar`, met de roosteruitkomst: per lesgelegenheid het tijdstip, het lokaal en de docent, en de knelpunten waar roosteren niet lukte. Uitgeschreven in het [voorbeeld roosteruitkomst](../../Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-roosteruitkomst) |
| [Leeromgeving inrichten](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/leeromgeving-inrichten.md) | `verwerkingsuitkomst` | [arrangement-status.json](../../Informatie-en-gegevensmodellen/schemas/arrangement-status.json) | de verwijzing naar de specificatie; in plaats van `gelukt` en `nietGelukt` de statussen `ingericht`, met de verwijzing naar de inrichting, en `nietIngericht`, met de reden in leesbare tekst |

Draagt het schema een `eventId`, dan herkent de afnemer een herhaalde melding daaraan ([Hoe een operatie beschreven staat](README.md#hoe-een-operatie-beschreven-staat)).

## Gebruikt in

- [Specificatie ter vaststelling aanbieden](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/specificatie-ter-vaststelling-aanbieden.md)
- [Opleidingsaanbod aanmaken](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/opleidingsaanbod-aanmaken.md)
- [Opleidingsaanbod herplannen](../../Koppelvlakspecificaties/bijsturen/Koppelingen/opleidingsaanbod-herplannen.md)
- [Late wijziging toetsen](../../Koppelvlakspecificaties/bijsturen/Koppelingen/late-wijziging-toetsen.md)
- [Leeromgeving inrichten](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/leeromgeving-inrichten.md)
- [Leeromgeving bijwerken](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/leeromgeving-bijwerken.md)
- [Nominaal template inrichten](../../Koppelvlakspecificaties/student-instroom/Koppelingen/nominaal-template-inrichten.md)
- [Aanmelding aanleveren](../../Koppelvlakspecificaties/student-instroom/Koppelingen/aanmelding-aanleveren.md)
- [Leergelegenheden roosteren](../../Koppelvlakspecificaties/student-instroom/Koppelingen/leergelegenheden-roosteren.md)
- [Examenplanwijziging toetsen](../../Koppelvlakspecificaties/nog-geen-keten/Koppelingen/examenplanwijziging-toetsen.md)
