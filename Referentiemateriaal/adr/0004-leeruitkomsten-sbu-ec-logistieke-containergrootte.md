# Leeruitkomsten met SBU of EC als maat voor de logistieke omvang van onderwijsonderdelen

Datum: 2026-03-27

Status: actief

## Context

Flexibel onderwijs wordt in OKx inhoudelijk vooral beschreven via leeruitkomsten, en logistiek verbonden aan catalogus, planning, volgsystemen en toetsketens. Uitwisseling en tooling hebben tegelijk herkenbare eenheden nodig voor omvang en aggregatie: wat is een klein en wat een groot onderdeel in de keten, voor rooster, studiebelasting, bekostiging en rapportage, zonder terug te vallen op alleen traditionele begrippen zoals een vast vak, opleidingsonderdeel of programma in één administratieve structuur?

In de voorbereiding op de leverancierssessie van 27 maart 2026 ([verslag](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260327_OKx_kernteam_inhoud_voorbereidingleveranciersessie/summary.md), [transcript](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260327_OKx_kernteam_inhoud_voorbereidingleveranciersessie/transcript.md)) is benadrukt dat leeruitkomsten de centrale sleutel zijn voor het verbinden van onderwijs, en dat ze de schaal van een leertraject bepalen, van een zeer korte leeractiviteit tot een meerjarig programma. De kwantificering loopt in de praktijk via EC in het hoger onderwijs en SBU (studiebelastingsuren) in het mbo. In hetzelfde overleg is erkend dat standaard-API's zoals OEAPI constructies kennen als program, course en learning component, en dat in het ontwerp niet altijd duidelijk is welke administratieve container past bij wat de student kiest, terwijl de keten wel studielast en leeruitkomsten moet kunnen uitwisselen.

Zonder expliciete keuze mappen leveranciers en instellingen leeruitkomsten en flexibele routes ieder op hun eigen module- of vakstructuur. Planning, voortgang en aggregatie zijn dan niet vergelijkbaar over koppelvlakken heen. Alleen studielast zonder leeruitkomst verliest juist de onderwijskundige betekenis.

## Overwogen opties

- **Alleen traditionele containers: vak, module of opleidingsonderdeel als enige eenheid.** Sluit aan bij de bestaande administratie, maar is inflexibel bij flexibele routes en hergebruik van leeruitkomsten, en past niet bij de mockups en de LLO-praktijk.
- **Alleen leeruitkomsten, zonder verplichte studielast in het koppelvlak.** Een eenvoudiger datamodel, maar zonder gedeelde schaal voor planning en aggregatie, en met een haperende aansluiting op rooster, bekostiging en rapportage.
- **Alleen klok- of contacturen, zonder SBU of EC.** Fijnmazig voor het rooster, maar niet sectorbreed vergelijkbaar met de kwalificatie- en examenlogica, en dubbel met de bestaande praktijk van EC en SBU.
- **Leeruitkomst plus SBU of EC als vast paar voor inhoud en logistieke omvang (gekozen).** Samenhang tussen onderwijskunde en logistiek, en aansluiting op de leveranciersgesprekken. Daar staan mappingwerk naar OEAPI- en bestaande begrippen tegenover, en de eis dat mbo en hbo allebei worden ondersteund.

## Besluit

Leeruitkomsten blijven de primaire inhoudelijke indeling van wat een onderwijsonderdeel in de keten betekent: wat de student moet kunnen aantonen. Daarnaast is de studielast, in SBU voor het mbo en in EC voor het hbo, de genormeerde maat voor de logistieke omvang van dat onderdeel. Studielast is een verplicht attribuut, zodat onderdelen onderling vergelijkbaar zijn voor planning, bundeling, voortgang op geaggregeerd niveau en de interfaces naar catalogus, studentvolgsysteem en planning, naast de identiteit van de leeruitkomst.

Specificaties en het model maken expliciet onderscheid tussen SBU (mbo) en EC (hbo) waar dat voor interpretatie en rapportage nodig is. Generieke termen als "studielast" of "omvang" vertalen naar deze eenheden in profielen of implementatierichtlijnen.

Dit is een OKx-richting voor koppelvlakken en informatiemodel. Wettelijke of bekostigingsdefinities, zoals ROD of opleidingscodes, kunnen aanvullende eisen stellen; die worden in latere uitwerking gemapt, en niet stilzwijgend gelijkgesteld aan deze logistieke maat.

## Impact

- Leveranciers kunnen een minimum voor uitwisseling afspreken: elke uitwisselbare eenheid van aanbod of keuze heeft verwijzingen naar leeruitkomsten en een studielast in SBU of EC.
- Technische werkgroepen en de MOKA-uitwerking schrijven attributen en cardinaliteit uit in berichten en API-profielen, bijvoorbeeld één of meer leeruitkomsten per container. Een "learning component" wordt niet stilzwijgend gelijkgesteld aan één vaste administratieve betekenis zonder deze maat.
- Vaag geformuleerde, breed herbruikbare leeruitkomsten vergroten de overlap. Indicatoren, context en beheer van definities helpen daartegen; dat valt buiten dit besluit. Overlap tussen leeruitkomsten blijft een inhoudelijke vraag die studielast alleen niet oplost.
- In het ArchiMate-model in de meta-repository dragen de informatie-elementen voor onderwijsaanbod en onderdelen een studielast (SBU of EC, met een sectorattribuut) en een koppeling aan leeruitkomsten. Aggregaties zoals studieplan, bundel of leerroute zijn herleidbaar naar de som van de logistieke omvang. Waar het model producer- en consumerrollen toont, wordt de mapping naar OEAPI-begrippen (program, course, learning component) expliciet gemaakt in documentatie of een vervolgbesluit; zie de [OEAPI v6.0](https://openonderwijsapi.nl/v6.0/).
