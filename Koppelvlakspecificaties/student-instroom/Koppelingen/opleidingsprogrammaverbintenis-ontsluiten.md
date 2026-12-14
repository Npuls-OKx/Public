# Opleidingsprogrammaverbintenis ontsluiten

Het studentkeuzesysteem en het leermanagementsysteem kennen de student, zijn opleidingsprogrammaverbintenis en de groepen die daarbij horen.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Studentinformatiesysteem](../../../Algemeen/Applicatiecomponenten/studentinformatiesysteem.md) (KRS) |
| Afnemer | [Studentkeuzesysteem](../../../Algemeen/Applicatiecomponenten/studentkeuzesysteem.md), [Leermanagementsysteem](../../../Algemeen/Applicatiecomponenten/leermanagementsysteem.md) |
| Richting | Eén richting, van studentinformatiesysteem (KRS) naar de afnemers: het kernregistratiesysteem is de bron van de verbintenis; de afnemers werken er alleen hun eigen beeld mee bij. |
| Afgeleid van | *Inschrijving op opleidingsprogramma*, applicatiedienst van het kernregistratiesysteem |
| Versie | — |
| Vereist | [Afleverabonnement registreren](../../../Algemeen/Koppelingen/afleverabonnement-registreren.md), [Reconciliatie](../../../Algemeen/Koppelingen/reconciliatie.md) |
| OEAPI-profiel | `okx-opleidingsprogrammaverbintenis-ontsluiten` |

![Opleidingsprogrammaverbintenis ontsluiten op de hoofdplaat, met de aanbieder, de afnemers en de applicatiedienst waarvan zij is afgeleid](../../../Algemeen/src/diagrammen/hoofdplaat/opleidingsprogrammaverbintenis-ontsluiten.png)

## Verbintenistoestand melden

Doel: afnemers werken hun beeld van de verbintenis bij zonder op te halen. Trigger: een opleidingsprogrammaverbintenis ontstaat of wisselt van toestand. Initiator: Studentinformatiesysteem (KRS).

| Interactiepatronen | Koppelvlakdiensten |
|---|---|
| [Event-Carried State Transfer](../../../Algemeen/Interactiepatronen/event-carried-state-transfer.md) | [verbintenistoestand-aanbieder](../Koppelvlakdiensten/verbintenistoestand-aanbieder.md), [verbintenistoestand-afnemer](../Koppelvlakdiensten/verbintenistoestand-afnemer.md) |

Endpoints: nog niet vastgelegd.
