# Koppelvlakspecificaties

De koppelvlakspecificaties, met een eigen specificatie per interactieketen. Een interactieketen is de reeks stromen tussen systemen die samen één proces van een instelling dragen, zoals het ontwerpen en ontsluiten van onderwijsaanbod. Elke keten is een eigen releasepakket met een eigen versie. Deze README beschrijft de map en gaat niet mee in een release: een gereleased document kent de repostructuur niet.

## De interactieketens

| Keten | Wat zij beschrijft | Releasedocument |
|---|---|---|
| [Onderwijsaanbod](onderwijsaanbod/README.md) | Van het ontwerp van een opleiding tot aanbod waarop een student zich kan aanmelden | [koppelvlakspecificatie-onderwijsaanbod.md](onderwijsaanbod/koppelvlakspecificatie-onderwijsaanbod.md) |
| [Student-instroom](student-instroom/README.md) | Van de aanmelding van een student tot de start van de opleiding | [koppelvlakspecificatie-student-instroom.md](student-instroom/koppelvlakspecificatie-student-instroom.md) |
| [Bijsturen](bijsturen/README.md) | Planning, aanbod en rooster bijsturen tijdens het jaar | [koppelvlakspecificatie-bijsturen.md](bijsturen/koppelvlakspecificatie-bijsturen.md) |

Elke ketenmap volgt dezelfde bouwblokken: de keten zelf in de README, de koppelingen en de koppelvlakdiensten met hun endpoints. Een bouwblok staat bij de keten die het als eerste gebruikt; een latere keten verwijst ernaar. Het releasedocument is **gegenereerd** uit de `release.json` in de ketenmap: bouw opnieuw in plaats van het met de hand te wijzigen.

Koppelingen en diensten die nog bij geen uitgewerkte keten horen, staan in [nog-geen-keten/](nog-geen-keten/README.md). Ze gaan in geen release mee.

## Wat voor elke keten geldt

Deze map bevat alleen de ketens. Wat voor elke keten geldt, staat in [Algemeen](../Algemeen/README.md): de inleiding van elk releasedocument, de uitgangspunten, de auth-standaard, de interactiepatronen, de applicatiecomponenten, de koppelingen en diensten die elke keten gebruikt, het releasebeheer en het LikeC4-model met de platen. Elke keten neemt daarvan in haar `release.json` op wat zij nodig heeft.
