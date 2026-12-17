# Na de intake kiest de student tussen een nominale route en maatwerk, en kan altijd overschakelen

Datum: 2026-04-13

Status: actief

## Context

In het [kernteamoverleg over StudentKiest van 13 april 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260413_okx_kernteam_inhoud_uitwerken_studentkiest/summary.md) is besproken dat de student bij de instelling een keuzegate passeert: deelname aan een nominale, vooraf ontworpen route, of een leertraject in maatwerk. Het kernteam vergeleek het met een legoplaat: nominaal krijg je een voorgeladen bouwplaat, bij maatwerk een lege. De student kan op elk moment overschakelen, "continuous change of state": ook bij een nominale route kan hij later verbreden, verdiepen of losse onderdelen kiezen.

## Overwogen opties

- **De keuzegate als definitieve keuze: nominaal of maatwerk, daarna niet meer wisselen.** Minder complex voor het systeem, maar in strijd met de gedachte achter flexibilisering; de student zit vast.
- **Een omkeerbare keuzegate (gekozen).**

## Besluit

Na de intake bij een instelling volgt een keuzegate: een nominale leerroute (een voorgeladen curriculum met ruimte voor differentiatie) of volledig maatwerk (zelf leeractiviteiten samenstellen). Die keuze is niet onomkeerbaar. Het systeem ondersteunt dat een student op elk moment kan overschakelen.

## Impact

- Het studentkeuzesysteem ondersteunt de keuzegate binnen een instelling, en het overschakelen daarna.
- Na de formele inschrijving volgt de uitwerking van het traject, inclusief deze keuzegate ([ADR 0014](0014-splitsing-inschrijving-rodkrs-en-studentkeuze-sks.md)).
- In het ArchiMate-model in de meta-repository is de keuzegate een herkenbaar beslismoment in het proces van StudentKiest, en is het overschakelen zichtbaar, bijvoorbeeld als terugkeerpad.
