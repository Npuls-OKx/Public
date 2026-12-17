# Bij de intake worden behaalde credentials uit de wallet gecontroleerd als toelatingsvoorwaarde

Datum: 2026-04-13

Status: actief

## Context

In het [kernteamoverleg over StudentKiest van 13 april 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260413_okx_kernteam_inhoud_uitwerken_studentkiest/summary.md) concludeerde het kernteam dat microcredentials in het keuzemoment, vóór de toetsing, nog geen rol spelen, behalve bij de intake: daar bepalen eerder behaalde credentials of een student zich mag inschrijven.

## Overwogen opties

- **Geen credentialcontrole in het proces.** Een eenvoudiger procesmodel, maar zonder borging van de instroom: studenten kunnen zich inschrijven zonder de vereiste voorkennis.
- **Credentials pas controleren bij de toetsing, aan het eind van het traject.** Minder processtappen vooraf, maar te laat: de instelling ontdekt pas achteraf dat de student niet kwalificeert.
- **Controle bij de intake, uit de wallet (gekozen).** De intake is geborgd. Daar staat afhankelijkheid tegenover van de wallet-infrastructuur en van sectorale standaardisatie van credentials.

## Besluit

Bij de intake, na de oriëntatie en vóór de plaatsing, worden behaalde credentials uit de ontwikkelingswallet gecontroleerd als toelatingsvoorwaarde. Dat is een expliciete processtap, herkenbaar in het procesmodel en de koppelvlakken. Alle instellingen schrijven resultaten naar dezelfde walletstructuur en lezen eruit, zodat ze ook credentials van andere instellingen kunnen controleren.

## Impact

- De intake krijgt een expliciete stap "controleer behaalde credentials" vóór plaatsing of inschrijving.
- Leveranciers krijgen een helder koppelpunt van wallet naar intake, zonder dat OKx de inhoud van een credential dicteert.
- Geen koppeling in deze repository noemt nog een controle van behaalde credentials bij de intake.
- De wallet zelf staat in [ADR 0016](0016-ontwikkelingswallet-eigenaarschap-en-toestemming.md).
- In het ArchiMate-model in de meta-repository komt een controlestap voor credentials in het intakeproces, met de wallet als bron van gegevens.
