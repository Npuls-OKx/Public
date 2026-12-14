# Verwerkingsuitkomst-afnemer

Het implementerende component neemt de uitkomst van een verwerking af en stelt zijn eigen beeld daarop bij. Aan de andere kant staat een component dat [verwerkingsuitkomst-aanbieder](verwerkingsuitkomst-aanbieder.md) implementeert.

## Verplichtingen

Een component dat deze dienst implementeert:

- neemt elke uitkomst aan, ook een niet-terminale, en bevestigt de ontvangst.
- stelt de eigen afgeleide status alleen bij op een terminale uitkomst.
- behandelt afkeuring als geldige uitkomst en niet als fout van het kanaal.
- haalt het aangemaakte op via de meegeleverde referentie wanneer hij het wil inzien.

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `verwerkingsuitkomst` | POST | — | [processing-status.json](../../Informatie-en-gegevensmodellen/schemas/processing-status.json) | — | 200 |

Bij [Specificatie ter vaststelling aanbieden](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/specificatie-ter-vaststelling-aanbieden.md) draagt de uitkomst daarnaast het leverings-id en de bevindingen, in de vorm van [intake-outcome.json](../../Informatie-en-gegevensmodellen/schemas/intake-outcome.json). Een uitkomst met een specificatieverwijzing valideert ook tegen processing-status.json.

Wat elke status betekent en welke lading de uitkomst per koppeling draagt, staat bij [verwerkingsuitkomst-aanbieder](verwerkingsuitkomst-aanbieder.md#de-uitkomsten).

## Gebruikt in

- [Specificatie ter vaststelling aanbieden](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/specificatie-ter-vaststelling-aanbieden.md)
- [Opleidingsaanbod aanmaken](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/opleidingsaanbod-aanmaken.md)
- [Opleidingsaanbod herplannen](../../Koppelvlakspecificaties/bijsturen/Koppelingen/opleidingsaanbod-herplannen.md)
- [Late wijziging toetsen](../../Koppelvlakspecificaties/bijsturen/Koppelingen/late-wijziging-toetsen.md)
- [Leeromgeving inrichten](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/leeromgeving-inrichten.md)
- [Leeromgeving bijwerken](../../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/leeromgeving-bijwerken.md)
- [Nominaal template inrichten](../../Koppelvlakspecificaties/student-instroom/Koppelingen/nominaal-template-inrichten.md)
- [Examenplanwijziging toetsen](../../Koppelvlakspecificaties/nog-geen-keten/Koppelingen/examenplanwijziging-toetsen.md)
