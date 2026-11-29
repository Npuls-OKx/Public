# Algemeen

Wat voor elke interactieketen geldt. De ketens zelf staan in [Koppelvlakspecificaties](../Koppelvlakspecificaties/README.md), elk met een eigen releasepakket. Deze map is zelf geen releasepakket: elke keten neemt in haar `release.json` op wat zij hiervan nodig heeft, zodat het in haar releasedocument meekomt. Deze README beschrijft de map en gaat niet mee in een release.

## Wat hier staat

| Waar | Wat erin staat |
|---|---|
| [inleiding.md](inleiding.md) | De inleiding van elk releasedocument: context, kernbegrippen, leeswijzer en afkortingen |
| [uitgangspunten.md](uitgangspunten.md) | U1 tot en met U11, de aannames onder alles |
| [auth-standaard.md](auth-standaard.md) | De authenticatie die voor elk endpoint geldt |
| [`Interactiepatronen/`](Interactiepatronen/) | De patronen waarmee een uitwisseling wordt gerealiseerd, in rollen in plaats van systeemnamen |
| [`Applicatiecomponenten/`](Applicatiecomponenten/) | Per systeem het koppelvlak over alle ketens heen: de koppelvlakdiensten die het implementeert en de koppelingen waarin het optreedt |
| [`Koppelingen/`](Koppelingen/) | Wat een koppeling is, de ontwerpregels, het overzicht van alle koppelingen per keten, en de koppelingen die elke keten gebruikt |
| [`Koppelvlakdiensten/`](Koppelvlakdiensten/) | Wat een koppelvlakdienst is, het overzicht per keten, en de diensten die elke keten gebruikt |
| [`release-management/`](release-management/) | Het releaseproces voor alle pakketten, wat versiebeheer betekent voor een partij die koppelt, en één versiesprong doorgerekend over drie gekoppelde systemen |
| [`src/likec4-model/`](src/likec4-model/) | Het LikeC4-model waaruit de structuurdiagrammen komen. **Bron**: wijzig hier, niet de platen |
| [`src/diagrammen/`](src/diagrammen/) | De gerenderde platen, in een map per categorie. **Gegenereerd**: `npm run diagrammen:render` |

Een koppeling of dienst staat hier alleen als elke keten haar gebruikt, zoals het afleverabonnement en de reconciliatie. Alle andere staan in de map van de keten die ze als eerste gebruikt.

Buiten deze map gaan nog twee onderdelen mee in elk releasedocument: de [requirementsboom](../Referentiemateriaal/requirementsboom/) met opdracht, epics, features en stories, en de [informatie- en gegevensmodellen](../Informatie-en-gegevensmodellen/). Die laatste zijn een eigen releasepakket; de `release.json` van elke keten noemt onder `afhankelijkheden` op welke versie zij bouwt.

## Koppelvlak versus koppeling

![Het koppelvlak van het leermanagementsysteem: de zeven koppelingen die het raken, elk met de rol die het daarin heeft](src/diagrammen/uitgangspunten/koppelvlak-versus-koppeling.png)

Een **koppeling** is één of meer endpoint-interacties met één doel, tussen een aanbieder en een afnemer; een **koppelvlak** is de optelsom van alle koppelingen die één component raken ([U2](uitgangspunten.md#u2-koppeling-versus-koppelvlak)). De mappen hierboven volgen die knip: de [koppelingen](Koppelingen/) beschrijven per doel de berichtstromen en het berichtgedrag, de [applicatiecomponenten](Applicatiecomponenten/) tonen per component het koppelvlak met de endpoints en events die het serveert.

Elke interactie van een koppelvlak is te herleiden tot een informatiestroom op de [informatiestromen-hoofdplaat](src/informatiestromen_hoofdplaat_v1_7_2.png) (versie 1.7.2 is leidend; de legenda draagt nog "concept", dus richtinggevend). Die lijn loopt van scenario naar informatiestroom, naar koppeling, naar koppelvlak: een scenario maakt zichtbaar welke informatie moet bewegen, de hoofdplaat toont die beweging als stroom, de koppelingen standaardiseren die stroom, elk voor één doel, en het koppelvlak bundelt wat één component daarvan serveert.
