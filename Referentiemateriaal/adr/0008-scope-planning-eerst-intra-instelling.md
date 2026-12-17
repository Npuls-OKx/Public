# Eerst planning en keten binnen één instelling; samenwerking over instellingen heen volgt gefaseerd

Datum: 2026-03-31

Status: actief

## Context

OKx moet haalbare koppelvlakken en processen opleveren. In het [kernteamoverleg over de kaderstelling van studentkeuze en criteria van 31 maart 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260331_okx_kernteam_inhoud_uitwerken_kaderstelling_student_keuze_criteria/summary.md) is benadrukt dat planning en context binnen één instelling het startpunt zijn. Al tussen opleidingsdomeinen binnen dezelfde instelling bestaat spanning op planningsdomeinen en leeruitkomsten, nog voordat orkestratie over de sector heen is ingevuld, in het gesprek onder meer Edu Exchange, Edubroker en aggregatie over meerdere instellingen.

Dit raakt de volgorde van uitwerking en de grenzen van MVP's: logistieke haalbaarheid binnen één instelling gaat voor op federatie over meerdere aanbieders.

## Overwogen opties

- **Direct het federatieve maximum: meerdere instellingen eerst.** De visie is maximaal zichtbaar, maar zonder standaardisatie en metadata niet uitvoerbaar, zo blijkt uit het verslag.
- **Alleen een technische proof of concept, zonder domeinafbakening.** Snel een demonstratie, maar geen bestuurbare keten voor planners en docenten.
- **Eerst binnen één instelling, daarna federatie (gekozen).** Beheerste complexiteit en aansluiting op het overleg. Daar staat druk tegenover om snel een sectorbrede hub te leveren.

## Besluit

OKx werkt planning en onderwijslogistiek binnen één instelling uit en valideert die, vóór het normeren van scenario's waarin aanbod van meerdere instellingen tegelijk wordt gecombineerd. Sectorvoorzieningen, zoals aggregators, brokerconcepten en landelijke wallets, vervangen die basis niet. Ze sluiten gefaseerd aan zodra het fundament van data en proces er is: leeruitkomsten, catalogusmetadata en trechters ([ADR 0006](0006-studentorientatie-trechter-ketenfase.md), [ADR 0007](0007-student-keuze-criteria-als-query-parameters-onderwijs-aanbod.md)).

## Impact

- Documentatie en roadmap benoemen per fase wat in scope is, om verwachtingen over een landelijke etalage te managen. Dit uitgangspunt staat als [U10 in de uitgangspunten](../../Algemeen/uitgangspunten.md).
- Werk aan regionale hubs en de koppeling met de arbeidsmarkt staat gelaagd naast de MVP binnen één instelling.
- Het verslag noemt afstemming tussen de pijlers van Npuls, onder meer vóór 22 april 2026; dit besluit ondersteunt die planning als architectuurrichting.
- In het ArchiMate-model in de meta-repository kunnen scenario's worden gelabeld als binnen één instelling of over meerdere instellingen, waar dat de review helpt. Bestaande elementen hoeven niet te veranderen; nieuwe views gaan uit van één organisatie, tenzij expliciet anders besloten.
