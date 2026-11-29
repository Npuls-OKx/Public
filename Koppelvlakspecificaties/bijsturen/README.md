# Interactieketen bijsturen

Deze specificatie beschrijft wat er tussen systemen gebeurt als een instelling tijdens het jaar haar planning, aanbod en rooster bijstuurt. Een voorbeeld: een student loopt achter, de planner zet de student in een nieuwe groep, de oude verbintenis vervalt en er komt nieuw aanbod met een nieuw rooster. Een leverancier leest hier wat een wijziging anders maakt dan een eerste levering.

De meeste stromen lopen over koppelingen uit de keten [student-instroom](../student-instroom/README.md). Deze keten beschrijft die koppelingen niet opnieuw. Zij voegt alleen toe wat bij een wijziging hoort. De keten heeft een eigen versie en komt los van de andere ketens uit. Wat voor elke keten geldt, staat in de [uitgangspunten](../../Algemeen/uitgangspunten.md), de [auth-standaard](../../Algemeen/auth-standaard.md) en de [interactiepatronen](../../Algemeen/Interactiepatronen/README.md).

## Stromen

Een stroom is informatie die van het ene systeem naar het andere gaat. Elke stroom draagt een vast nummer, zodat een instelling kan aanwijzen wat zij uitvraagt. Het nummer blijft staan als de naam verandert. Een stroom wordt gerealiseerd door een of meer koppelingen.

| Nr | Stroom | Van | Naar | Koppelingen |
|---|---|---|---|---|
| IS-BS-01 | De annulering van een verbintenis | Studentinformatiesysteem (KRS) | Studentkeuzesysteem en leermanagementsysteem | [Opleidingsprogrammaverbintenis ontsluiten](../student-instroom/Koppelingen/opleidingsprogrammaverbintenis-ontsluiten.md), uit student-instroom |
| IS-BS-02 | De groep achterlopers naar planning | Studentinformatiesysteem (KRS) | Planningssysteem | [Plaatsingsgroepen ontsluiten](../student-instroom/Koppelingen/plaatsingsgroepen-ontsluiten.md), uit student-instroom |
| IS-BS-03 | Het verzoek tot bijwerken van de specificatie | Planningssysteem | Onderwijscatalogus | [Specificatie aanpassen op verzoek](Koppelingen/specificatie-aanpassen-op-verzoek.md) |
| IS-BS-04 | Het bijgestuurde aanbod naar de catalogus | Planningssysteem | Onderwijscatalogus | [Opleidingsaanbod herplannen](Koppelingen/opleidingsaanbod-herplannen.md), [Late wijziging toetsen](Koppelingen/late-wijziging-toetsen.md) |
| IS-BS-05 | De nieuwe leergelegenheden naar het rooster | Planningssysteem | Roostersysteem | [Planninggroepen ontsluiten](../student-instroom/Koppelingen/planninggroepen-ontsluiten.md) en [Leergelegenheden roosteren](../student-instroom/Koppelingen/leergelegenheden-roosteren.md), uit student-instroom |

## Volgorde

```mermaid
flowchart LR
  KRS["Studentinformatiesysteem (KRS)"] -- "IS-BS-01" --> SKS["Studentkeuzesysteem en leermanagementsysteem"]
  KRS -- "IS-BS-02" --> PL["Planningssysteem"]
  PL -- "IS-BS-03" --> OC["Onderwijscatalogus"]
  PL -- "IS-BS-04" --> OC
  PL -- "IS-BS-05" --> RS["Roostersysteem"]
```

De kernregistratie annuleert de oude verbintenis en geeft de nieuwe groep door aan planning. Planning vraagt de catalogus zo nodig de specificatie bij te werken, meldt het bijgestuurde aanbod terug en laat de nieuwe leergelegenheden roosteren.

## Koppelvlakdiensten

Deze keten heeft geen eigen koppelvlakdiensten. Zij gebruikt [verbintenistoestand](../student-instroom/Koppelvlakdiensten/verbintenistoestand-aanbieder.md) en [geroosterd-onderwijsaanbod](../student-instroom/Koppelvlakdiensten/geroosterd-onderwijsaanbod-aanbieder.md) uit de keten student-instroom. Net als elke keten gebruikt zij [afleverabonnement](../../Algemeen/Koppelvlakdiensten/afleverabonnement-aanbieder.md) en [verwerkingsuitkomst](../../Algemeen/Koppelvlakdiensten/verwerkingsuitkomst-aanbieder.md), met de koppelingen [Afleverabonnement registreren](../../Algemeen/Koppelingen/afleverabonnement-registreren.md) en [Reconciliatie](../../Algemeen/Koppelingen/reconciliatie.md).

## Applicatiecomponenten

Aan deze keten doen zes componenten mee: het [studentinformatiesysteem](../../Algemeen/Applicatiecomponenten/studentinformatiesysteem.md), het [studentkeuzesysteem](../../Algemeen/Applicatiecomponenten/studentkeuzesysteem.md), het [leermanagementsysteem](../../Algemeen/Applicatiecomponenten/leermanagementsysteem.md), het [planningssysteem](../../Algemeen/Applicatiecomponenten/planningssysteem.md), de [onderwijscatalogus](../../Algemeen/Applicatiecomponenten/onderwijscatalogus.md) en het [roostersysteem](../../Algemeen/Applicatiecomponenten/roostersysteem.md). Elke componentpagina toont het hele koppelvlak van dat systeem, over alle ketens heen.
