# Eerst de keten curriculumontwerp naar onderwijscatalogus, op een fundament van drie architectuurproducten

Datum: 2026-03-25

Status: vervallen — geen architectuurbesluit maar een prioritering van het project: welke keten OKx eerst uitwerkt en welke producten het daarvoor maakt. De prioriteit per informatiestroom staat in het [projectoverzicht in de meta-repository](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/doc/OKx_Projectoverzicht.md).

## Context

OKx moet gestandaardiseerde koppelvlakken concreet maken, terwijl een sectorbrede streefarchitectuur ontbreekt of achterloopt, zoals Platform 3 met MOSA en HOSA, en volledige MOKA-uitwerkingen per koppelvlak. Tegelijk valt er niets zinnigs te zeggen over koppelvlakken verderop in de keten, zoals planning, studentvolgsysteem en leermanagementsysteem, zonder zicht op hoe onderwijsaanbod tot stand komt en wat er in de onderwijscatalogus als bron voor de keten landt.

In de [afstemming met het SI-team van 24 maart 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260324_okx_si_team_afstemming_josvdarend/okx_si_team_afstemming_josvdarend_aanhaken_voortgang_okx_240326_summary.md) is benadrukt dat de eerste technische focus ligt op de stroom van curriculumontwerp naar onderwijscatalogus, met de catalogus als bronsysteem. OKx werkt daarvoor drie architectuurproducten uit: een verdieping op het MORA-procesbeeld, MOKA-koppelvlakspecificatieviews en het MOKA-koppelvlakinformatiemodel, als werkbaar minimum naast de sectorale kaders. Het [kernteamoverleg van 25 maart 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260325_okx_kernteam_inhoud_uitwerken_studentkiest_flexibelonderwijs_overeenkomst/summary.md) bouwt daarop voort.

[ADR 0001](0001-publieke-repo-en-samenwerkingsmodel.md) beschreef waar en hoe dit wordt vastgelegd, [ADR 0003](0003-student-kiest-leeruitkomsten-domeinprincipes.md) de domeinprincipes die deze keten inrichten. De drie kwamen voort uit één eerder gecombineerd voorstel.

## Overwogen opties

- **Wachten op de volledige streefarchitectuur van Platform 3 en de volledige MOKA-uitwerking van de sector.** Sterke normatieve dekking, maar het werk stagneert en eilandoplossingen blijven ontstaan.
- **Een willekeurig koppelvlak eerst, bijvoorbeeld alleen planning naar studentvolgsysteem.** Snel een demonstratie, maar zonder fundering en met veel herstelwerk.
- **Leveranciers laten specificeren zonder centraal procesbeeld.** Commercieel snel, maar met lokale optima en interfaces die niet samen te stellen zijn.
- **De keten curriculumontwerp naar catalogus eerst, met drie architectuurproducten (gekozen).** Een bestuurbare scope en een gedeeld beeld, tegen capaciteitsdruk en afhankelijkheid van hoe MORA en MOKA in de sector evolueren.

## Besluit

1. De eerste diepgaande technische uitwerking richt zich op het formeel uitgewerkte aanbod tussen curriculumontwerp en onderwijscatalogus. Zonder dat zicht zijn geen valide koppelvlakken naar de rest van het landschap te specificeren.
2. Zolang een sectorbrede streefarchitectuur ontbreekt, werkt OKx naast de MORA- en MOKA-kaders aan drie producten: een verdieping op het MORA-procesbeeld, MOKA-koppelvlakspecificatieviews en het MOKA-koppelvlakinformatiemodel. Ze zijn een gedeeld referentiekader voor de technische werkgroep en leveranciers, geen vervanging van de sectorarchitectuur.
3. Koppelvlakken verderop in de keten, zoals catalogus naar planning en catalogus naar studentvolgsysteem, worden in samenhang met dit fundament opgebouwd en herleidbaar gemaakt naar de MOKA-specificatielijn.

## Impact

- Leveranciers krijgen één door de sector gedragen richting voor de eerste diepe uitwerking; instellingen kunnen hun eisen aan onderwijsaanbod en catalogus koppelen aan specificaties.
- Het vraagt een flinke modelleer- en specificatie-inspanning, waarop de werkgroep techniek en de leverancierssessies voortbouwen.
- Afstemming met de eigenaren van MORA en MOKA blijft nodig. De scope dijt uit als de keten verderop te vroeg wordt opgepakt, zonder stabiel fundament.
- Het ArchiMate-model in de meta-repository toont de prioriteitsketen en de proces- en informatieobjecten die eruit volgen in eigen views voor proces, applicatie en informatie, consistent met MOKA en MORA waar die bestaan. Uitwerkingen richting planning, studentvolgsysteem en leermanagementsysteem verwijzen herleidbaar naar de MOKA-koppelvlakspecificatie en het informatiemodel.
