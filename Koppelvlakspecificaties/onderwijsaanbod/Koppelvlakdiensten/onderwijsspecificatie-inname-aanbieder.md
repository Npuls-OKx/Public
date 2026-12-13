# Onderwijsspecificatie-inname-aanbieder

Het implementerende component neemt een elders ontworpen onderwijsspecificatie aan, stelt hem vast en bevestigt de opname. Dit is de enige inkomende dienst: de specificatie stroomt hier naar het implementerende component toe. Het aanleverende component implementeert [onderwijsspecificatie-inname-afnemer](onderwijsspecificatie-inname-afnemer.md).

## Verplichtingen

Een component dat deze dienst implementeert:

- neemt een aangeleverde specificatiestructuur aan en valideert haar vorm.
- valideert bij opname dat de studielast van onderliggende delen optelt naar het bovenliggende niveau, en wijst af wanneer dat niet klopt.
- bevestigt de opname, of keurt af met een reden die de aanleverende partij kan verwerken.
- kent de opgenomen specificatie een eigen identiteit en versie toe.
- neemt een levering in haar geheel aan of wijst haar in haar geheel af; bij afwijzing blijft de eigen toestand zoals die was.
- houdt de uitkomst van een aangenomen levering opvraagbaar op haar leverings-id, zodat een gemiste melding alsnog te halen is.

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/onderwijsspecificaties` | POST | — | [education-specification.json](../../../Informatie-en-gegevensmodellen/schemas/education-specification.json): leeruitkomsten, specificatiestructuur en regelsets | 202: [intake-outcome.json](../../../Informatie-en-gegevensmodellen/schemas/intake-outcome.json) met status `ontvangen`; 400 en 409: [intake-rejection.json](../../../Informatie-en-gegevensmodellen/schemas/intake-rejection.json) | 202, 400, 409 |
| `/examenplanspecificaties` | POST | — | [result-structure.json](../../../Informatie-en-gegevensmodellen/schemas/result-structure.json): examenplan, resultaateenheden en toetsonderdelen | als bij `/onderwijsspecificaties` | 202, 400, 409 |
| `/leveringen/{leveringId}` | GET | — | — | [intake-outcome.json](../../../Informatie-en-gegevensmodellen/schemas/intake-outcome.json): de huidige toestand van de levering | 200, 404 |

Een afkeuring bij de poort komt synchroon terug, als 400 met de bevindingen, of als 409 wanneer de versie van de wortel al bekend is. Er ontstaat dan geen levering. Een afkeuring na aanname, bijvoorbeeld omdat de studielast niet optelt, meldt het component met [verwerkingsuitkomst-aanbieder](../../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-aanbieder.md). De lading is dan [intake-outcome.json](../../../Informatie-en-gegevensmodellen/schemas/intake-outcome.json) met status `afgekeurd`. Een bevinding draagt een code, een omschrijving en de plek in de lading als JSON Pointer, in de vorm van [intake-finding.json](../../../Informatie-en-gegevensmodellen/schemas/intake-finding.json).

De endpoints volgen de uitwerking in [IS-OA-01 Ontwerp naar de catalogus](https://github.com/Npuls-OKx/meta/blob/0dd496c8f559b905061bcd93ce57e07ff52d47a2/architecture/docs/specificatie/interactieketen-onderwijsaanbod/is-oa-01.md) en zijn nog niet vastgesteld. Daar staan ook de toetsen per moment en de foutcodes.

## Gebruikt in

- [Specificatie ter vaststelling aanbieden](../Koppelingen/specificatie-ter-vaststelling-aanbieden.md)
