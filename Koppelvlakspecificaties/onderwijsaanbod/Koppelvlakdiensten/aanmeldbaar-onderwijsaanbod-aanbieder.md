# Aanmeldbaar-onderwijsaanbod-aanbieder

Het implementerende component maakt bekend dat onderwijsaanbod aanmeldbaar is, en stelt het deel van dat aanbod beschikbaar dat een afnemer nodig heeft om aanmelding en inschrijving mogelijk te maken. Aan de andere kant staat een component dat [aanmeldbaar-onderwijsaanbod-afnemer](aanmeldbaar-onderwijsaanbod-afnemer.md) implementeert.

## Verplichtingen

Een component dat deze dienst implementeert:

- maakt bekend dat een aanbodinstantie aanmeldbaar is, met een verwijzing en niet met de inhoud.
- stelt het aanmeldbare aanbod beschikbaar op id, met de versie als parameter en de laatst gepubliceerde als standaard.
- stelt daarnaast de delta tussen twee versies beschikbaar, zodat de afnemer kan kiezen wat hij ophaalt ([U11](../../../Algemeen/uitgangspunten.md#u11-toekomstvaste-endpoints-volledige-structuur-en-delta)).
- stelt een lijst beschikbaar met filter op cohort, status en wijzigingsmoment, zodat een afnemer kan vaststellen wat hij mist.
- levert alleen wat aanmelden vraagt: het opleidingsaanbod en het opleidingsprogramma-aanbod met aanmeldvenster, capaciteit en herkomst. Groepen, knelpunten en de lagen daaronder blijven bij de bezitter ([U3](../../../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap)).

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/aanmeldbaar-aanbod/{id}` | GET | `versie`, optioneel, standaard laatst gepubliceerd | — | [offering-open-for-application.json](../../../Informatie-en-gegevensmodellen/schemas/offering-open-for-application.json) | 200, 400, 404 |
| `/aanmeldbaar-aanbod/{id}/delta` | GET | `van` en `naar`, beide verplicht | — | JSON Patch (RFC 6902), [education-offering-delta.json](../../../Informatie-en-gegevensmodellen/schemas/education-offering-delta.json) | 200, 400, 404 |
| `/aanmeldbaar-aanbod` | GET | `cohort`, optioneel; `status`, optioneel, standaard `aanmeldbaar`; `gewijzigdSinds`, optioneel | — | Lijst van [offering-reference.json](../../../Informatie-en-gegevensmodellen/schemas/offering-reference.json) | 200, 400 |

Het bekendmaken vraagt geen endpoint van de aanbieder: de melding landt op het endpoint van de afnemer.

De endpoints volgen de uitwerking in [IS-OA-05 Aanmeldbaar aanbod naar de kernregistratie](https://github.com/Npuls-OKx/meta/blob/0dd496c8f559b905061bcd93ce57e07ff52d47a2/architecture/docs/specificatie/interactieketen-onderwijsaanbod/is-oa-05.md) en zijn nog niet vastgesteld.

## Gebruikt in

- [Inschrijfbaar aanbod ontsluiten](../Koppelingen/inschrijfbaar-aanbod-ontsluiten.md)
