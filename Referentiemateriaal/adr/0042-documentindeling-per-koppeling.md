# Koppelingspecificaties staan per koppeling in een eigen map, gedeelde payloads één keer centraal

Datum: 2026-07-23

Status: vervallen — de repository volgt deze indeling niet. Ze deelt in per interactieketen, met de koppelingen in `Koppelvlakspecificaties/<keten>/Koppelingen/` en de gedeelde schema's één keer in `Informatie-en-gegevensmodellen/`.

## Context

Bij het uitwerken van de eerste koppelingspecificaties in de meta-repository ([ontwerpdocumenten](https://github.com/Npuls-OKx/meta/tree/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/agent-artifacts/design-docs/koppelingspecificaties)) moest worden bepaald hoe koppelingspecificaties en payloadspecificaties in mappen staan, en hoe een payload die door meerdere koppelingen wordt gebruikt, wordt beheerd.

## Overwogen opties

- **Payloadspecificaties per koppeling dupliceren.** Aanvankelijk gekozen en teruggedraaid: de kopieën liepen direct uit elkaar, en de redundantie maakte reviewen zwaarder.
- **Een map per koppeling, met gedeelde payloads één keer centraal en een gebruiksprofiel per koppeling (gekozen).** Gebruiksprofielen op een centrale payload geven dezelfde afbakening zonder duplicatie.

## Besluit

Koppelingspecificaties staan per koppeling in een eigen map (`koppelingspecificaties/<koppeling>/`). Gedeelde payloadspecificaties, zoals onderwijsspecificatie en levenscyclus, staan één keer centraal in `koppelingspecificaties/gedeeld/`. Elke koppelingspecificatie definieert een gebruiksprofiel: welke objecten en velden van de centrale payload die koppeling gebruikt. Leeruitkomsten bijvoorbeeld gaan volledig mee van onderwijscatalogus naar studentinformatiesysteem, en alleen als verbindende sleutel van onderwijscatalogus naar planning en roostering ([ADR 0026](0026-leeruitkomst-als-verbindende-sleutel.md)). Payloads die bij één koppeling horen, zoals onderwijsaanbod, resultaatstructuur en leermiddelkoppeling, blijven in de map van die koppeling.

## Impact

- De gedachte achter het besluit, gedeelde schema's één keer en geen kopieën per koppeling, leeft voort in `Informatie-en-gegevensmodellen/`, met de [gebruiksprofielen](../../Informatie-en-gegevensmodellen/gebruiksprofielen.md) daarnaast.
