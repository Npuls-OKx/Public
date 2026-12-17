# De ontwikkelingswallet is van het individu; wie erin wil kijken, vraagt toestemming

Datum: 2026-04-20

Status: actief

## Context

In het [kernteamoverleg van 25 maart 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260325_okx_kernteam_inhoud_uitwerken_studentkiest_flexibelonderwijs_overeenkomst/summary.md) is een strategische visie besproken op een ontwikkelingswallet voor de student (EDU-wallet). Daarbij zijn drie richtinggevende principes genoemd: de wallet is eigendom van het individu, instellingen en andere partijen vragen expliciet toestemming voor inzage, en de ontsluiting van context (leer-, zorg- en werkgeschiedenis) loopt via eduID en publieke standaarden. In het [kernteamoverleg over StudentKiest van 13 april 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260413_okx_kernteam_inhoud_uitwerken_studentkiest/summary.md) kwam de wallet terug als bron voor de credentialcontrole bij de intake ([ADR 0035](0035-credentialcontrole-bij-intake-uit-de-wallet.md)).

De wallet werd in OKx wel genoemd als randvoorwaarde, maar er was geen besluit dat haar positioneert als voorziening in de keten.

## Overwogen opties

- **Een centraal register, zonder individueel eigenaarschap.** Een eenvoudig beheermodel voor aanbieders, maar het past niet bij het eigenaarschap van het individu en geeft problemen met vertrouwen en privacy.
- **Alleen decentrale portfolio's per instelling.** Sluit aan bij bestaande systemen, maar geeft geen mobiliteit over de keten, veel punt-tot-puntkoppelingen, en een lastige intake bij een andere instelling.
- **Een wallet zonder expliciete toestemmingslaag.** Minder complex om te bouwen, maar niet acceptabel voor privacy en vertrouwen, en in strijd met publieke en sectorale principes.
- **Een individuele wallet met expliciete toestemming (gekozen).** Ondersteunt mobiliteit en een leven lang ontwikkelen, met expliciete regie op privacy. Het hangt af van infrastructuur voor identiteit en toestemming, en vraagt een scherpe afbakening in de MVP.

## Besluit

OKx hanteert de ontwikkelingswallet als voorziening in de keten. De wallet, en de context en credentials erin, is primair van het individu, niet van een instelling. Partijen vragen expliciet toestemming voor toegang tot of inzage in de wallet of delen ervan. De wallet is een gedeelde bron voor onder meer intake en credentialcontrole, en in de bredere keten voor de context die keuze en plaatsing nodig hebben, met respect voor toestemming en privacyscheiding.

## Impact

- Koppelvlakken gaan uit van minimale gegevensdeling: alleen wat een processtap nodig heeft, wordt met toestemming opgevraagd.
- Instellingen blijven issuer van hun credentials ([ADR 0034](0034-instelling-is-issuer-van-microcredentials.md)); de wallet is een gedeelde bron om uit te lezen in ketenprocessen.
- OKx legt hier het patroon in de keten vast, niet de keuze voor een product of platform, en niet de operationele implementatie.
- Hoe de wallet wordt ontsloten, staat in [ADR 0036](0036-ontsluiting-wallet-via-eduid.md).
- In het ArchiMate-model in de meta-repository komt de wallet als voorziening in de keten, met relaties naar intake en credentialcontrole en de relevante referentiecomponenten. Toestemming is een expliciet concept in de views waar dat past.
