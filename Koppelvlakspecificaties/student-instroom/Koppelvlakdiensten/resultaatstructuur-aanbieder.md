# Resultaatstructuur-aanbieder

Het implementerende component stelt de resultaatstructuur beschikbaar: welke toetsonderdelen er zijn, hoe zij wegen en hoe zij aggregeren naar het bovenliggende niveau. Aan de andere kant staat een component dat [resultaatstructuur-afnemer](resultaatstructuur-afnemer.md) implementeert.

## Verplichtingen

Een component dat deze dienst implementeert:

- stelt de resultaatstructuur beschikbaar op id, met versie.
- maakt bekend dat de structuur beschikbaar is en dat zij is gewijzigd.
- draagt bij een wijziging de wijzigingsklasse mee, zodat de afnemer kan bepalen of hij hem kan doorvoeren.
- houdt een eerdere versie beschikbaar, zodat een afnemer die op lopende verbintenissen kan blijven toepassen.

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/examenplanspecificaties/{id}` | GET | `versie`, optioneel, standaard laatst gepubliceerd | — | [result-structure.json](../../../Informatie-en-gegevensmodellen/schemas/result-structure.json): toetsonderdelen, weging en aggregatie | 200, 400, 404 |

Het endpoint heet naar de resource, `examenplanspecificaties`, en levert de resultaatstructuur. Welke van de twee namen leidend is, is nog niet vastgelegd.

Implementeert de curriculum-ontwerptool deze dienst, dan draagt het endpoint ook de uitvoeringskenmerken van de toetsonderdelen, in de vorm van de overlay [education-design.json](../../../Informatie-en-gegevensmodellen/schemas/education-design.json).

## Gebruikt in

- [Resultaatstructuur ophalen](../Koppelingen/resultaatstructuur-ophalen.md)
- [Onderwijsontwerp ophalen](../../onderwijsaanbod/Koppelingen/onderwijsontwerp-ophalen.md)
