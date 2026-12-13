# Mapping veldnamen

De veldnamen in de [schema's](schemas/) zijn vertaald van Nederlands naar Engels (UK). Dit document legt per model vast welke Engelse veldnaam bij welke oorspronkelijke Nederlandse naam hoort, zodat wie de modellen kent vanuit eerdere Nederlandstalige documentatie of werksessies de nieuwe velden kan terugvoeren op de bekende termen.

Elke tabel dekt de velden van één schema. Velden in geneste objecten — de items van een array-eigenschap — staan in een aparte tabel direct daaronder, met een verwijzing naar de eigenschap waar ze bij horen. Vertaald zijn alleen de veldnamen: de sleutels onder `properties` en `required`. Enumeratiewaarden (zoals status- en typewaarden), `$id`, bestandsnamen en de `title`- en `$comment`-velden van de schema's blijven ongewijzigd Nederlands.

## Aanbod-referentie — Offering reference

[`offering-reference.json`](schemas/offering-reference.json)

| English (UK) | Nederlands |
|---|---|
| offeringId | aanbodId |
| version | versie |

## Aanbod-status-gewijzigd — Offering status changed

[`offering-status-changed.json`](schemas/offering-status-changed.json)

| English (UK) | Nederlands |
|---|---|
| offeringId | aanbodId |
| version | versie |
| offeringType | aanbodType |
| specificationReference | specificatieVerwijzing |
| oldStatus | oudeStatus |
| newStatus | nieuweStatus |
| cohort | cohort |
| eventId | eventId |

## Aanmeldbaar aanbod voor centraal aanmelden — Offering open for application

[`offering-open-for-application.json`](schemas/offering-open-for-application.json)

| English (UK) | Nederlands |
|---|---|
| offeringInstances | aanbodInstanties |
| locations | locaties |
| organisationUnits | organisatieEenheden |

Velden per item in `offeringInstances`:

| English (UK) | Nederlands |
|---|---|
| id | id |
| offeringType | aanbodType |
| version | versie |
| parentOfferingId | bovenliggendAanbodId |
| specificationReference | specificatieVerwijzing |
| name | naam |
| status | status |
| cohort | cohort |
| period | periode |
| applicationWindow | aanmeldvenster |
| enrolmentDeadline | uitersteInschrijfdatum |
| learningPathway | leerweg |
| targetGroup | doelgroep |
| source | bron |
| providerId | aanbiederId |
| minStudentCount | minAantalStudenten |
| maxStudentCount | maxAantalStudenten |
| locationId | locatieId |
| executingTeamId | uitvoerendTeamId |

## Abonnement — Subscription

[`subscription.json`](schemas/subscription.json)

| English (UK) | Nederlands |
|---|---|
| id | id |
| callbackUrl | callbackUrl |
| events | events |

## Adres — Address

[`address.json`](schemas/address.json)

| English (UK) | Nederlands |
|---|---|
| street | straat |
| houseNumber | huisnummer |
| postcode | postcode |
| city | plaats |
| country | land |

## Bron — Source

[`source.json`](schemas/source.json)

| English (UK) | Nederlands |
|---|---|
| standard | standaard |
| type | type |
| code | code |

## Code — Code

[`code.json`](schemas/code.json)

| English (UK) | Nederlands |
|---|---|
| codeType | codeType |
| code | code |

## Expertise- of functieprofiel — Expertise profile

[`expertise-profile.json`](schemas/expertise-profile.json)

| English (UK) | Nederlands |
|---|---|
| id | id |
| name | naam |
| role | rol |
| description | omschrijving |
| organisationUnitId | organisatieEenheidId |
| competences | competenties |

Velden per item in `competences`:

| English (UK) | Nederlands |
|---|---|
| type | type |
| name | naam |
| framework | kader |
| code | code |
| level | niveau |

## Geolocatie — Geolocation

[`geolocation.json`](schemas/geolocation.json)

| English (UK) | Nederlands |
|---|---|
| latitude | breedtegraad |
| longitude | lengtegraad |

## Groep — Group

[`group.json`](schemas/group.json)

| English (UK) | Nederlands |
|---|---|
| id | id |
| name | naam |
| capacity | capaciteit |

## Innameafkeuring — Intake rejection

[`intake-rejection.json`](schemas/intake-rejection.json)

| English (UK) | Nederlands |
|---|---|
| findings | bevindingen |
| specificationReference | specificatieVerwijzing |

## Innamebevinding — Intake finding

[`intake-finding.json`](schemas/intake-finding.json)

| English (UK) | Nederlands |
|---|---|
| code | code |
| description | omschrijving |
| location | locatie |
| involvedSpecificationIds | betrokkenSpecificatieIds |
| expectedValue | verwachteWaarde |
| foundValue | aangetroffenWaarde |

## Innameuitkomst — Intake outcome

[`intake-outcome.json`](schemas/intake-outcome.json)

| English (UK) | Nederlands |
|---|---|
| deliveryId | leveringId |
| status | status |
| specificationReference | specificatieVerwijzing |
| findings | bevindingen |
| eventId | eventId |

## Inrichtingsstatus — Arrangement status

[`arrangement-status.json`](schemas/arrangement-status.json)

| English (UK) | Nederlands |
|---|---|
| eventId | eventId |
| status | status |
| offeringReference | aanbodVerwijzing |
| specificationReference | specificatieVerwijzing |
| arrangementReference | inrichtingReferentie |
| reason | reden |

## Knelpunt — Bottleneck

[`bottleneck.json`](schemas/bottleneck.json)

| English (UK) | Nederlands |
|---|---|
| code | code |
| description | omschrijving |
| involvedSpecificationIds | betrokkenSpecificatieIds |

## Leermiddelgroep — Learning resource group

[`learning-resource-group.json`](schemas/learning-resource-group.json)

| English (UK) | Nederlands |
|---|---|
| id | id |
| version | versie |
| name | naam |
| description | omschrijving |
| purpose | doel |
| sourcing | herkomst |
| resources | leermiddelen |
| partOfLearningResourceGroupId | valtBinnenLeermiddelgroepId |
| specificationReference | specificatieVerwijzing |

## Leeruitkomst-aanduiding — Learning outcome designation

[`learning-outcome-designation.json`](schemas/learning-outcome-designation.json)

| English (UK) | Nederlands |
|---|---|
| type | type |
| code | code |

## Leeruitkomst — Learning outcome

[`learning-outcome.json`](schemas/learning-outcome.json)

| English (UK) | Nederlands |
|---|---|
| id | id |
| version | versie |
| name | naam |
| source | bron |
| parentLearningOutcomeId | bovenliggendLeeruitkomstId |
| indicativeVolume | indicatieveOmvang |
| nlqfLevel | nlqfNiveau |
| credentialDocument | waardedocument |
| description | omschrijving |
| result | resultaat |
| behaviour | gedrag |

## Locatie — Location

[`location.json`](schemas/location.json)

| English (UK) | Nederlands |
|---|---|
| id | id |
| locationType | locatieType |
| name | naam |
| partOfLocationId | valtBinnenLocatieId |
| address | adres |
| geolocation | geolocatie |
| floor | verdieping |
| wing | vleugel |
| url | url |
| codes | codes |

## Manifest-item — Manifest item

[`manifest-item.json`](schemas/manifest-item.json)

| English (UK) | Nederlands |
|---|---|
| specificationId | specificatieId |
| version | versie |
| relation | relatie |

## Omvang — Volume

[`volume.json`](schemas/volume.json)

| English (UK) | Nederlands |
|---|---|
| value | waarde |
| unit | eenheid |

## Onderwijsaanbod — Education offering

[`education-offering.json`](schemas/education-offering.json)

| English (UK) | Nederlands |
|---|---|
| offeringInstances | aanbodInstanties |
| locations | locaties |
| organisationUnits | organisatieEenheden |

Velden per item in `offeringInstances`:

| English (UK) | Nederlands |
|---|---|
| id | id |
| offeringType | aanbodType |
| version | versie |
| parentOfferingId | bovenliggendAanbodId |
| specificationReference | specificatieVerwijzing |
| name | naam |
| status | status |
| bottlenecks | knelpunten |
| cohort | cohort |
| period | periode |
| minStudentCount | minAantalStudenten |
| maxStudentCount | maxAantalStudenten |
| locationId | locatieId |
| executingTeamId | uitvoerendTeamId |
| groups | groepen |

## Onderwijsaanbod-delta — Education offering delta

[`education-offering-delta.json`](schemas/education-offering-delta.json)

| English (UK) | Nederlands |
|---|---|
| op | op |
| path | path |
| from | from |
| value | value |

## Onderwijslocatie type — Room type

[`room-type.json`](schemas/room-type.json)

| English (UK) | Nederlands |
|---|---|
| code | code |
| name | naam |
| description | omschrijving |
| capacity | capaciteit |
| features | kenmerken |
| locationIds | locatieIds |

## Onderwijsontwerp — Education design

[`education-design.json`](schemas/education-design.json)

| English (UK) | Nederlands |
|---|---|
| educationSpecifications | onderwijsspecificaties |
| roomTypes | onderwijslocatieTypen |
| expertiseProfiles | expertiseprofielen |
| learningResourceGroups | leermiddelgroepen |

Velden per item in `educationSpecifications`:

| English (UK) | Nederlands |
|---|---|
| id | id |
| educationForm | onderwijsvorm |
| roomType | onderwijslocatieType |
| expertiseProfileIds | expertiseprofielIds |
| learningResourceGroupIds | leermiddelgroepIds |
| timeDistributions | tijdsverdelingen |
| assessmentInstrumentId | toetsinstrumentId |
| assessmentDuration | toetsduur |

Velden per item in `timeDistributions`:

| English (UK) | Nederlands |
|---|---|
| timeDistribution | tijdsverdeling |
| volume | omvang |

## Onderwijsspecificatie-delta — Education specification delta

[`education-specification-delta.json`](schemas/education-specification-delta.json)

| English (UK) | Nederlands |
|---|---|
| op | op |
| path | path |
| from | from |
| value | value |

## Onderwijsspecificatie — Education specification

[`education-specification.json`](schemas/education-specification.json)

| English (UK) | Nederlands |
|---|---|
| learningOutcomes | leeruitkomsten |
| educationSpecifications | onderwijsspecificaties |
| ruleSets | regelsets |

Velden per item in `educationSpecifications`:

| English (UK) | Nederlands |
|---|---|
| id | id |
| specificationType | specificatieType |
| version | versie |
| parentSpecificationId | bovenliggendSpecificatieId |
| learningOutcomeId | leeruitkomstId |
| name | naam |
| description | omschrijving |
| status | status |
| studyLoad | studielast |
| curriculumType | curriculumtype |
| programmeType | programmatype |
| programmeLayer | programmaLaag |
| learningPathway | leerweg |
| targetGroup | doelgroep |
| electiveUnitClass | keuzedeelKlasse |
| organisation | organisatie |
| cohort | cohort |
| startDate | startdatum |
| validFrom | geldigVanaf |
| validUntil | geldigTot |
| timeDistribution | tijdsverdeling |
| explanation | toelichting |
| ruleSetReferences | regelsetVerwijzingen |
| manifest | manifest |

## OrganisatieEenheid — Organisation unit

[`organisation-unit.json`](schemas/organisation-unit.json)

| English (UK) | Nederlands |
|---|---|
| id | id |
| unitType | eenheidType |
| name | naam |
| parentUnitId | bovenliggendeEenheidId |
| professionalIds | professionalIds |

## Periode — Period

[`period.json`](schemas/period.json)

| English (UK) | Nederlands |
|---|---|
| start | start |
| end | eind |

## Regelset — Rule set

[`rule-set.json`](schemas/rule-set.json)

| English (UK) | Nederlands |
|---|---|
| id | id |
| version | versie |
| name | naam |
| description | omschrijving |
| appliesTo | vanToepassingOp |
| rules | regels |

## Resultaatmodel — Result model

[`result-model.json`](schemas/result-model.json)

| English (UK) | Nederlands |
|---|---|
| scale | schaal |
| passMark | cesuur |
| decimalPlaces | decimalen |

## Resultaatstructuur en examenplan — Result structure and exam plan

[`result-structure.json`](schemas/result-structure.json)

| English (UK) | Nederlands |
|---|---|
| educationSpecifications | onderwijsspecificaties |
| ruleSets | regelsets |

Velden per item in `educationSpecifications`:

| English (UK) | Nederlands |
|---|---|
| id | id |
| specificationType | specificatieType |
| version | versie |
| parentSpecificationId | bovenliggendSpecificatieId |
| name | naam |
| description | omschrijving |
| status | status |
| validFrom | geldigVanaf |
| validUntil | geldigTot |
| appliesTo | geldtVoor |
| assesses | beoordeelt |
| learningOutcomeId | leeruitkomstId |
| learningOutcome | leeruitkomst |
| nature | aard |
| assessmentForm | toetsvorm |
| aggregation | aggregatie |
| weighting | weging |
| mandatory | verplicht |
| resultModel | resultaatmodel |
| ruleSetReferences | regelsetVerwijzingen |
| manifest | manifest |

## Specificatie-gewijzigd — Specification changed

[`specification-changed.json`](schemas/specification-changed.json)

| English (UK) | Nederlands |
|---|---|
| objectId | objectId |
| oldVersion | oudeVersie |
| newVersion | nieuweVersie |
| changeClass | wijzigingsklasse |

## Specificatie-referentie — Specification reference

[`specification-reference.json`](schemas/specification-reference.json)

| English (UK) | Nederlands |
|---|---|
| specificationId | specificatieId |
| version | versie |

## Specificatie-status-gewijzigd — Specification status changed

[`specification-status-changed.json`](schemas/specification-status-changed.json)

| English (UK) | Nederlands |
|---|---|
| objectId | objectId |
| oldStatus | oudeStatus |
| newStatus | nieuweStatus |

## Student keuze regel — Student choice rule

[`student-choice-rule.json`](schemas/student-choice-rule.json)

| English (UK) | Nederlands |
|---|---|
| ruleSets | regelsets |

Velden per item in `ruleSets`:

| English (UK) | Nederlands |
|---|---|
| id | id |
| rules | regels |

Velden per item in `rules`:

| English (UK) | Nederlands |
|---|---|
| type | type |
| scope | bereik |
| electiveUnit | keuzedeel |
| precondition | voorwaardeVooraf |
| value | waarde |
| unit | eenheid |
| requirement | eis |
| sourceSpecificationId | bronSpecificatieId |

Velden per item in `precondition`:

| English (UK) | Nederlands |
|---|---|
| requiredLearningOutcomeId | vereisteLeeruitkomstId |
| status | status |

## Verwerkingsstatus — Processing status

[`processing-status.json`](schemas/processing-status.json)

| English (UK) | Nederlands |
|---|---|
| status | status |
| programmeOfferingId | opleidingsaanbodId |
| specificationReference | specificatieVerwijzing |

## Verwerkingsstatus van aanbod — Offering processing status

[`offering-processing-status.json`](schemas/offering-processing-status.json)

| English (UK) | Nederlands |
|---|---|
| status | status |
| offeringReference | aanbodVerwijzing |
| publicationReference | publicatieVerwijzing |
| reason | reden |
| eventId | eventId |

## Verzoek tot aanbod — Offering request

[`offering-request.json`](schemas/offering-request.json)

| English (UK) | Nederlands |
|---|---|
| requestId | verzoekId |
| specificationReference | specificatieVerwijzing |
| name | naam |
| cohort | cohort |
| requestedAt | aanvraagmoment |
| expectedIntake | verwachteInstroom |
