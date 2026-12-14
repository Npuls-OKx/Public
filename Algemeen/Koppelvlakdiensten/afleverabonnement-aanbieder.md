# Afleverabonnement-aanbieder

Het implementerende component stelt de mogelijkheid beschikbaar om vast te leggen waar en waarvoor een ander component meldingen wil ontvangen. Elk component dat meldingen doet kan deze dienst implementeren; aan de andere kant staat een component dat [afleverabonnement-afnemer](afleverabonnement-afnemer.md) implementeert.

## Verplichtingen

Een component dat deze dienst implementeert:

- neemt een registratie aan met een afleveradres en de soorten meldingen waarvoor die geldt.
- maakt herregistratie idempotent op de combinatie van adres en soort: de vorige wordt overschreven, er ontstaat geen dubbele aflevering.
- bevestigt met een identiteit waarmee de registratie later te wijzigen of in te trekken is.

### Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/abonnementen` | POST | — | [subscription.json](../../Informatie-en-gegevensmodellen/schemas/subscription.json): `callbackUrl` en de soorten meldingen | Abonnement-id | 201, 400 |

## Operaties

Wat voor elke operatie geldt, staat in [Hoe een operatie beschreven staat](README.md#hoe-een-operatie-beschreven-staat).

### `POST /abonnementen`

| | |
|---|---|
| Lading | [subscription.json](../../Informatie-en-gegevensmodellen/schemas/subscription.json): de `callbackUrl` en de `events`, de soorten meldingen waarop het abonnement slaat |
| `201 Created` | het abonnement met zijn `id` |
| `400 Bad Request` | een onbekende soort melding, of een `callbackUrl` die de aanbieder niet kan gebruiken |
| Herhaling | een registratie met dezelfde `callbackUrl` en dezelfde soort overschrijft de vorige |

De soorten meldingen zijn een gesloten lijst, de enum `events` in het schema. Een abonnement richt het kanaal in en zegt niets over de inhoud van een melding. Loopt de aflevering over een bus of een broker, dan vervalt deze operatie ([U5](../uitgangspunten.md#u5-bericht-versus-kanaal)).

## Gebruikt in

- [Afleverabonnement registreren](../Koppelingen/afleverabonnement-registreren.md)
