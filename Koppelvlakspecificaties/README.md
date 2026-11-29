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

| Waar | Wat erin staat |
|---|---|
| [inleiding.md](inleiding.md) | De inleiding van elk releasedocument: context, kernbegrippen, leeswijzer en afkortingen |
| [uitgangspunten.md](uitgangspunten.md) | U1 tot en met U11, de aannames onder alles |
| [auth-standaard.md](auth-standaard.md) | De authenticatie die voor elk endpoint geldt |
| [`Interactiepatronen/`](Interactiepatronen/) | De patronen waarmee een uitwisseling wordt gerealiseerd, in rollen in plaats van systeemnamen |
| [`Applicatiecomponenten/`](Applicatiecomponenten/) | Per systeem het koppelvlak over alle ketens heen: de koppelvlakdiensten die het implementeert en de koppelingen waarin het optreedt |
| [`Koppelingen/`](Koppelingen/) | Wat een koppeling is, de ontwerpregels, het overzicht van alle koppelingen per keten, en de koppelingen die elke keten gebruikt |
| [`Koppelvlakdiensten/`](Koppelvlakdiensten/) | Wat een koppelvlakdienst is, het overzicht per keten, en de diensten die elke keten gebruikt |
| [release-management.md](release-management.md) | Wat versiebeheer betekent: waar een partij zich aan houdt en langs welke weg de inhoud wijzigt |
| [versiebeheer-in-de-praktijk.md](versiebeheer-in-de-praktijk.md) | Eén versiesprong doorgerekend over drie gekoppelde systemen, met wat dat van elke partij vraagt |
| [`../Referentiemateriaal/requirementsboom/`](../Referentiemateriaal/requirementsboom/) | De requirementsboom: opdracht, epics, features en stories. Staat buiten deze map en gaat wel mee in elk releasedocument |
| [`src/likec4-model/`](src/likec4-model/) | Het LikeC4-model waaruit de structuurdiagrammen komen. **Bron**: wijzig hier, niet de platen |
| [`src/diagrammen/`](src/diagrammen/) | De gerenderde platen, in een map per categorie. **Gegenereerd**: `npm run diagrammen:render` |
| [`../Informatie-en-gegevensmodellen/`](../Informatie-en-gegevensmodellen/) | De vorm van de uitgewisselde gegevens. Een eigen releasepakket; de `release.json` van elke keten noemt onder `afhankelijkheden` op welke versie zij bouwt |

## Koppelvlak versus koppeling

![Het koppelvlak van het leermanagementsysteem: de zeven koppelingen die het raken, elk met de rol die het daarin heeft](src/diagrammen/uitgangspunten/koppelvlak-versus-koppeling.png)

Een **koppeling** is één of meer endpoint-interacties met één doel, tussen een aanbieder en een afnemer; een **koppelvlak** is de optelsom van alle koppelingen die één component raken ([U2](uitgangspunten.md#u2-koppeling-versus-koppelvlak)). De mappen hierboven volgen die knip: de [koppelingen](Koppelingen/) beschrijven per doel de berichtstromen en het berichtgedrag, de [applicatiecomponenten](Applicatiecomponenten/) tonen per component het koppelvlak met de endpoints en events die het serveert.

Elke interactie van een koppelvlak is te herleiden tot een informatiestroom op de [informatiestromen-hoofdplaat](src/informatiestromen_hoofdplaat_v1_7_2.png) (versie 1.7.2 is leidend; de legenda draagt nog "concept", dus richtinggevend). Die lijn loopt van scenario naar informatiestroom, naar koppeling, naar koppelvlak: een scenario maakt zichtbaar welke informatie moet bewegen, de hoofdplaat toont die beweging als stroom, de koppelingen standaardiseren die stroom, elk voor één doel, en het koppelvlak bundelt wat één component daarvan serveert.

