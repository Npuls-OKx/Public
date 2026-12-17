# Het informatiemodel maakt de hiërarchie programma, leertaak, leeractiviteit en lesopdracht herkenbaar

Datum: 2026-04-13

Status: actief

## Context

ADR 0011 maakt de leeractiviteit tot keuzeniveau. Dat niveau moet herleidbaar zijn naar de structuur van de catalogus en naar de onderwijskundige eenheden. Het [kernteamoverleg over StudentKiest van 13 april 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260413_okx_kernteam_inhoud_uitwerken_studentkiest/summary.md) is de bron.

## Overwogen opties

De bron legt voor dit punt geen afzonderlijke alternatieven vast.

## Besluit

Het informatiemodel maakt de hiërarchie herkenbaar van programma, via leertaak (per opleidingsonderdeel) en leeractiviteit (een verzameling leeropdrachten en lesuitkomsten), naar lesopdracht. Zo is het keuzeniveau herleidbaar naar de catalogusstructuur en de onderwijskundige eenheden.

## Impact

- Het informatiemodel in deze repository kent nog geen objecttypen leertaak, leeractiviteit of lesopdracht.
- De niveaus wijken af van andere besluiten. [ADR 0017](0017-hierarchisch-datamodel-onderwijsaanbod.md) noemt programma, opleidingsonderdelen, leergelegenheden en lessen; [ADR 0019](0019-gelaagdheid-kwalificatie-specificatie-aanbod.md) gebruikt opleiding, opleidingsprogramma, onderwijseenheid, leeronderdeel en les. Welke indeling geldt, is nog niet besloten.
- In het ArchiMate-model in de meta-repository is de hiërarchie expliciet, met de leeractiviteit gemarkeerd als keuzeniveau.
