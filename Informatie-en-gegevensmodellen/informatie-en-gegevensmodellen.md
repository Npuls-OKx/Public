<!-- Gegenereerd door scripts/build-release.py uit release.json. Niet met de hand wijzigen: pas de bronnen aan en bouw opnieuw. -->

# Informatie- en gegevensmodellen

Wat onderwijsgegevens betekenen en in welke vorm ze over een koppeling gaan: de begrippen, het conceptueel informatiemodel, het logisch gegevensmodel, de JSON Schema's en de regels daarbij.

Versie 0.1.0


<!-- pagina-einde -->

## 1 Inleiding

Dit document legt vast wat onderwijsgegevens betekenen en in welke vorm ze over een koppeling gaan: de begrippen en hun definities, de objecttypen en hun samenhang, de entiteiten met hun velden, de JSON Schema's waartegen een implementatie kan valideren, de regels die zo'n schema niet kan uitdrukken, en per koppeling welk deel ervan meegaat.

**Aanleiding.** De modellen zijn eerder als bijlage bij de koppelvlakspecificatie uitgebracht. Ze hebben een eigen ritme: een veld erbij of een strakkere validatie raakt wel elke implementatie die tegen het schema valideert, maar niet de berichtstroom of het endpoint eromheen. Omgekeerd verandert een nieuwe koppeling vaak niets aan de vorm van de gegevens. Als bijlage deelden beide noodgedwongen één versienummer, en zei een versiesprong van het ene niets over het andere.

**Context.** OKx modelleert in vier lagen, van betekenis naar techniek. De begrippen leggen vast wat een term betekent; het conceptueel informatiemodel ordent die begrippen en hun samenhang; het logisch gegevensmodel zet dat om in entiteiten, velden en relaties, onafhankelijk van de techniek; het technisch gegevensmodel legt vast hoe dat over de lijn gaat. Dit document draagt alle vier de lagen en verbindt ze: elk objecttype in het informatiemodel staat in de begrippen, met een definitie waar die is vastgesteld en anders als open post; elke entiteit in het logisch model is via de brug in het informatiemodel terug te voeren op een objecttype, of staat daar als nog niet gebrugd; elke entiteit is terug te vinden als schema, en elk schema voor een object is terug te voeren op een entiteit (de schema's voor berichten, zoals een abonnement of een verwerkingsstatus, horen bij de koppeling). Laag 1 en 2 worden in de [meta-repository](https://github.com/Npuls-OKx/meta) gemodelleerd en gereviewd en komen hier als release-variant terecht.

| Laag | Wat de laag vastlegt | Waar |
|---|---|---|
| 1. Begrippen | Wat een term betekent | Dit document |
| 2. Conceptueel informatiemodel | Welke begrippen er zijn en hoe ze samenhangen | Dit document |
| 3. Logisch gegevensmodel | Entiteiten, velden en relaties, techniekonafhankelijk | Dit document |
| 4. Technisch gegevensmodel | De JSON Schema's waartegen een implementatie valideert | Dit document |

De [koppelvlakspecificatie](../Algemeen/inleiding.md) beschrijft welke koppelingen een systeem implementeert, met de koppelvlakdiensten en het berichtverkeer daarvan; zij verwijst naar dit pakket op een vastgelegde versie voor de vorm van wat er in die berichten zit. Deze modellen zijn **alfa**: ze kunnen nog wijzigen voordat ze worden vastgesteld. Wie ze implementeert, volgt ze zoals ze in de gebruikte uitgave staan ([U1](../Algemeen/uitgangspunten.md#u1-bouwblokken-liggen-vast-de-keuze-van-koppelingen-is-vrij)). Ze volgen de payloadvorm uit [U7](../Algemeen/uitgangspunten.md#u7-payload-plat-met-verwijzingen-en-de-sleutelconventie): plat, met verwijzingen tussen objecten in plaats van nesting, zodat een consument alleen ophaalt wat hij nodig heeft.

**Doel.** Een bouwer moet hieruit kunnen afleiden wat een term betekent, welke objecten er zijn, hoe ze samenhangen, welke velden ze dragen, en wat er geldt bovenop wat het schema afdwingt. Geslaagd is het document wanneer twee partijen die er onafhankelijk tegenaan bouwen berichten uitwisselen die elkaar begrijpen.

**Scope.** De begrippen met hun definitie en de relatie met MORA en het Kernmodel Onderwijsinformatie, het conceptueel informatiemodel met de ontwerpkeuzes en de mapping op OEAPI v6, het logisch gegevensmodel met de regels daarbij, het technisch gegevensmodel met de voorbeeldpayloads en de mapping van Engelse veldnamen naar hun Nederlandse oorsprong, en de gebruiksprofielen, die per afnemer van een koppeling vastleggen welke onderdelen van de payload hij gebruikt. HORA als derde referentiekader is nog niet onderzocht en staat als zodanig gemarkeerd. De interne structuur van een regelset, de endpoints waarover een payload gaat en de technische ontsluiting in OpenAPI vallen erbuiten, en al het overige eveneens.


<!-- pagina-einde -->

## Inhoudsopgave

- [1 Inleiding](#1-inleiding)
- [2 Begrippenlijst OKx](#2-begrippenlijst-okx)
  - [2.1 Context](#21-context)
  - [2.2 Inleiding](#22-inleiding)
  - [2.3 Doel](#23-doel)
  - [2.4 Scope](#24-scope)
  - [2.5 Dekking](#25-dekking)
  - [2.6 Begrippenfamilies](#26-begrippenfamilies)
  - [2.7 Objecttypen met een definitie](#27-objecttypen-met-een-definitie)
  - [2.8 Objecttypen zonder definitie](#28-objecttypen-zonder-definitie)
  - [2.9 Mapping naar de referentiekaders](#29-mapping-naar-de-referentiekaders)
  - [2.10 Objecten uit de kaders zonder OKx-objecttype](#210-objecten-uit-de-kaders-zonder-okx-objecttype)
  - [2.11 Verwante documenten](#211-verwante-documenten)
- [3 Conceptueel informatiemodel](#3-conceptueel-informatiemodel)
  - [3.1 Context](#31-context)
  - [3.2 Inleiding](#32-inleiding)
  - [3.3 Doel](#33-doel)
  - [3.4 Scope](#34-scope)
  - [3.5 Lezers en detailniveau](#35-lezers-en-detailniveau)
  - [3.6 Begrippenfamilies](#36-begrippenfamilies)
  - [3.7 Notatie](#37-notatie)
  - [3.8 Ontwerpkeuzes](#38-ontwerpkeuzes)
  - [3.9 Verwante documenten](#39-verwante-documenten)
  - [3.10 Informatiemodel OKx naast OEAPI v6](#310-informatiemodel-okx-naast-oeapi-v6)
    - [3.10.1 Context](#3101-context)
    - [3.10.2 Inleiding](#3102-inleiding)
    - [3.10.3 Doel](#3103-doel)
    - [3.10.4 Scope](#3104-scope)
    - [3.10.5 Notatie](#3105-notatie)
    - [3.10.6 Dekking door OEAPI v6](#3106-dekking-door-oeapi-v6)
    - [3.10.7 Verwante documenten](#3107-verwante-documenten)
- [4 Logisch gegevensmodel](#4-logisch-gegevensmodel)
  - [4.1 Onderwijsspecificatie](#41-onderwijsspecificatie)
  - [4.2 Onderwijsaanbod](#42-onderwijsaanbod)
  - [4.3 Resultaatstructuur en examenplan](#43-resultaatstructuur-en-examenplan)
  - [4.4 Specificatie en opleidingsaanbod](#44-specificatie-en-opleidingsaanbod)
  - [4.5 Specificatie en resultaat](#45-specificatie-en-resultaat)
  - [4.6 Specificatie en leeromgeving](#46-specificatie-en-leeromgeving)
  - [4.7 Regels bij de schema's](#47-regels-bij-de-schemas)
- [5 Technisch gegevensmodel](#5-technisch-gegevensmodel)
  - [5.1 address.json](#51-addressjson)
  - [5.2 application.json](#52-applicationjson)
  - [5.3 arrangement-status.json](#53-arrangement-statusjson)
  - [5.4 assessment-scale.json](#54-assessment-scalejson)
  - [5.5 bottleneck.json](#55-bottleneckjson)
  - [5.6 code.json](#56-codejson)
  - [5.7 education-design.json](#57-education-designjson)
  - [5.8 education-offering-delta.json](#58-education-offering-deltajson)
  - [5.9 education-offering.json](#59-education-offeringjson)
  - [5.10 education-specification-delta.json](#510-education-specification-deltajson)
  - [5.11 education-specification.json](#511-education-specificationjson)
  - [5.12 expertise-profile.json](#512-expertise-profilejson)
  - [5.13 geolocation.json](#513-geolocationjson)
  - [5.14 group.json](#514-groupjson)
  - [5.15 intake-finding.json](#515-intake-findingjson)
  - [5.16 intake-outcome.json](#516-intake-outcomejson)
  - [5.17 intake-rejection.json](#517-intake-rejectionjson)
  - [5.18 learning-outcome-designation.json](#518-learning-outcome-designationjson)
  - [5.19 learning-outcome.json](#519-learning-outcomejson)
  - [5.20 learning-resource-group.json](#520-learning-resource-groupjson)
  - [5.21 location.json](#521-locationjson)
  - [5.22 manifest-item.json](#522-manifest-itemjson)
  - [5.23 offering-association-changed.json](#523-offering-association-changedjson)
  - [5.24 offering-association.json](#524-offering-associationjson)
  - [5.25 offering-open-for-application.json](#525-offering-open-for-applicationjson)
  - [5.26 offering-processing-status.json](#526-offering-processing-statusjson)
  - [5.27 offering-reference.json](#527-offering-referencejson)
  - [5.28 offering-request.json](#528-offering-requestjson)
  - [5.29 offering-status-changed.json](#529-offering-status-changedjson)
  - [5.30 organisation-unit.json](#530-organisation-unitjson)
  - [5.31 period.json](#531-periodjson)
  - [5.32 placement-group-changed.json](#532-placement-group-changedjson)
  - [5.33 placement-group-collection.json](#533-placement-group-collectionjson)
  - [5.34 placement-group.json](#534-placement-groupjson)
  - [5.35 processing-status.json](#535-processing-statusjson)
  - [5.36 result-model.json](#536-result-modeljson)
  - [5.37 result-structure.json](#537-result-structurejson)
  - [5.38 room-type.json](#538-room-typejson)
  - [5.39 rule-set.json](#539-rule-setjson)
  - [5.40 schedule-notification.json](#540-schedule-notificationjson)
  - [5.41 scheduled-enrolment.json](#541-scheduled-enrolmentjson)
  - [5.42 scheduled-offering.json](#542-scheduled-offeringjson)
  - [5.43 scheduling-request.json](#543-scheduling-requestjson)
  - [5.44 scheduling-result.json](#544-scheduling-resultjson)
  - [5.45 source.json](#545-sourcejson)
  - [5.46 specification-changed.json](#546-specification-changedjson)
  - [5.47 specification-reference.json](#547-specification-referencejson)
  - [5.48 specification-status-changed.json](#548-specification-status-changedjson)
  - [5.49 student-choice-rule.json](#549-student-choice-rulejson)
  - [5.50 subscription.json](#550-subscriptionjson)
  - [5.51 timetable.json](#551-timetablejson)
  - [5.52 volume.json](#552-volumejson)
  - [5.53 Voorbeeldpayloads](#553-voorbeeldpayloads)
    - [5.53.1 Voorbeeld onderwijsspecificatie](#5531-voorbeeld-onderwijsspecificatie)
    - [5.53.2 Voorbeeld onderwijsaanbod](#5532-voorbeeld-onderwijsaanbod)
    - [5.53.3 Voorbeeld resultaatstructuur en examenplan](#5533-voorbeeld-resultaatstructuur-en-examenplan)
    - [5.53.4 Voorbeeld innameuitkomst](#5534-voorbeeld-innameuitkomst)
    - [5.53.5 Voorbeeld innameafkeuring](#5535-voorbeeld-innameafkeuring)
    - [5.53.6 Voorbeeld onderwijsontwerp](#5536-voorbeeld-onderwijsontwerp)
    - [5.53.7 Voorbeeld verzoek tot aanbod](#5537-voorbeeld-verzoek-tot-aanbod)
    - [5.53.8 Voorbeeld aanmeldbaar aanbod](#5538-voorbeeld-aanmeldbaar-aanbod)
    - [5.53.9 Voorbeeld aanbod-status-gewijzigd](#5539-voorbeeld-aanbod-status-gewijzigd)
    - [5.53.10 Voorbeeld onderwijsaanbod-delta](#55310-voorbeeld-onderwijsaanbod-delta)
    - [5.53.11 Voorbeeld inrichtingsstatus](#55311-voorbeeld-inrichtingsstatus)
    - [5.53.12 Voorbeeld verwerkingsstatus van aanbod](#55312-voorbeeld-verwerkingsstatus-van-aanbod)
    - [5.53.13 Voorbeeld aanmelding](#55313-voorbeeld-aanmelding)
    - [5.53.14 Voorbeeld verbintenissen](#55314-voorbeeld-verbintenissen)
    - [5.53.15 Voorbeeld verbintenistoestand-gewijzigd](#55315-voorbeeld-verbintenistoestand-gewijzigd)
    - [5.53.16 Voorbeeld plaatsingsgroepen](#55316-voorbeeld-plaatsingsgroepen)
    - [5.53.17 Voorbeeld plaatsingsgroep-gewijzigd](#55317-voorbeeld-plaatsingsgroep-gewijzigd)
    - [5.53.18 Voorbeeld roosteropdracht](#55318-voorbeeld-roosteropdracht)
    - [5.53.19 Voorbeeld roosteruitkomst](#55319-voorbeeld-roosteruitkomst)
    - [5.53.20 Voorbeeld rooster](#55320-voorbeeld-rooster)
    - [5.53.21 Voorbeeld geroosterde verbintenis](#55321-voorbeeld-geroosterde-verbintenis)
    - [5.53.22 Voorbeeld rooster-vastgesteld](#55322-voorbeeld-rooster-vastgesteld)
    - [5.53.23 Voorbeeld resultaatstructuur met beoordelingsschalen](#55323-voorbeeld-resultaatstructuur-met-beoordelingsschalen)
  - [5.54 Mapping veldnamen](#554-mapping-veldnamen)
    - [5.54.1 Aanbod-referentie — Offering reference](#5541-aanbod-referentie--offering-reference)
    - [5.54.2 Aanbod-status-gewijzigd — Offering status changed](#5542-aanbod-status-gewijzigd--offering-status-changed)
    - [5.54.3 Aanbodverbintenis — Offering association](#5543-aanbodverbintenis--offering-association)
    - [5.54.4 Aanmeldbaar aanbod voor centraal aanmelden — Offering open for application](#5544-aanmeldbaar-aanbod-voor-centraal-aanmelden--offering-open-for-application)
    - [5.54.5 Aanmelding — Application](#5545-aanmelding--application)
    - [5.54.6 Abonnement — Subscription](#5546-abonnement--subscription)
    - [5.54.7 Adres — Address](#5547-adres--address)
    - [5.54.8 Beoordelingsschaal — Assessment scale](#5548-beoordelingsschaal--assessment-scale)
    - [5.54.9 Bron — Source](#5549-bron--source)
    - [5.54.10 Code — Code](#55410-code--code)
    - [5.54.11 Expertise- of functieprofiel — Expertise profile](#55411-expertise--of-functieprofiel--expertise-profile)
    - [5.54.12 Geolocatie — Geolocation](#55412-geolocatie--geolocation)
    - [5.54.13 Geroosterd onderwijsaanbod — Scheduled offering](#55413-geroosterd-onderwijsaanbod--scheduled-offering)
    - [5.54.14 Geroosterde verbintenis — Scheduled enrolment](#55414-geroosterde-verbintenis--scheduled-enrolment)
    - [5.54.15 Groep — Group](#55415-groep--group)
    - [5.54.16 Innameafkeuring — Intake rejection](#55416-innameafkeuring--intake-rejection)
    - [5.54.17 Innamebevinding — Intake finding](#55417-innamebevinding--intake-finding)
    - [5.54.18 Innameuitkomst — Intake outcome](#55418-innameuitkomst--intake-outcome)
    - [5.54.19 Inrichtingsstatus — Arrangement status](#55419-inrichtingsstatus--arrangement-status)
    - [5.54.20 Knelpunt — Bottleneck](#55420-knelpunt--bottleneck)
    - [5.54.21 Leermiddelgroep — Learning resource group](#55421-leermiddelgroep--learning-resource-group)
    - [5.54.22 Leeruitkomst-aanduiding — Learning outcome designation](#55422-leeruitkomst-aanduiding--learning-outcome-designation)
    - [5.54.23 Leeruitkomst — Learning outcome](#55423-leeruitkomst--learning-outcome)
    - [5.54.24 Locatie — Location](#55424-locatie--location)
    - [5.54.25 Manifest-item — Manifest item](#55425-manifest-item--manifest-item)
    - [5.54.26 Omvang — Volume](#55426-omvang--volume)
    - [5.54.27 Onderwijsaanbod — Education offering](#55427-onderwijsaanbod--education-offering)
    - [5.54.28 Onderwijsaanbod-delta — Education offering delta](#55428-onderwijsaanbod-delta--education-offering-delta)
    - [5.54.29 Onderwijslocatie type — Room type](#55429-onderwijslocatie-type--room-type)
    - [5.54.30 Onderwijsontwerp — Education design](#55430-onderwijsontwerp--education-design)
    - [5.54.31 Onderwijsspecificatie-delta — Education specification delta](#55431-onderwijsspecificatie-delta--education-specification-delta)
    - [5.54.32 Onderwijsspecificatie — Education specification](#55432-onderwijsspecificatie--education-specification)
    - [5.54.33 OrganisatieEenheid — Organisation unit](#55433-organisatieeenheid--organisation-unit)
    - [5.54.34 Periode — Period](#55434-periode--period)
    - [5.54.35 Plaatsingsgroep — Placement group](#55435-plaatsingsgroep--placement-group)
    - [5.54.36 Plaatsingsgroep-gewijzigd — Placement group changed](#55436-plaatsingsgroep-gewijzigd--placement-group-changed)
    - [5.54.37 Plaatsingsgroepen van een aanbod — Placement group collection](#55437-plaatsingsgroepen-van-een-aanbod--placement-group-collection)
    - [5.54.38 Regelset — Rule set](#55438-regelset--rule-set)
    - [5.54.39 Resultaatmodel — Result model](#55439-resultaatmodel--result-model)
    - [5.54.40 Resultaatstructuur en examenplan — Result structure and exam plan](#55440-resultaatstructuur-en-examenplan--result-structure-and-exam-plan)
    - [5.54.41 Rooster — Timetable](#55441-rooster--timetable)
    - [5.54.42 Roostermelding — Schedule notification](#55442-roostermelding--schedule-notification)
    - [5.54.43 Roosteropdracht — Scheduling request](#55443-roosteropdracht--scheduling-request)
    - [5.54.44 Roosteruitkomst — Scheduling result](#55444-roosteruitkomst--scheduling-result)
    - [5.54.45 Specificatie-gewijzigd — Specification changed](#55445-specificatie-gewijzigd--specification-changed)
    - [5.54.46 Specificatie-referentie — Specification reference](#55446-specificatie-referentie--specification-reference)
    - [5.54.47 Specificatie-status-gewijzigd — Specification status changed](#55447-specificatie-status-gewijzigd--specification-status-changed)
    - [5.54.48 Student keuze regel — Student choice rule](#55448-student-keuze-regel--student-choice-rule)
    - [5.54.49 Verbintenistoestand gewijzigd — Offering association changed](#55449-verbintenistoestand-gewijzigd--offering-association-changed)
    - [5.54.50 Verwerkingsstatus — Processing status](#55450-verwerkingsstatus--processing-status)
    - [5.54.51 Verwerkingsstatus van aanbod — Offering processing status](#55451-verwerkingsstatus-van-aanbod--offering-processing-status)
    - [5.54.52 Verzoek tot aanbod — Offering request](#55452-verzoek-tot-aanbod--offering-request)
- [6 Gebruiksprofielen](#6-gebruiksprofielen)

<!-- pagina-einde -->

## 2 Begrippenlijst OKx

### 2.1 Context

De koppelvlakken van OKx wisselen informatie uit tussen instellingen en tussen systemen. Dat werkt alleen als een term aan beide kanten hetzelfde betekent.

### 2.2 Inleiding

Deze lijst geeft per begrip de schrijfwijze, een definitie en de vindplaats van die definitie, en legt elk begrip naast de referentiearchitecturen: de mbo-referentiearchitectuur (MORA), het Kernmodel Onderwijsinformatie (KOI) binnen de Referentiearchitectuur Onderwijs (ROSA), en de referentiearchitectuur van het hoger onderwijs (HORA). Een begrip zonder vindplaats staat er als open post in.

### 2.3 Doel

Vaststellen wat OKx onder een term verstaat, zodat een lezer van een specificatie niet hoeft te raden. De lijst is de toetssteen voor naamgeving in het informatiemodel, de koppelvlakspecificaties en de reviews.

### 2.4 Scope

De objecttypen en begrippen van het informatiemodel OKx, elk eerst gelegd naast MORA en het Kernmodel Onderwijsinformatie binnen ROSA. HORA is nog niet onderzocht. Termen uit de rest van de documentatie vallen buiten deze versie.

Gezocht in de volledige lijst van het MORA-informatiemodel (81 informatieobjecten, https://mora.mbodigitaal.nl/index.php/Informatiemodel) en in het volledige overzicht van het Kernmodel Onderwijsinformatie (https://rosa.wikixl.nl/index.php/Kernmodel_Onderwijsinformatie), opgehaald op 9 september 2026 en opnieuw op 14 september 2026. Een begrip dat in beide lijsten ontbreekt staat als 'geen tegenhanger gevonden'.

### 2.5 Dekking

De kaders zijn geraadpleegd op 14 september 2026.

| | |
|---|---|
| Begrippen en objecttypen | 93 |
| Met een definitie uit een referentiekader | 22 |
| Met een definitie uit een OKx-document | 21 |
| Zonder definitie | 50 |

### 2.6 Begrippenfamilies

De begrippenfamilies delen de keten in; het zijn de kolommen op de plaat van het [informatiemodel](#36-begrippenfamilies). De objecttypen eronder zijn het conceptuele informatiemodel.

| Begrip | Definitie | Herkomst | Bron |
|---|---|---|---|
| `Kwalificatiekader` | Het geheel van landelijk vastgestelde eisen waaraan een opleiding moet voldoen, voor het middelbaar en het hoger onderwijs. Vastgesteld en beheerd buiten OKx | nieuw voor OKx | [informatiemodel.md](#36-begrippenfamilies) |
| `Onderwijsaanbod` | Een specificatie die is ingepland: een periode, een capaciteit en waar van toepassing concrete plek, docent en tijd | verbijzondering van `onderwijsaanbod (koi)` (ROSA-KOI) | [informatiemodel.md](#36-begrippenfamilies) |
| `Onderwijskundig kader instelling` | De invulling door de instelling van de beoogde leeruitkomsten uit het kwalificatiekader | nieuw voor OKx | [informatiemodel.md](#36-begrippenfamilies) |
| `Onderwijsresultaat` | Vastgelegde en geformaliseerde beoordeling op basis van een of meer leerresultaten. | overgenomen uit ROSA-KOI | [onderwijsresultaat (koi)](https://rosa.wikixl.nl/index.php/Id-e5d21e5384c0482ba4a501571e69927a) |
| `Onderwijsspecificatie` | Het herbruikbare ontwerp van een onderwijsonderdeel, los van wanneer het draait en wie eraan meedoet | verbijzondering van `onderwijsaanbod (koi)` (ROSA-KOI) | [informatiemodel.md](#36-begrippenfamilies) |
| `Onderwijsverbintenis` | Een afspraak voor het gaan volgen, volgen en hebben gevolgd van onderwijs. | overgenomen uit ROSA-KOI | [onderwijsdeelname (koi)](https://rosa.wikixl.nl/index.php/Id-ec977035c9be4b01bb1c14a5950a1799) |
| `Resultaatstructuur` | De samenstelling en weging waarmee losse resultaten optellen tot een uitspraak over de beoogde leeruitkomsten, en daarmee over een kwalificatie of certificaat | nieuw voor OKx | [informatiemodel.md](#36-begrippenfamilies) |

### 2.7 Objecttypen met een definitie

Bij een verbijzondering gaat OKx verder dan het kader; de reden staat in de laatste kolom. Een noot geeft aan waar een citaat een oudere naam of schrijfwijze gebruikt.

| Objecttype | Begrip | Definitie | Herkomst | Bron | Reden of noot |
|---|---|---|---|---|---|
| `Aanmelding` | Buiten de kolommen | Het schriftelijke verzoek om een student toe te laten tot een school en/of een specifieke opleiding | overgenomen uit MORA | [Aanmelding](https://mora.mbodigitaal.nl/index.php/Id-666a838e-d9bd-c5fd-ad85-545ec69f1566) | Op de plaat gaat een aanmelding op aanbod (`Op basis van`) en loopt zij `middels` een verbintenis; een aanmelding `wordt` een inschrijving. Het verzoek om aanbod te maken is een ander objecttype: `Verzoek tot Aanbod / Intekening op specificatie`. |
| `Cohort` | Buiten de kolommen | Groep van studenten die onder hetzelfde onderwijs- en examenreglement vallen, binnen hetzelfde tijdvak (lopend van het eerste jaar van de opleiding tot en met het laatste jaar, uitgaande van de studieduur) | overgenomen uit MORA | [Cohort / periode](https://mora.mbodigitaal.nl/index.php/Id-67cf6837-c59e-52aa-47e6-006c572259e1) | Op de plaat groepeert het cohort studenten op de summatieve resultaatstructuur die op hen van toepassing is, en wordt het uitgewerkt in de OER. |
| `Examenplan` | Buiten de kolommen | Het examenplan geeft per kwalificatie een overzicht van de examenonderdelen en examens die een mbo-school inzet voor de examinering (kwalificerende beoordeling). Het examenplan geeft inzicht in de onderdelen die een student met een voldoende moet afsluiten om in aanmerking te komen voor een diploma. In het examenplan staat binnen welke omgeving (mbo-school of beroepspraktijk) de examens plaatsvinden. Hierbij houdt de school rekening met de praktische haalbaarheid van de examinering binnen de praktijksituatie en de afspraken in het sectoraal examenprofiel. In een examenplan staan de examenonderdelen en examens voor de beroepsgerichte eisen en de generieke taal- en rekeneisen. Ook de wijze waarop een school deze onderdelen examineert, staat in het examenplan. | overgenomen uit MORA | [Examenplan](https://mora.mbodigitaal.nl/index.php/Id-913bf380-1288-8a49-0bca-906d8b112e8f) |  |
| `Medewerker` | Buiten de kolommen | Een natuurlijk persoon die op grond van een overeenkomst werkzaam is voor een onderwijsorganisatie. | overgenomen uit ROSA-KOI | [onderwijsmedewerker (koi)](https://rosa.wikixl.nl/index.php/Id-5ea4d7d18cbc4f8eb3aea997a4d9b35d) |  |
| `OER` | Buiten de kolommen | Het onderwijs- en examenreglement bevat het onderwijsprogramma en het examenreglement en -handboek. In het OER staan de regels en afspraken die binnen de instelling gelden omtrent het onderwijs, de examinering en diplomering. Ieder cohort valt onder een eigen (specifiek voor het cohort) OER. | overgenomen uit MORA | [OER](https://mora.mbodigitaal.nl/index.php/Id-9841b314-8781-36c9-8033-ce304c022d72) | Buiten scope: OKx wisselt de OER niet uit, wel de summatieve resultaatstructuur die het examenplan erin draagt (ontwerpkeuze 10). |
| `Student` | Buiten de kolommen | Een persoon die aan onderwijsactiviteiten deelneemt of dat wil gaan doen. Dit omvat ingeschreven studenten, potentiële studenten en alumni | overgenomen uit MORA | [Student](https://mora.mbodigitaal.nl/index.php/Id-c7c163ee-2fa5-5b58-bc08-f401d0350c3a) |  |
| `Verzoek tot Aanbod / Intekening op specificatie` | Buiten de kolommen | Het `Verzoek tot Aanbod / Intekening op specificatie` is een verzoek om aanbod te maken voor een specificatie. Het heeft specificaties als input en leidt tot aanbod; aanmelden gebeurt daarna op dat aanbod en inschrijven is de verbintenis. | verbijzondering van `Leervraag` (MORA) | [informatiemodel.md](#38-ontwerpkeuzes) | MORA kent de leervraag als de vraag van de student wat hij wil leren. OKx verbijzondert die tot een uitwisselbaar verzoek op de specificatie dat leidt tot aanbod. De aanmelding op dat aanbod is op de plaat een eigen objecttype, overgenomen uit MORA. |
| `Waarde document (diploma / certificaat)` | Buiten de kolommen | Het bewijsstuk van een eindoordeel over het voltooien van een opleiding, keuzedeel, deelkwalificatie of module door een onderwijsaanbieder. | overgenomen uit MORA | [Waarde document (diploma / certificaat)](https://mora.mbodigitaal.nl/index.php/Id-8647eba0-e31d-5bcf-c12a-4d477069943c) |  |
| `Kerntaak` | Kwalificatiekader | Een kerntaak is een substantieel deel van de beroepsuitoefening naar belang omvang (tijdsbeslag of frequentie) of beide. Een kerntaak bestaat uit een geheel van inhoudelijk met elkaar samenhangende werkprocessen kenmerkend voor de beroepsuitoefening. Een kwalificatiedossier heeft een beperkt aantal kerntaken. Alle kerntaken samen beschrijven de essentie van de beroepsuitoefening van de betreffende beroepengroep. | overgenomen uit MORA | [Kerntaak](https://mora.mbodigitaal.nl/index.php/Id-99ef9489-49b3-4a3b-7a89-08ae36a3255e) |  |
| `Kwalificatie` | Kwalificatiekader | De kwalificatie is de combinatie van het basis- en profieldeel uit het kwalificatiedossier. De kwalificatie omvat wat de beginnend beroepsbeoefenaar moet kennen en kunnen als hij gediplomeerd is en start op de arbeidsmarkt | overgenomen uit MORA | [Kwalificatie](https://mora.mbodigitaal.nl/index.php/Id-f54b73a9-9562-2b28-deca-724e992bbcdb) |  |
| `Kwalificatie dossier` | Kwalificatiekader | Het kwalificatiedossier beschrijft de eisen waaraan een student moet voldoen om zijn diploma te behalen. Elk dossier bevat een of meer kwalificaties en iedere kwalificatie leidt tot een diploma. Alle kwalificatiedossiers samen, aangevuld met de keuzedelen, vormen de kwalificatiestructuur. Een kwalificatiedossier bestaat uit een basisdeel en een of meer profieldelen. Het basisdeel bevat de generieke onderdelen Nederlandse taal, rekenen, loopbaan en burgerschap en Engels (uitsluitend voor niveau 4). Verder bevat het gemeenschappelijke elementen, die gelden voor alle kwalificaties in het dossier: kerntaken, werkprocessen, vakkennis, vaardigheden en houdingsaspecten. Het profieldeel beschrijft de specifieke onderdelen. Keuzedelen zijn een plus op de kwalificatie en maken de opleiding compleet. | overgenomen uit MORA | [Kwalificatie dossier](https://mora.mbodigitaal.nl/index.php/Id-3389d485-20a7-6e53-21df-d09eb49d4762) |  |
| `Werkproces` | Kwalificatiekader | Een werkproces is een afgebakend geheel van beroepshandelingen binnen een kerntaak. Het werkproces kent een begin en een eind heeft een resultaat en wordt als kenmerkend herkend in de beroepspraktijk. Een werkproces bestaat dus nooit uit één handeling of gedraging. Meerdere werkprocessen kunnen gelijktijdig lopen. Dat ze een begin en eind hebben wil niet per se zeggen dat ze na elkaar komen maar dat ze duidelijk te onderscheiden zijn van andere werkprocessen. | overgenomen uit MORA | [Werkproces](https://mora.mbodigitaal.nl/index.php/Id-9cf4d404-b06c-473f-57d9-3945af33cfa8) |  |
| `Examengelegenheid` | Onderwijsaanbod | Het georganiseerde aanbod van een examenmoment: planning, locatie, surveillant-capaciteit en kandidaten, gekoppeld aan precies één `Examenspecificatie`. | afgeleid uit het vlakkenmodel, afgestemd op klus 53 | [leerroute-1-regulier.md](../Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#betrokken-informatie-bij-proces) | Het citaat noemt `Examenspecificatie`; in het informatiemodel heet dat objecttype `Examenonderdeelspecificatie`. |
| `Opleiding aanbod` | Onderwijsaanbod | Een opleidingseenheid die door een onderwijsaanbieder aangeboden wordt in een bepaalde vorm, al dan niet op een bepaalde onderwijslocatie, waarop een onderwijsvolger zich kan inschrijven | overgenomen uit MORA | [Aangeboden opleiding](https://mora.mbodigitaal.nl/index.php/Id-e723f9e6-adfc-40a1-0527-ee1b75b380dc) |  |
| `Opleidingsaanbod van Instelling` | Onderwijsaanbod | Het geheel van opleiding dat door de instelling wordt aangeboden | overgenomen uit MORA | [Opleidingen overzicht](https://mora.mbodigitaal.nl/index.php/Id-9a23241c-a60e-6623-e13a-d945a761ab17) |  |
| `Toetsgelegenheid` | Onderwijsaanbod | Het georganiseerde aanbod van een toetsmoment: wanneer, waar en onder welke condities een toetsonderdeel wordt afgenomen, gekoppeld aan precies één `Toetsonderdeel-specificatie`. | afgeleid uit het vlakkenmodel, afgestemd op klus 53 | [leerroute-1-regulier.md](../Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#betrokken-informatie-bij-proces) | Het citaat schrijft `Toetsonderdeel-specificatie` met koppelteken, de oudere schrijfwijze van `Toetsonderdeel specificatie`. |
| `Leeruitkomst` | Onderwijskundig kader instelling | Een leeruitkomst is de invulling door de instelling van wat het kwalificatiekader beoogt: wat een student moet kennen en kunnen, zo geformuleerd dat specificaties ernaar kunnen verwijzen en dat behaalde toets- en examenresultaten er het bewijs voor leveren. | afgeleid uit het vlakkenmodel, afgestemd op klus 53 | [informatiemodel.md](#38-ontwerpkeuzes) |  |
| `Formatief resultaat` | Onderwijsresultaat | Een waardering die de student informatie geeft over de kwaliteit en voortgang van zijn of haar leren, maar niet meetelt voor de uiteindelijke kwalificering. Formatieve resultaten worden vastgelegd conform de formatieve resultaatstructuur. Formatieve resultaten worden ook wel toetsresultaten genoemd | overgenomen uit MORA | [Formatief resultaat](https://mora.mbodigitaal.nl/index.php/Id-2bd2c72b-08d2-169d-9ed1-f4868ad34f5c) |  |
| `Formatieve beoordeling` | Onderwijsresultaat | Een beoordeling, veelal van een toets, die niet meetelt voor de uiteindelijke kwalificering, maar de lerende informatie geeft over de kwaliteit van zijn of haar leren | overgenomen uit MORA | [Formatieve beoordeling](https://mora.mbodigitaal.nl/index.php/Id-26fa321c-d407-817f-68c5-5509997d821b) |  |
| `Summatief resultaat` | Onderwijsresultaat | Een formele, door de instelling geregistreerde waardering voor summatief gemaakt werk (zoals een examen of BPV-beoordeling) die meetelt voor de uiteindelijke kwalificering. Summatieve resultaten worden vastgelegd conform de summatieve resultaatstructuur. Summatieve resultaten worden ook wel examenresultaten genoemd | overgenomen uit MORA | [Summatief resultaat](https://mora.mbodigitaal.nl/index.php/Id-beaf106a-f329-b3ed-e513-6814b1fd65fa) |  |
| `Summatieve beoordeling` | Onderwijsresultaat | De beoordeling van summatief gemaakt werk, zoals de beoordeling van een examen of een BPV-beoordeling | overgenomen uit MORA | [Summatieve beoordeling](https://mora.mbodigitaal.nl/index.php/Id-0a14e5af-bf2e-2584-3320-095341367128) |  |
| `Examenonderdeelspecificatie` | Onderwijsspecificatie | De specificatie van een summatief examen (opstelling, instrumenten, beoordelingskader) zoals vastgesteld door de examencommissie, gekoppeld aan te behalen leeruitkomsten of werkprocessen. | verbijzondering van `Examen` (MORA) | [leerroute-1-regulier.md](../Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#betrokken-informatie-bij-proces) | MORA beschrijft het examen als onderzoek naar kennis, inzicht, houding en vaardigheden. OKx specificeert het examenonderdeel apart van de examengelegenheid waarop het wordt afgenomen. De bron schrijft `Examenspecificatie`; op de plaat heet het objecttype `Examenonderdeelspecificatie` (ontwerpkeuze 9: een examenonderdeel is een specialisatie van een toetsonderdeel). |
| `Keuzedeelruimte` | Onderwijsspecificatie | Een keuzedeelruimte is onderwijskundig vrijgemaakte ruimte van een bepaalde omvang waarin een student een keuzedeel kiest | nieuw voor OKx | [informatiemodel.md](#38-ontwerpkeuzes) |  |
| `Leeronderdeel specificatie` | Onderwijsspecificatie | De specificatie van het deel van de onderwijseenheid (onder meer bestaande uit lesstof en opdrachten) waarin de student competenties kan verwerven. | afgeleid uit klus 53 (alignment MORA en HORA) | [leerroute-1-regulier.md](../Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#betrokken-informatie-bij-proces) | MORA beschrijft de leertaak als lesstof en opdrachten. OKx maakt daar een herbruikbare specificatie van, binnen de onderwijseenheid. |
| `Les specificatie` | Onderwijsspecificatie | De specificatie van het kleinste geplande leermoment binnen een leeronderdeel: welke lesinhoud, leeractiviteit of toetsactiviteit in dat moment wordt aangeboden. | afgeleid uit het vlakkenmodel, afgestemd op klus 53 | [leerroute-1-regulier.md](../Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#betrokken-informatie-bij-proces) |  |
| `Nominale Leerroute` | Onderwijsspecificatie | Een nominale leerroute is de ordening in de tijd van de onderdelen van een onderwijsspecificatiestructuur, voor een bepaalde opleiding, leerroute (BOL/BBL) en een bepaald instroommoment | verbijzondering van `Onderwijs programma` (MORA) | [informatiemodel.md](#38-ontwerpkeuzes) | MORA noemt de standaard leerroute als iets wat het onderwijsprogramma beschrijft, en de nominale leerroute als gegeven van dat programma, zonder eigen definitie. OKx maakt er een eigen objecttype van, zodat de specificatie zelf geen beoogd aanbodmoment draagt. Opgehaald 2026-11-23. |
| `Onderwijseenheid specificatie` | Onderwijsspecificatie | De specificatie van de fundamentele eenheid waarin onderwijs wordt ontworpen en aangeboden, in de vorm van een samenhangend stelsel van één of meer (beoogde) leeruitkomsten, leeronderdelen en/of toetsonderdelen. (NB: Leeruitkomsten omvat o.a. kennis, inzicht en vaardigheden.) | afgeleid uit klus 53 (alignment MORA en HORA) | [leerroute-1-regulier.md](../Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#betrokken-informatie-bij-proces) | KOI beschrijft de onderwijseenheid als samenhangend geheel met een leerdoel. OKx specificeert die eenheid met leeruitkomsten, leeronderdelen en toetsonderdelen, los van de inplanning. |
| `Opleidingsprogramma specificatie` | Onderwijsspecificatie | Een samenhangende verzameling van één of meer (deel)programma's, onderwijseenheden, of leeruitkomsten die kunnen leiden tot een kwalificatie. | afgeleid uit klus 53 (alignment MORA en HORA) | [leerroute-1-regulier.md](../Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#betrokken-informatie-bij-proces) | De specificatiekant van het MORA-begrip onderwijs programma. MORA beschrijft het programma inclusief de planbaarheid; OKx scheidt de specificatie van het aanbod. |
| `Toetsonderdeel specificatie` | Onderwijsspecificatie | De specificatie van het deel van de onderwijseenheid (bestaand uit een onderzoek naar kennis, inzicht, houding en vaardigheden van de student), waarmee wordt vastgesteld over welke competenties de student beschikt, leidend tot een formatieve of summatieve beoordeling. | afgeleid uit het vlakkenmodel, afgestemd op klus 53 | [leerroute-1-regulier.md](../Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#betrokken-informatie-bij-proces) |  |
| `Examengelegenheid verbintenis` | Onderwijsverbintenis | De relatie tussen kandidaat en `Examengelegenheid`: inschrijving op en deelname aan de examenafname. | verbijzondering van `Examen deelname` (MORA) | [leerroute-1-regulier.md](../Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#betrokken-informatie-bij-proces) | MORA registreert de examensessie waarin een examen wordt afgenomen. OKx legt de relatie vast tussen de kandidaat en de examengelegenheid, met dezelfde informatiestructuur als de toetsgelegenheidverbintenis. |
| `Inschrijving` | Onderwijsverbintenis | Een overeenkomst tussen de onderwijsaanbieder en de student waar de rechten en plichten van onderwijsaanbieder en student in staan. Deze overeenkomst bevat ook voorwaarden waarin o.a. is opgenomen dat de student (en bij minderjarigen de ouders) akkoord gaan met alle voor het onderwijs relevante onderdelen zoals de BPV | overgenomen uit MORA | [Inschrijving](https://mora.mbodigitaal.nl/index.php/Id-b329667d-f273-4c9c-2866-73ccce570d18) |  |
| `Lesgroep` | Onderwijsverbintenis | Een lesgroep is een groep studenten die op hetzelfde moment leergelegenheden volgen; zij hoeven daarvoor niet dezelfde onderwijsspecificatie te volgen | verbijzondering van `Lesgroep` (ROSA-KOI) | [informatiemodel.md](#38-ontwerpkeuzes) | ROSA kent de lesgroep als waarde van een groepstype. OKx maakt er een objecttype van dat verbintenissen op een leergelegenheid groepeert, en legt vast dat de studenten erin niet dezelfde onderwijsspecificatie hoeven te volgen. Opgehaald 2026-11-23. |
| `Planningsgroep` | Onderwijsverbintenis | Een planningsgroep is een opdeling van een plaatsingsgroep voor een roosterbaar moment, wanneer de plaatsingsgroep niet in een keer past binnen de capaciteit van ruimte, begeleiding of middelen | nieuw voor OKx | [informatiemodel.md](#38-ontwerpkeuzes) |  |
| `Toetsgelegenheid verbintenis` | Onderwijsverbintenis | De relatie tussen een persoon en een `Toetsgelegenheid`: de feitelijke (voorbereide of lopende) deelname aan dat toetsmoment. | afgeleid uit het vlakkenmodel, afgestemd op klus 53 | [leerroute-1-regulier.md](../Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#betrokken-informatie-bij-proces) |  |
| `Formatieve resultaat structuur` | Resultaatstructuur | Structuur voor de geordende vastlegging van formatieve resultaten bij een opleidingsonderdeel. Per opleidingsonderdeel kunnen één of meerdere resultaatstructuren worden gemaakt. Een formatieve resultaatstructuur bestaat uit een aantal toetsen waarvan de formatieve resultaten kunnen vastgelegd en een berekeningswijze om tot een eindresultaat voor het opleidingsonderdeel als geheel te komen | overgenomen uit MORA | [Formatieve resultaat structuur](https://mora.mbodigitaal.nl/index.php/Id-a5f45830-ae81-5110-df27-b47e642a54a3) |  |
| `Summatieve resultaat structuur` | Resultaatstructuur | Structuur voor de geordende vastlegging van summatieve resultaten bij een onderwijsprogramma. Een summatieve resultaatstructuur bestaat uit een aantal examens of examenonderdelen waarvan de summatieve resultaten kunnen worden vastgelegd en een berekeningswijze om tot een eindresultaat voor het onderwijsprogramma als geheel te komen | overgenomen uit MORA | [Summatieve resultaat structuur](https://mora.mbodigitaal.nl/index.php/Id-a3020bda-2b3d-d3ac-ea08-a5be84de56cc) |  |

### 2.8 Objecttypen zonder definitie

Deze objecttypen staan op de plaat maar hebben nog geen definitie. Waar een kader een tegenhanger kent is dat een verbijzondering waarvan de eigen definitie nog ontbreekt; de mapping hieronder toont de tegenhanger en de reden.

| Begrip | Objecttypen |
|---|---|
| Buiten de kolommen | `Expertise of functieprofiel`, `Onderwijslocatie vlekkenplan`, `Organisatie-eenheid`, `Persoon`, `Plaatsingsgroep` |
| Kwalificatiekader | `Eindkwalificatie`, `Kwalificatiestructuur SBB`, `Landelijk Opleidingsprofiel`, `Werkveld of beroepenveld of deelnemer competentie` |
| Onderwijsaanbod | `Keuzedeel aanbod`, `Leergelegenheid`, `Lesgelegenheid`, `Minor aanbod`, `Onderwijseenheid aanbod`, `Onderwijslocatie`, `Opleidingsprogramma aanbod` |
| Onderwijskundig kader instelling | `Competenties / Skills`, `Inzicht`, `Kennis`, `Vaardigheid` |
| Onderwijsresultaat | `Aanwezigheid`, `Examengelegenheid resultaat`, `Keuzedeel resultaat`, `Leergelegenheid resultaat`, `Lesgelegenheid resultaat`, `Minor resultaat`, `Onderwijseenheid resultaat`, `Opleiding resultaat`, `Opleidingsprogramma resultaat`, `Toetsgelegenheid resultaat` |
| Onderwijsspecificatie | `Keuzedeel`, `Keuzedeel specificatie`, `Minor`, `Minor ruimte`, `Minor specificatie`, `Onderwijslocatie type`, `Onderwijsvorm`, `Opleiding specificatie`, `Student keuze regelset` |
| Onderwijsverbintenis | `Keuzedeel aanbod verbintenis`, `Leergelegenheid verbintenis`, `Lesgelegenheid verbintenis`, `Minor aanbod verbintenis`, `Onderwijseenheid aanbod verbintenis`, `Opleiding aanbod verbintenis`, `Opleidingsprogramma aanbod verbintenis` |
| Resultaatstructuur | `Examenonderdeel weging`, `Persoonlijke ontwikkeling`, `Summatief Afrondingscriterium`, `Toetsonderdeel weging` |

### 2.9 Mapping naar de referentiekaders

Per kader een van drie uitkomsten: een tegenhanger met link, `geen tegenhanger gevonden`, of `nog niet onderzocht`. Bij een verbijzondering staat de reden erbij.

| Begrip of objecttype | ROSA-KOI | MORA | HORA | Reden bij verbijzondering |
|---|---|---|---|---|
| `Kwalificatiekader` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Onderwijsaanbod` | [`onderwijsaanbod (koi)`](https://rosa.wikixl.nl/index.php/Id-6d1ed39571de4ee5b1aefcf051991478) (verbijzondering) | geen tegenhanger gevonden | nog niet onderzocht | KOI vat ontwerp en uitvoering samen in een begrip. OKx splitst dat in de onderwijsspecificatie, het herbruikbare ontwerp, en het onderwijsaanbod, de ingeplande uitvoering. |
| `Onderwijskundig kader instelling` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Onderwijsresultaat` | [`onderwijsresultaat (koi)`](https://rosa.wikixl.nl/index.php/Id-e5d21e5384c0482ba4a501571e69927a) | [`Summatief resultaat`](https://mora.mbodigitaal.nl/index.php/Id-beaf106a-f329-b3ed-e513-6814b1fd65fa) (verbijzondering) | nog niet onderzocht | MORA scheidt het summatieve en het formatieve resultaat. OKx gebruikt onderwijsresultaat als de overkoepelende term van KOI en houdt het onderscheid in de resultaatstructuur. |
| `Onderwijsspecificatie` | [`onderwijsaanbod (koi)`](https://rosa.wikixl.nl/index.php/Id-6d1ed39571de4ee5b1aefcf051991478) (verbijzondering) | geen tegenhanger gevonden | nog niet onderzocht | De ontwerpkant van het KOI-begrip onderwijsaanbod, losgemaakt van de inplanning omdat een specificatie herbruikbaar is over meerdere aanbodmomenten. |
| `Onderwijsverbintenis` | [`onderwijsdeelname (koi)`](https://rosa.wikixl.nl/index.php/Id-ec977035c9be4b01bb1c14a5950a1799) | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Resultaatstructuur` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Aanmelding` | geen tegenhanger gevonden | [`Aanmelding`](https://mora.mbodigitaal.nl/index.php/Id-666a838e-d9bd-c5fd-ad85-545ec69f1566) | nog niet onderzocht |  |
| `Cohort` | geen tegenhanger gevonden | [`Cohort / periode`](https://mora.mbodigitaal.nl/index.php/Id-67cf6837-c59e-52aa-47e6-006c572259e1) | nog niet onderzocht |  |
| `Examenplan` | geen tegenhanger gevonden | [`Examenplan`](https://mora.mbodigitaal.nl/index.php/Id-913bf380-1288-8a49-0bca-906d8b112e8f) | nog niet onderzocht |  |
| `Expertise of functieprofiel` | nog niet onderzocht | nog niet onderzocht | nog niet onderzocht |  |
| `Medewerker` | [`onderwijsmedewerker (koi)`](https://rosa.wikixl.nl/index.php/Id-5ea4d7d18cbc4f8eb3aea997a4d9b35d) | geen tegenhanger gevonden | nog niet onderzocht |  |
| `OER` | geen tegenhanger gevonden | [`OER`](https://mora.mbodigitaal.nl/index.php/Id-9841b314-8781-36c9-8033-ce304c022d72) | nog niet onderzocht |  |
| `Onderwijslocatie vlekkenplan` | nog niet onderzocht | nog niet onderzocht | nog niet onderzocht |  |
| `Organisatie-eenheid` | nog niet onderzocht | nog niet onderzocht | nog niet onderzocht |  |
| `Persoon` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Plaatsingsgroep` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Student` | [`onderwijsdeelnemer (koi)`](https://rosa.wikixl.nl/index.php/Id-ca1e8048bd094f02a348cf843fa07ae7) | [`Student`](https://mora.mbodigitaal.nl/index.php/Id-c7c163ee-2fa5-5b58-bc08-f401d0350c3a) | nog niet onderzocht |  |
| `Verzoek tot Aanbod / Intekening op specificatie` | geen tegenhanger gevonden | [`Leervraag`](https://mora.mbodigitaal.nl/index.php/Id-306e945a-d2ff-000e-f950-f1acaa91a0bc) (verbijzondering) | nog niet onderzocht | MORA kent de leervraag als de vraag van de student wat hij wil leren. OKx verbijzondert die tot een uitwisselbaar verzoek op de specificatie dat leidt tot aanbod. De aanmelding op dat aanbod is op de plaat een eigen objecttype, overgenomen uit MORA. |
| `Waarde document (diploma / certificaat)` | geen tegenhanger gevonden | [`Waarde document (diploma / certificaat)`](https://mora.mbodigitaal.nl/index.php/Id-8647eba0-e31d-5bcf-c12a-4d477069943c) | nog niet onderzocht |  |
| `Eindkwalificatie` | nog niet onderzocht | nog niet onderzocht | nog niet onderzocht |  |
| `Kerntaak` | geen tegenhanger gevonden | [`Kerntaak`](https://mora.mbodigitaal.nl/index.php/Id-99ef9489-49b3-4a3b-7a89-08ae36a3255e) | nog niet onderzocht |  |
| `Kwalificatie` | geen tegenhanger gevonden | [`Kwalificatie`](https://mora.mbodigitaal.nl/index.php/Id-f54b73a9-9562-2b28-deca-724e992bbcdb) | nog niet onderzocht |  |
| `Kwalificatie dossier` | geen tegenhanger gevonden | [`Kwalificatie dossier`](https://mora.mbodigitaal.nl/index.php/Id-3389d485-20a7-6e53-21df-d09eb49d4762) | nog niet onderzocht |  |
| `Kwalificatiestructuur SBB` | nog niet onderzocht | nog niet onderzocht | nog niet onderzocht |  |
| `Landelijk Opleidingsprofiel` | nog niet onderzocht | nog niet onderzocht | nog niet onderzocht |  |
| `Werkproces` | geen tegenhanger gevonden | [`Werkproces`](https://mora.mbodigitaal.nl/index.php/Id-9cf4d404-b06c-473f-57d9-3945af33cfa8) | nog niet onderzocht |  |
| `Werkveld of beroepenveld of deelnemer competentie` | nog niet onderzocht | nog niet onderzocht | nog niet onderzocht |  |
| `Examengelegenheid` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Keuzedeel aanbod` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Leergelegenheid` | geen tegenhanger gevonden | [`Leeractiviteit`](https://mora.mbodigitaal.nl/index.php/Id-b25709e2-388a-d36b-696b-b82fd908f076) (verbijzondering) | nog niet onderzocht | De ingeplande kant van de MORA-leeractiviteit, op het niveau van een groep lessen. |
| `Lesgelegenheid` | geen tegenhanger gevonden | [`Leeractiviteit`](https://mora.mbodigitaal.nl/index.php/Id-b25709e2-388a-d36b-696b-b82fd908f076) (verbijzondering) | nog niet onderzocht | De ingeplande kant van de MORA-leeractiviteit, op het niveau van een enkele les. |
| `Minor aanbod` | nog niet onderzocht | nog niet onderzocht | nog niet onderzocht |  |
| `Onderwijseenheid aanbod` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Onderwijslocatie` | nog niet onderzocht | nog niet onderzocht | nog niet onderzocht |  |
| `Opleiding aanbod` | geen tegenhanger gevonden | [`Aangeboden opleiding`](https://mora.mbodigitaal.nl/index.php/Id-e723f9e6-adfc-40a1-0527-ee1b75b380dc) | nog niet onderzocht |  |
| `Opleidingsaanbod van Instelling` | geen tegenhanger gevonden | [`Opleidingen overzicht`](https://mora.mbodigitaal.nl/index.php/Id-9a23241c-a60e-6623-e13a-d945a761ab17) | nog niet onderzocht |  |
| `Opleidingsprogramma aanbod` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Toetsgelegenheid` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Competenties / Skills` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Inzicht` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Kennis` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Leeruitkomst` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Vaardigheid` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Aanwezigheid` | geen tegenhanger gevonden | [`Aan- en afwezigheid`](https://mora.mbodigitaal.nl/index.php/Id-64aa6ac8-d531-7df9-8bcd-c5e09d4c15e9) (verbijzondering) | nog niet onderzocht | OKx legt alleen de aanwezigheid vast, als resultaat op een lesgelegenheid. |
| `Examengelegenheid resultaat` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Formatief resultaat` | geen tegenhanger gevonden | [`Formatief resultaat`](https://mora.mbodigitaal.nl/index.php/Id-2bd2c72b-08d2-169d-9ed1-f4868ad34f5c) | nog niet onderzocht |  |
| `Formatieve beoordeling` | geen tegenhanger gevonden | [`Formatieve beoordeling`](https://mora.mbodigitaal.nl/index.php/Id-26fa321c-d407-817f-68c5-5509997d821b) | nog niet onderzocht |  |
| `Keuzedeel resultaat` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Leergelegenheid resultaat` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Lesgelegenheid resultaat` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Minor resultaat` | nog niet onderzocht | nog niet onderzocht | nog niet onderzocht |  |
| `Onderwijseenheid resultaat` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Opleiding resultaat` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Opleidingsprogramma resultaat` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Summatief resultaat` | geen tegenhanger gevonden | [`Summatief resultaat`](https://mora.mbodigitaal.nl/index.php/Id-beaf106a-f329-b3ed-e513-6814b1fd65fa) | nog niet onderzocht |  |
| `Summatieve beoordeling` | geen tegenhanger gevonden | [`Summatieve beoordeling`](https://mora.mbodigitaal.nl/index.php/Id-0a14e5af-bf2e-2584-3320-095341367128) | nog niet onderzocht |  |
| `Toetsgelegenheid resultaat` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Examenonderdeelspecificatie` | geen tegenhanger gevonden | [`Examen`](https://mora.mbodigitaal.nl/index.php/Id-9c12b2e2-2413-3a7b-ac80-bd44f5e381a5) (verbijzondering) | nog niet onderzocht | MORA beschrijft het examen als onderzoek naar kennis, inzicht, houding en vaardigheden. OKx specificeert het examenonderdeel apart van de examengelegenheid waarop het wordt afgenomen. |
| `Keuzedeel` | geen tegenhanger gevonden | [`Keuzedeel`](https://mora.mbodigitaal.nl/index.php/Id-018c4a8c-4129-ce3e-66a6-55ad855f7661) (verbijzondering) | nog niet onderzocht | In MORA hangt het keuzedeel in de kwalificatiestructuur, naast het kwalificatiedossier. In OKx is het keuzedeel een specialisatie van de opleidingsprogrammaspecificatie: het ontwerp waarmee een instelling het landelijke keuzedeel aanbiedt. Dezelfde naam, een andere plek. |
| `Keuzedeel specificatie` | nog niet onderzocht | nog niet onderzocht | nog niet onderzocht |  |
| `Keuzedeelruimte` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Leeronderdeel specificatie` | geen tegenhanger gevonden | [`Leertaak`](https://mora.mbodigitaal.nl/index.php/Id-be2dc6b8-cf25-4bd4-2950-2a4c2e4f2ffa) (verbijzondering) | nog niet onderzocht | MORA beschrijft de leertaak als lesstof en opdrachten. OKx maakt daar een herbruikbare specificatie van, binnen de onderwijseenheid. |
| `Les specificatie` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Minor` | nog niet onderzocht | nog niet onderzocht | nog niet onderzocht |  |
| `Minor ruimte` | nog niet onderzocht | nog niet onderzocht | nog niet onderzocht |  |
| `Minor specificatie` | nog niet onderzocht | nog niet onderzocht | nog niet onderzocht |  |
| `Nominale Leerroute` | geen tegenhanger gevonden | [`Onderwijs programma`](https://mora.mbodigitaal.nl/index.php/Id-3a7bb8e1-5748-3381-24f6-43c98479fe35) (verbijzondering) | nog niet onderzocht | MORA noemt de standaard leerroute als iets wat het onderwijsprogramma beschrijft, en de nominale leerroute als gegeven van dat programma, zonder eigen definitie. OKx maakt er een eigen objecttype van, zodat de specificatie zelf geen beoogd aanbodmoment draagt. Opgehaald 2026-11-23. |
| `Onderwijseenheid specificatie` | [`onderwijseenheid (koi)`](https://rosa.wikixl.nl/index.php/Id-c74c161c6f1f4690933a31ce4d11f3b8) (verbijzondering) | [`Opleidings-onderdeel`](https://mora.mbodigitaal.nl/index.php/Id-17db36ca-368f-450e-cbfe-604b2fafee6e) (verbijzondering) | nog niet onderzocht | KOI beschrijft de onderwijseenheid als samenhangend geheel met een leerdoel. OKx specificeert die eenheid met leeruitkomsten, leeronderdelen en toetsonderdelen, los van de inplanning. |
| `Onderwijslocatie type` | nog niet onderzocht | nog niet onderzocht | nog niet onderzocht |  |
| `Onderwijsvorm` | nog niet onderzocht | nog niet onderzocht | nog niet onderzocht |  |
| `Opleiding specificatie` | geen tegenhanger gevonden | [`Opleidings eenheid`](https://mora.mbodigitaal.nl/index.php/Id-422e89b9-f9e3-a3ae-56f7-25855f01d433) (verbijzondering) | nog niet onderzocht | MORA beschrijft de opleidingseenheid naar het waardedocument dat volgt. OKx gebruikt de specificatie als de instellingseigen beschrijving van die eenheid. |
| `Opleidingsprogramma specificatie` | geen tegenhanger gevonden | [`Onderwijs programma`](https://mora.mbodigitaal.nl/index.php/Id-3a7bb8e1-5748-3381-24f6-43c98479fe35) (verbijzondering) | nog niet onderzocht | De specificatiekant van het MORA-begrip onderwijs programma. MORA beschrijft het programma inclusief de planbaarheid; OKx scheidt de specificatie van het aanbod. |
| `Student keuze regelset` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Toetsonderdeel specificatie` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Examengelegenheid verbintenis` | geen tegenhanger gevonden | [`Examen deelname`](https://mora.mbodigitaal.nl/index.php/Id-abbf4971-fe71-2b56-20f1-6135b4a1eb82) (verbijzondering) | nog niet onderzocht | MORA registreert de examensessie waarin een examen wordt afgenomen. OKx legt de relatie vast tussen de kandidaat en de examengelegenheid, met dezelfde informatiestructuur als de toetsgelegenheidverbintenis. |
| `Inschrijving` | geen tegenhanger gevonden | [`Inschrijving`](https://mora.mbodigitaal.nl/index.php/Id-b329667d-f273-4c9c-2866-73ccce570d18) | nog niet onderzocht |  |
| `Keuzedeel aanbod verbintenis` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Leergelegenheid verbintenis` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Lesgelegenheid verbintenis` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Lesgroep` | [`Lesgroep (groepstype, ROSA 1.1)`](https://rosa.wikixl.nl/index.php/Rosa_1.1/doc/attribuutsoort/groep_typen.lesgroep) (verbijzondering) | geen tegenhanger gevonden | nog niet onderzocht | ROSA kent de lesgroep als waarde van een groepstype. OKx maakt er een objecttype van dat verbintenissen op een leergelegenheid groepeert, en legt vast dat de studenten erin niet dezelfde onderwijsspecificatie hoeven te volgen. Opgehaald 2026-11-23. |
| `Minor aanbod verbintenis` | nog niet onderzocht | nog niet onderzocht | nog niet onderzocht |  |
| `Onderwijseenheid aanbod verbintenis` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Opleiding aanbod verbintenis` | geen tegenhanger gevonden | [`Plaatsing`](https://mora.mbodigitaal.nl/index.php/Id-871a4ac0-e5e2-242d-7204-976fdc5cd613) (verbijzondering) | nog niet onderzocht | MORA kent de plaatsing als de deelname van een student aan een opleiding, en de inschrijving als de overeenkomst met rechten en plichten. OKx legt de verbintenis vast op een concreet opleidingaanbod; de overeenkomst blijft bij het studentinformatiesysteem. |
| `Opleidingsprogramma aanbod verbintenis` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Planningsgroep` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Toetsgelegenheid verbintenis` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Examenonderdeel weging` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Formatieve resultaat structuur` | geen tegenhanger gevonden | [`Formatieve resultaat structuur`](https://mora.mbodigitaal.nl/index.php/Id-a5f45830-ae81-5110-df27-b47e642a54a3) | nog niet onderzocht |  |
| `Persoonlijke ontwikkeling` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Summatief Afrondingscriterium` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |
| `Summatieve resultaat structuur` | geen tegenhanger gevonden | [`Summatieve resultaat structuur`](https://mora.mbodigitaal.nl/index.php/Id-a3020bda-2b3d-d3ac-ea08-a5be84de56cc) | nog niet onderzocht |  |
| `Toetsonderdeel weging` | geen tegenhanger gevonden | geen tegenhanger gevonden | nog niet onderzocht |  |

### 2.10 Objecten uit de kaders zonder OKx-objecttype

De omgekeerde dekking: objecten uit MORA en KOI die bij het zoeken naar tegenhangers zijn opgehaald (37 van de 81 MORA-informatieobjecten en alle 14 KOI-begrippen) en die in de lijst niet als tegenhanger voorkomen. De overige MORA-objecten zijn nog niet beoordeeld en staan hier niet. Voor de vertaling van een eigen doelarchitectuur naar OKx zegt dit waar OKx niets over uitwisselt.

| Kader | Object | Definitie |
|---|---|---|
| MORA | [`Certificaat`](https://mora.mbodigitaal.nl/index.php/Id-4b956a9f-0487-7d1f-d915-5c887b43d41f) | Een mbo-certificaat bevat een deel van de kwalificatie-eisen van een mbo-opleiding. Dit kan gaan om keuzedelen of beroepsgerichte onderdelen. De minister van OCW stelt met een regeling vast aan welke onderdelen van een mbo-opleiding een mbo-certificaat wordt verbonden. Een door de student behaald mbo-certificaat wordt geregistreerd in het diplomaregister van DUO |
| MORA | [`Diploma`](https://mora.mbodigitaal.nl/index.php/Id-39568458-7a8e-36ed-9ec1-971592a7e099) | Waardedocument dat de student behaalt nadat aan alle eisen is voldaan die beschreven zijn in de kwalificatie |
| MORA | [`Generiek examenonderdeel`](https://mora.mbodigitaal.nl/index.php/Id-da9eca0c-230d-ff88-be08-fa6224c28f48) | De examenonderdelen uit het kwalificatiedossier die binnen het basisdeel vallen. Het basisdeel bevat de generieke onderdelen Nederlandse taal, rekenen, loopbaan en burgerschap en Engels (uitsluitend voor niveau 4) |
| MORA | [`Onderwijs aanbieder`](https://mora.mbodigitaal.nl/index.php/Id-64f8ba53-233e-46fe-6581-1b8148927876) | Een organisatie die door een bevoegd gezag is ingesteld voor het verzorgen van onderwijs |
| MORA | [`Onderwijsplan`](https://mora.mbodigitaal.nl/index.php/Id-8e2d0035-fb6e-8666-381b-d6d235b79b85) | Het onderwijsplan beschrijft per aangeboden opleiding het onderwijsprogramma inclusief de opleidingsonderdelen en standaard leerroute(s). Het onderwijsplan bevat daarnaast o.a. een globale beschrijving van de leeractiviteiten en leertaken en kan aanvullende informatie omvatten, zoals de doelen van de opleiding, de leerinhoud, toetsen, didactische principes en/of de wijze en het tijdstip waarop dit aangeboden wordt. In het onderwijsplan staat binnen welke omgeving (mbo-school, zelfstudie of beroepspraktijk) het onderwijs plaatsvindt. Hierbij houdt de school rekening met de praktische haalbaarheid en de doelgroep |
| MORA | [`Persoonlijke leerroute`](https://mora.mbodigitaal.nl/index.php/Id-24c6cb1f-773c-ce02-b525-053322772250) | Een planbaar geheel van opleidingsonderdelen dat is afgestemd op de leervraag van de student. De standaard leerroutes uit het onderwijsprogramma staan hier model voor. Afwijken van de standaard leerroute kan met begeleiding en binnen de keuzevrijheid die het onderwijsprogramma biedt |
| MORA | [`Opleidingsgroep`](https://mora.mbodigitaal.nl/index.php/Opleidingsgroep) | Een groep van bij elkaar behorende opleidingen. |
| ROSA-KOI | [`leerresultaat (koi)`](https://rosa.wikixl.nl/index.php/Id-943051f7f72246b0a3d3656c8e0b75cd) | Vastgelegde uitkomst van een door een onderwijsdeelnemer uitgevoerde leeractiviteit. |
| ROSA-KOI | [`onderwijsactiviteit (koi)`](https://rosa.wikixl.nl/index.php/Id-a5b4e50fc6eb4e7186d4b7e5ec62f3c7) | Het aanleren van kennis, vaardigheden en attitudes om vooraf vastgelegde doelen na te streven. |
| ROSA-KOI | [`onderwijslocatie (koi)`](https://rosa.wikixl.nl/index.php/Id-4255ee059f4448279eaeff1f151ebbd6) | Een plek waar onderwijs wordt gegeven. |
| ROSA-KOI | [`onderwijsmateriaal (koi)`](https://rosa.wikixl.nl/index.php/Id-d79862549a824a3ca72a7df50489bdee) | Content en (fysieke) benodigdheden bestemd voor gebruik binnen onderwijsactiviteiten. |
| ROSA-KOI | [`onderwijsondersteuning (koi)`](https://rosa.wikixl.nl/index.php/Id-223e100616a846aaac245ccc9023a328) | Alle activiteiten die nodig zijn om de deelname aan het onderwijs mogelijk te maken. |
| ROSA-KOI | [`onderwijsontwikkeling (koi)`](https://rosa.wikixl.nl/index.php/Id-13d010dc71ff492f86a1fa6ea9e46d7c) | Het samenstellen van onderwijsprogramma's, curricula en/of leerlijnen en het variëren en arrangeren in het beschikbare onderwijsaanbod en/of het ontwikkelen van onderwijsmateriaal gebruikmakend van beschikbare onderwijsmaterialen. |
| ROSA-KOI | [`onderwijsorganisatie (koi)`](https://rosa.wikixl.nl/index.php/Id-25e646d0ef8b4cc298d0976f745869b0) | Een organisatie die onderwijs aanbiedt en verzorgt en regelt dat aan de gestelde randvoorwaarden wordt voldaan. |


### 2.11 Verwante documenten

| Document | Verhouding |
|---|---|
| [Informatiemodel OKx](#3-conceptueel-informatiemodel) | De objecttypen en hun samenhang; deze lijst geeft er de definities bij |
| [Ankertabel kaderscenario leerroute 1](../Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#betrokken-informatie-bij-proces) | De families, de niveaus en de stadia |
| [`begrippen.json`](begrippen.json) | Deze lijst machineleesbaar; dit document wordt eruit gegenereerd |
| [`begrippen-extractie.json`](https://github.com/Npuls-OKx/meta/blob/636593d644e86a0e53d4663a8c36d88213da48a7/architecture/docs/specificatie/begrippen/begrippen-extractie.json) | Elke term tussen backquotes in de meta-repository en in dit repository, met vindplaatsen |
| [`referentiekaders.json`](referentiekaders.json) | De letterlijk overgenomen definities uit MORA en KOI, met bron-URL en ophaaldatum |
| [MORA-definitiemapping v0.4](https://github.com/Npuls-OKx/meta/tree/636593d644e86a0e53d4663a8c36d88213da48a7/architecture/docs/definitie_mapping_MORA_OEAPI_excel/) | Eerdere mapping van MORA-objecten op OEAPI, als werkblad; deze lijst vervangt hem niet en verwijst ernaar waar de keuzes verschillen |


<!-- pagina-einde -->

## 3 Conceptueel informatiemodel

### 3.1 Context

OKx maakt gestandaardiseerde koppelvlakken voor onderwijslogistiek. Die koppelvlakken wisselen informatie uit, en die informatie moet aan beide kanten hetzelfde betekenen.

### 3.2 Inleiding

Dit document zet het informatiemodel van OKx uiteen: welke objecttypen de keten van kwalificatiekader tot resultaat kent, hoe ze samenhangen, en welke begrippen die keten indelen. De plaat is de weergave, dit document geeft de conventies en de keuzes erachter.

### 3.3 Doel

Het uiteenzetten van de informatiearchitectuur van de belangrijkste informatieobjecten binnen het OKx-ecosysteem, als gedeelde grondslag voor de koppelvlakspecificaties. Na bekrachtiging is het model de gedeelde grondslag waaraan de datamodelschema's en de koppelvlakspecificatie zich houden.

### 3.4 Scope

De scope volgt de beschouwingsniveaus van het [Metamodel Informatie Modellering (MIM)](https://docs.geostandaarden.nl/mim/mim/).

| | Niveau | Waar het staat |
|---|---|---|
| Uitsnede | [1, model van begrippen](https://docs.geostandaarden.nl/mim/mim/#beschouwingsniveau-1-model-van-begrippen) | Het [begrippenkader](../Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#betrokken-informatie-bij-proces) en de [begrippenlijst](#2-begrippenlijst-okx). De plaat toont daarvan een uitsnede: de zeven begrippenfamilies als kolommen |
| Dit document | [2, conceptueel informatiemodel](https://docs.geostandaarden.nl/mim/mim/#beschouwingsniveau-2-conceptueel-informatiemodel) | De objecttypen en hun relaties, binnen een instelling: de plaat. Attribuutsoorten en multipliciteit horen ook bij dit niveau en staan er nog niet; de plaat draagt één cardinaliteit (`Minimaal 1`) en het begrippenkader de normatieve cardinaliteiten |
| Buiten scope | [3, logisch informatiemodel](https://docs.geostandaarden.nl/mim/mim/#beschouwingsniveau-3-logisch-informatie-of-gegevensmodel) | De entiteiten met hun velden en relaties per begrippenfamilie, in een eigen gegevensmodeldocument |
| Buiten scope | [4, technisch datamodel](https://docs.geostandaarden.nl/mim/mim/#beschouwingsniveau-4-fysiek-of-technisch-gegevens-of-datamodel) | De JSON Schema's en de endpoints in de koppelvlakspecificatie, in een eigen gegevensmodeldocument |

Verder buiten scope: applicatiecomponenten, techniekkeuzes en federatie tussen instellingen. Welke component welk objecttype bezit staat in [uitgangspunt U3](../Algemeen/uitgangspunten.md#u3-resource-eigenaarschap) van de koppelvlakspecificatie. Een conceptueel informatiemodel is volgens MIM onafhankelijk van standaarden voor gegevensuitwisseling; de verhouding tot de Open Education API (OEAPI) staat daarom in een [apart document](#310-informatiemodel-okx-naast-oeapi-v6).

![Informatiemodel OKx, versie 0.3.0 van 17 november 2026](img/informatiemodel.jpg)

### 3.5 Lezers en detailniveau

| | |
|---|---|
| **Voor wie** | Kerngroep techniek, implementerende partijen, informatiemanagers en enterprise-architecten van instellingen |
| **Detailniveau** | MIM-niveau 2: objecttypen en hun relaties, met de begrippenfamilies als indeling. Geen attributen en geen datatypes |

### 3.6 Begrippenfamilies

De kolommen op de plaat zijn de begrippenfamilies waarin OKx de keten indeelt. Ze zijn een uitsnede van het model van begrippen (MIM-niveau 1); de objecttypen binnen de kolommen zijn het conceptuele informatiemodel (niveau 2). Het volledige model van begrippen staat in het [begrippenkader](../Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#betrokken-informatie-bij-proces) en de [begrippenlijst](#2-begrippenlijst-okx); daar staat per begrip de definitie met bron.

Dit model volgt het begrippenkader op en wijzigt het op twee punten. De familie *beoogde leeruitkomst* heet hier `Onderwijskundig kader instelling`: de invulling door de instelling van de beoogde leeruitkomsten uit het kwalificatiekader. En `Resultaatstructuur` is een zevende familie, omdat de samenstelling en weging van resultaten een eigen objecttype vragen dat in geen van de zes families past.

| Begrip | Wat het is | Beantwoordt de vraag |
|---|---|---|
| Kwalificatiekader | Het geheel van landelijk vastgestelde eisen waaraan een opleiding moet voldoen, voor het middelbaar en het hoger onderwijs. Vastgesteld en beheerd buiten OKx | Wat is normatief geldig |
| Onderwijskundig kader instelling | De invulling door de instelling van de beoogde leeruitkomsten uit het kwalificatiekader | Wat moet de student kennen en kunnen |
| Onderwijsspecificatie | Het herbruikbare ontwerp van een onderwijsonderdeel, los van wanneer het draait en wie eraan meedoet | Wat wordt georganiseerd |
| Onderwijsaanbod | Een specificatie die is ingepland: een periode, een capaciteit en waar van toepassing concrete plek, docent en tijd | Wanneer, met hoeveel plekken, met wie |
| Onderwijsverbintenis | Een afspraak voor het gaan volgen, volgen en hebben gevolgd van onderwijs | Welke relatie heeft een student met dat aanbod |
| Onderwijsresultaat | Vastgelegde en geformaliseerde beoordeling op basis van een of meer leerresultaten | Wat is er behaald op een verbintenis |
| Resultaatstructuur | De samenstelling en weging waarmee losse resultaten optellen tot een uitspraak over de beoogde leeruitkomsten, en daarmee over een kwalificatie of certificaat | Hoe telt dat op tot bewijs voor een leeruitkomst |

Objecttypen buiten de kolommen raken de hele keten, en staan er vaak omdat zij twee families verbinden: `Persoon` met de rollen `Student` en `Medewerker`, `Plaatsingsgroep` en `Cohort`, het `Verzoek tot Aanbod / Intekening op specificatie` als brug van specificatie naar aanbod (`Input voor`, `Leidt tot`), de `Aanmelding` op dat aanbod, `Waarde document (diploma / certificaat)`, en aan de uitvoerende kant `Organisatie-eenheid`, `Expertise of functieprofiel` en `Onderwijslocatie vlekkenplan`. `Examenplan` en `OER` staan buiten scope.

### 3.7 Notatie

**Kleur.** Geel is het OKx-referentiekader. Het sluit aan op de mbo-referentiearchitectuur (MORA) en, via het lopende initiatief klus 53 (Alignment MORA en HORA, MBO Digitaal), op de referentiearchitectuur van het hoger onderwijs (HORA). Grijs staat als erkend begrip in het model maar valt buiten de scope van OKx: `Les specificatie`, `Leergelegenheid resultaat`, `Aanwezigheid`, het examenplan en de `OER` als document, en de onderwijskundige begrippen `Competenties / Skills`, `Kennis`, `Vaardigheid` en `Inzicht`. Blauw is OEAPI v6 en komt alleen voor op de [mapping](#310-informatiemodel-okx-naast-oeapi-v6).

**Relatiesoorten**, in ArchiMate-notatie.

| | Relatie | Betekenis in dit model |
|---|---|---|
| `──▷` | Specialisatie (specialization) | Een bijzonder geval van het algemenere type, met dezelfde informatiestructuur |
| `◇──` | Aggregatie (aggregation) | Het geheel bestaat uit deze delen; een deel kan ook zonder het geheel bestaan |
| `───` | Associatie (association) | Inhoudelijke samenhang zonder eigenaarschap of samenstelling |
| `╌╌>` | Toegang (access) | `Persoon` gebruikt of wijzigt dit objecttype: het verzoek, de aanmelding en de resultaten; `Student` het cohort. Aanbod en verbintenis bereikt een persoon via de aanmelding |

Waar de betekenis niet uit de twee objecttypen volgt, draagt de relatie een label. Op associaties staan `Wordt vertaald naar`, `voorwaarde op`, `Input voor`, `Leidt tot`, `Op basis van`, `middels`, `conform`, `kent`, `met`, `Worden gegroepeerd via`, `Groepeert Studenten op toepasbare`, `wordt uitgewerkt in`, `staat beschreven in` en de cardinaliteit `Minimaal 1`; op aggregaties `bestaat uit` en `bevat`; op de specialisatie van `Aanmelding` naar `Inschrijving` staat `wordt`. De labels staan op de plaat.

### 3.8 Ontwerpkeuzes

Elke keuze noemt zijn bron; staat er *voorstel*, dan is de keuze in dit model gemaakt en wacht hij op bekrachtiging.

1. **De leeruitkomst is de sleutel die specificaties en resultaatstructuur verbindt.** Zeven specificatietypen wijzen rechtstreeks naar leeruitkomsten, `Keuzedeel` en `Keuzedeelruimte` doen dat via specialisatie, en de summatieve resultaatstructuur wijst er ook naar. Een leeruitkomst kan subleeruitkomsten bevatten. Bron: [ADR 0026](../Referentiemateriaal/adr/0026-leeruitkomst-als-verbindende-sleutel.md).
2. **Het kwalificatiekader wordt vertaald naar leeruitkomsten, niet gespecialiseerd.** Kwalificatiedossier, kwalificatie, kerntaak en werkproces stellen vast wat normatief geldig is. Een leeruitkomst is de invulling door de instelling van wat het kwalificatiekader beoogt: wat een student moet kennen en kunnen, zo geformuleerd dat specificaties ernaar kunnen verwijzen en dat behaalde toets- en examenresultaten er het bewijs voor leveren. Een leeruitkomst is dus geen bijzonder geval van een werkproces; een instelling die geen eigen leeruitkomsten formuleert kan de vertaling een op een maken. De vertaling is veel-op-veel: een werkproces draagt bij aan meerdere leeruitkomsten en een leeruitkomst dekt meerdere werkprocessen; tussen leeruitkomst en specificatie geldt hetzelfde. Van elke leeruitkomst blijft herleidbaar aan welk deel van het kwalificatiekader zij bijdraagt, want het examenplan draagt die relatie verplicht. Hoeveel een leeruitkomst bijdraagt staat in de `Summatieve resultaat structuur`, die de wegingen al draagt (ontwerpkeuze 10); de vertaling zelf draagt geen weging. Bron: de afstemming van 13 november 2026 met een instelling. Voorstel.
3. **Een leeruitkomst is instellingseigen; uitwisseling tussen instellingen vraagt later standaardisatie.** Leeruitkomsten groeien vanuit de opleidingen binnen een instelling. Aanbod van verschillende instellingen is pas te vergelijken wanneer leeruitkomsten gestandaardiseerd zijn; OKx benoemt die standaardisatie als randvoorwaarde voor uitwisseling, en de herleidbaarheid naar het kwalificatiekader (ontwerpkeuze 2) is tot dan het gemeenschappelijke anker. De onderwijskundige vrijheid van de instelling zit in de leeruitkomsten en de specificaties waarmee zij die bereikt. Randvoorwaarde voor een latere fase; federatie valt buiten dit model.
4. **Het niveau waarop iets gespecificeerd wordt ligt niet vast.** Een `Onderwijseenheid specificatie` kan op kerntaakniveau liggen of op een ander niveau dat de instelling kiest. De koppeling loopt via de leeruitkomst, en daarom is het niveau geen eigenschap van de objecttypen. Voorstel.
5. **Een specificatie kan zelfstandig bestaan.** Specificaties onder de `Opleiding specificatie` kunnen onderdeel zijn van een bovenliggende specificatie, maar hoeven dat niet. Een `Opleidingsprogramma specificatie` zonder bovenliggende `Opleiding specificatie` is geldig. Voorstel.
6. **De student kiest uit specificaties, de voorwaarde staat in behaalde leeruitkomsten.** De `Student keuze regelset` wijst naar de specificatietypen waaruit gekozen kan worden. Een voorwaarde vooraf in die regelset wordt uitgedrukt in behaalde leeruitkomsten en niet in doorlopen specificaties: deelname aan Ruimtelijk inzicht vereist dat de leeruitkomst van Wiskunde 1 behaald is, ongeacht via welke specificatie. Bron: [R7 in de keuze-requirements](https://github.com/Npuls-OKx/meta/blob/636593d644e86a0e53d4663a8c36d88213da48a7/architecture/docs/specificatie/student-keuze/keuze-requirements.md) en [ADR 0026](../Referentiemateriaal/adr/0026-leeruitkomst-als-verbindende-sleutel.md).
7. **Resultaten hangen aan verbintenissen, niet rechtstreeks aan leeruitkomsten.** Een student toont een leeruitkomst aan door toetsen en examens af te ronden; die resultaten ontstaan op de verbintenis, via specificatie, aanbod en verbintenis. De summatieve resultaatstructuur wijst naar de leeruitkomsten en zegt welke resultaten samen het bewijs vormen, ook voor een leeruitkomstenregister, Edubadges of een eduwallet. Daarom heeft geen enkel resultaattype een eigen relatie met `Leeruitkomst`. Een resultaat ontstaat op elk niveau waarop een verbintenis bestaat: opleiding, opleidingsprogramma, onderwijseenheid, leergelegenheid, lesgelegenheid, toetsgelegenheid en examengelegenheid. `Leergelegenheid resultaat` en `Aanwezigheid` staan buiten scope van OKx; zij bestaan in het model omdat de keten ze kent. Voorstel; verfijnt [ADR 0022](../Referentiemateriaal/adr/0022-resultaatbegrippen-conform-rosa-koi.md), dat "behaald op leeruitkomsten" zegt zonder de weg via de structuur te noemen.
8. **De inhoud van een les valt buiten de uitwisseling, de les in het rooster niet.** `Les specificatie` blijft erbuiten: wat er in een les gebeurt is onderwijskundige vrijheid van de instelling. `Lesgelegenheid`, `Lesgelegenheid verbintenis` en `Lesgelegenheid resultaat` staan binnen scope, want de les in het rooster, de deelname eraan en het resultaat erop zijn logistiek en worden uitgewisseld. Voorstel.
9. **Een examenonderdeel is een specialisatie van een toetsonderdeel, en formatief of summatief is een kenmerk van het resultaat.** Toetsonderdeel en examenonderdeel delen dezelfde informatiestructuur; hun totstandkoming verschilt: een examenonderdeel stelt de examencommissie vast, een toetsonderdeel volgt instellingsbeleid. De specificatie draagt in haar definitie of zij formatief of summatief is, en `Formatief resultaat` en `Summatief resultaat` hangen onder het toets- respectievelijk examenresultaat. Er zijn dus geen twee takken door het model. De summatieve resultaatstructuur is samengesteld uit toetsonderdelen, zodat een instelling een formatief toetsonderdeel summatief kan laten meetellen; vanaf dat moment volgt het de examenketen. De term examenonderdeel komt uit het mbo; het hoger onderwijs gebruikt haar anders, en het model legt daarom het onderscheid in de totstandkoming vast en niet in het woord. Voorstel.
10. **OKx wisselt de summatieve resultaatstructuur uit, niet het examenplan.** De `Summatieve resultaat structuur` draagt de examenonderdelen met hun wegingen en het afrondingscriterium dat de zak-slaagregeling draagt. Zij is onderdeel van een examenplan en verwijst daarnaar; het examenplan zelf, het document dat de examencommissie vaststelt, valt buiten de uitwisseling, net als de `OER` (onderwijs- en examenregeling) die het examenplan bevat en de kwalificatie beschrijft. Bron: MORA onderscheidt OER, examenplan en summatieve resultaatstructuur op dezelfde manier.
11. **Een leeruitkomst is een geformuleerde competentie, en draagt als enige een niveau.** `Leeruitkomst` specialiseert `Competenties / Skills`: dezelfde informatiestructuur, uitgedrukt op het niveau waarop de instelling formuleert. De onderliggende begrippen kennis, vaardigheid en inzicht staan in het model en vallen buiten de uitwisseling. Het niveau is NLQF, met EQF als Europese equivalent: mbo 1 tot 4 en hoger onderwijs 5 tot 8 op dezelfde lat. Kerntaak en werkproces zijn een vindplaats in het mbo-dossier en geen niveau. Een vaardigheid eronder draagt geen niveau; de [metadateringsmethodologie van CompetentNL](https://publications.tno.nl/publication/34645225/UfmHs0kr/competentNL-2025-metadatering.pdf) stelt dat het gevraagde niveau per context verschilt. Het objecttype dat die lat draagt staat nog niet in het model; een objecttype dat die lat draagt is in voorbereiding. Voorstel.
12. **Keuzedeel en minor zijn bijzondere gevallen van een opleidingsprogramma, en een ruimte is de oningevulde variant ervan.** Een keuzedeelruimte is onderwijskundig vrijgemaakte ruimte van een bepaalde omvang waarin een student een keuzedeel kiest; een minorruimte doet hetzelfde voor het hoger onderwijs. `Keuzedeel specificatie`, `Keuzedeelruimte`, `Minor specificatie` en `Minor ruimte` specialiseren alle `Opleidingsprogramma specificatie`, en de minor loopt door over aanbod, verbintenis en resultaat. Het keuzedeel is landelijk vastgesteld en valt daarmee ook onder het kwalificatiekader: `Kwalificatie dossier`, `Kwalificatie` en `Keuzedeel` specialiseren alle `Kwalificatiestructuur SBB`, het objecttype dat vastlegt wat S-BB landelijk vaststelt. Het landelijke `Keuzedeel` staat daarmee in het kwalificatiekader en draagt de K-code; wat de instelling daarvan maakt is `Keuzedeel specificatie` in de kolom onderwijsspecificatie.
13. **Intekenen, aanmelden en inschrijven zijn drie stappen.** Het `Verzoek tot Aanbod / Intekening op specificatie` is een verzoek om aanbod te maken voor een specificatie. Het heeft specificaties als input en leidt tot aanbod; aanmelden gebeurt daarna op dat aanbod en inschrijven is de verbintenis. De `Aanmelding` gaat `Op basis van` een aanbod, in elke fase waarin dat aanbod zich bevindt, loopt `middels` een verbintenis en `wordt` een `Inschrijving`: de overeenkomst tussen instelling en student, die bij het studentinformatiesysteem blijft. Bron: de afstemming van 14 september 2026 met een planner en een instelling; aanbod rijpt van intentie via grofmazig gepland naar geroosterd, en intekenen kan op de specificatie en op aanbod in elke fase. Of die fasering een toestand op het aanbod is of eigen objecttypen vraagt, is open.
14. **Student en medewerker zijn rollen van een persoon.** `Student` en `Medewerker` specialiseren `Persoon`; een persoon kan beide tegelijk zijn. Toegang tot de objecttypen loopt via `Persoon`. Voorstel.
15. **Een verbintenis loopt bij voorkeur via een groep.** `Plaatsingsgroep` maakt regulier onderwijs makkelijker te plannen en te roosteren en geldt voor elk verbintenistype. Twee groepen verfijnen haar: `Planningsgroep` en `Lesgroep`. Een planningsgroep is een opdeling van een plaatsingsgroep voor een roosterbaar moment, wanneer de plaatsingsgroep niet in een keer past binnen de capaciteit van ruimte, begeleiding of middelen; een plaatsingsgroep van vierentwintig studenten wordt voor een praktijklokaal met twaalf plekken twee planningsgroepen. Een lesgroep is een groep studenten die op hetzelfde moment leergelegenheden volgen; zij hoeven daarvoor niet dezelfde onderwijsspecificatie te volgen. De lesgroep groepeert verbintenissen op een leergelegenheid en is op zichzelf geen sleutel: zij wijst een student altijd aan samen met de onderwijsspecificatie die hij volgt. Het model sluit individuele verbintenissen niet uit. Voorstel.
16. **Een specificatie draagt de wettelijke geldigheid, geen planning.** Een specificatie is los van wanneer het onderwijs draait, maar niet los van de tijd: het kwalificatiekader waarop zij is ontworpen bepaalt vanaf wanneer zij geldt, tot wanneer erop gediplomeerd of gecertificeerd mag worden en wanneer het aanbieden stopt, bijvoorbeeld omdat het crebo erachter verjaart. Die geldigheid ligt vast op de specificatie; wanneer een aanbod daadwerkelijk draait staat op het aanbod. Daartussen staat de `Nominale Leerroute`. Een nominale leerroute is de ordening in de tijd van de onderdelen van een onderwijsspecificatiestructuur, voor een bepaalde opleiding, leerroute (BOL/BBL) en een bepaald instroommoment. Zij staat model voor een `Opleidingsprogramma specificatie` en geeft per onderdeel het beoogde moment, zodat de specificatie zelf herbruikbaar blijft over cohorten heen. Een opleiding kan meer dan een nominale leerroute dragen, bijvoorbeeld een voor BOL en een voor BBL; het planningssysteem gebruikt haar om de benodigde capaciteit te bepalen. Voorstel.
17. **Het cohort hangt aan de inschrijving en bepaalt welke resultaatstructuur van toepassing is.** `Cohort` groepeert studenten die onder dezelfde onderwijs- en examenregeling vallen (MORA). Het hangt aan de `Inschrijving` en niet aan `Student`, want een persoon kan in meer dan een opleiding zitten en daarmee in meer dan een cohort: het cohort is een eigenschap van de deelname. Het cohort groepeert studenten op de `Summatieve resultaat structuur` die op hen van toepassing is en wordt uitgewerkt in de `OER`. Daarmee bepaalt het ook wie samen onderwijs kan volgen, want wie onder een andere structuur valt moet andere dingen doen. Voorstel.
18. **Waar onderwijs plaatsvindt en wie het uitvoert zijn eigen objecttypen.** `Onderwijsvorm` legt per leeronderdeel vast hoe het onderwijs gegeven wordt; daaruit volgt `Onderwijslocatie type`, het soort ruimte dat die vorm vraagt. `Onderwijslocatie` hangt aan het aanbod, want pas bij het plannen ligt de plek vast. `Organisatie-eenheid` voert de onderwijsspecificatie uit. Of zij als keuzebepalende factor in een keuzeregelset mogen staan, en op welk moment in het planproces de locatie vastligt, is open. Voorstel.

### 3.9 Verwante documenten

| Document | Verhouding |
|---|---|
| [Mapping naar OEAPI v6](#310-informatiemodel-okx-naast-oeapi-v6) | Dezelfde objecttypen met de Open Education API ernaast |
| [Begrippenlijst OKx](#2-begrippenlijst-okx) | Geeft per begrip de definitie, de bron en de mapping naar MORA en het Kernmodel Onderwijsinformatie |
| [Begrippenkader](../Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#betrokken-informatie-bij-proces) | Werkt de begrippen, hun subtypen en de normatieve cardinaliteiten verder uit |
| Logisch gegevensmodel | Werkt deze objecttypen uit tot entiteiten met velden, op MIM-niveau 3; in uitwerking |
| [Koppelvlakspecificaties](../Koppelvlakspecificaties/README.md) | Welke koppelvlakdienst welk objecttype over welk endpoint uitwisselt |
| [`informatiemodel.json`](informatiemodel.json) | Dit model machineleesbaar, gegenereerd uit het ArchiMate-model in de meta-repository |


<!-- pagina-einde -->

### 3.10 Informatiemodel OKx naast OEAPI v6

#### 3.10.1 Context

OKx sluit voor de technische uitwerking zoveel mogelijk aan op de Open Education API (OEAPI), versie 6. Dat kan alleen waar de standaard de begrippen van OKx ook kan dragen.

#### 3.10.2 Inleiding

Dit document legt het [informatiemodel](#3-conceptueel-informatiemodel) naast OEAPI v6 en laat zien waar de standaard het model dekt, waar hij te grof dekt, en waar hij niet dekt.

#### 3.10.3 Doel

Per objecttype vaststellen of de standaard volstaat, aangepast moet worden, of bewust niet gevolgd wordt. De uitkomst bepaalt welke signaleringen richting de standaard gaan.

#### 3.10.4 Scope

De objecttypen van het informatiemodel, [MIM-niveau 2](https://docs.geostandaarden.nl/mim/mim/#beschouwingsniveau-2-conceptueel-informatiemodel), naast de objecten van OEAPI v6. OEAPI is een standaard voor gegevensuitwisseling: het logische model ervan is [niveau 3](https://docs.geostandaarden.nl/mim/mim/#beschouwingsniveau-3-logisch-informatie-of-gegevensmodel), de JSON-vorm en de endpoints zijn [niveau 4](https://docs.geostandaarden.nl/mim/mim/#beschouwingsniveau-4-fysiek-of-technisch-gegevens-of-datamodel). Dit document is de brug tussen niveau 2 en die twee. Attributen, datatypes en multipliciteit vallen hier buiten; die horen bij het logisch gegevensmodel en de schema's, in een eigen gegevensmodeldocument.

![Informatiemodel OKx naast de mapping op OEAPI v6, versie 0.3.0 van 17 november 2026](img/informatiemodel-oeapi-mapping.jpg)

#### 3.10.5 Notatie

De blauwe objecten zijn OEAPI v6 en staan als data-object in het model. Van de OKx-objecttypen zijn er 63 bedrijfsobject en 3 bedrijfsactor: `Persoon`, `Student` en `Medewerker`. Draagt één OEAPI-object meerdere OKx-objecttypen, dan staat het op de plaat bij elk van die objecttypen apart. De relatie is realisatie: het data-object is de vorm waarin een OKx-objecttype wordt uitgewisseld. Realisatie overbrugt lagen en komt daarom alleen hier voor. `Persoon` naar `Person` is de uitzondering, en dat volgt uit die typering: realisatie loopt naar een bedrijfsobject, niet naar een bedrijfsactor, dus daar is de relatie een associatie (association).

#### 3.10.6 Dekking door OEAPI v6

**Een OEAPI-object draagt vaak meerdere OKx-objecttypen.** `Programme` draagt vier specificatietypen, `ProgrammeOffering` drie aanbodtypen en `Result` zeven objecttypen binnen scope in de kolom Onderwijsresultaat (acht met `Lesgelegenheid resultaat`, dat buiten scope valt). De vijf andere objecttypen in die kolom hebben geen equivalent: `Aanwezigheid`, en de vier objecttypen voor formatieve en summatieve resultaten en beoordelingen. Het onderscheid tussen die OKx-objecttypen ligt dan in een typeveld van OEAPI waar dat uitbreidbaar is (`programmeType` en `associationState` zijn uitbreidbare opsommingen met het voorvoegsel `x-`), en anders buiten de standaard, in het logisch gegevensmodel en de schema's van OKx. `Result` is in OEAPI geen eigen resource maar een deel van een association of een attempt; een resultaat wordt dus via de verbintenis ontsloten.

**Voor het kwalificatiekader is nog geen equivalent geïdentificeerd.** Kwalificatiedossier, kwalificatie, kerntaak en werkproces zijn in de OpenAPI-specificatie van OEAPI v6 niet als object gevonden; de vraag hoe OEAPI een kwalificatiekader draagt ligt bij de kerngroep techniek van OKx, het technisch overleg met instellingen en leveranciers. De leeruitkomst zelf heeft wel een equivalent: `LearningOutcome`, met eigen endpoints.

**De resultaatstructuur is nog niet op OEAPI gemapt.** OEAPI kent `weight` per resultaat, niet per specificatie; op het toetsonderdeel draagt het wel `passFrom` (cesuur), `resultValueType` (schaal), `attempts` en `parent` en `children` voor samengestelde toetsen, en op het resultaat `final` (vastgesteld door de examencommissie). Het afrondingscriterium over onderdelen heen bestaat er alleen als vrije tekst in `qualificationRequirements`. Wat ontbreekt is de weging per specificatie en de aggregatieregel; of de samenstelling van een summatieve structuur daarmee in OEAPI is uit te drukken is nog niet vastgesteld. OKx legt hem wel machineleesbaar vast, in [`result-structure.json`](schemas/result-structure.json).

##### 3.10.6.1 Mapping per objecttype

Uit `informatiemodel.json`: de 35 realisaties en de associatie van `Persoon` naar `Person` op de plaat. Het oordeel is voorlopig en telt alleen objecttypen binnen scope: *volstaat* waar een OEAPI-object precies één OKx-objecttype binnen scope draagt, *te grof* waar het er meer draagt. De leslaag staat op de plaat maar valt buiten de uitwisseling; die rijen tellen niet mee.

| OKx-objecttype | Begrippenfamilie | OEAPI-object | Voorlopig oordeel |
|---|---|---|---|
| `Examengelegenheid` | Onderwijsaanbod | `TestComponentOffering` | te grof: draagt 2 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Examengelegenheid resultaat` | Onderwijsresultaat | `Result` | te grof: draagt 8 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Examengelegenheid verbintenis` | Onderwijsverbintenis | `TestComponentOfferingAssociation` | te grof: draagt 2 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Examenonderdeelspecificatie` | Onderwijsspecificatie | `TestComponent` | te grof: draagt 2 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Keuzedeel aanbod` | Onderwijsaanbod | `ProgrammeOffering` | te grof: draagt 4 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Keuzedeel aanbod verbintenis` | Onderwijsverbintenis | `ProgrammeOfferingAssociation` | te grof: draagt 4 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Keuzedeel resultaat` | Onderwijsresultaat | `Result` | te grof: draagt 8 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Keuzedeel specificatie` | Onderwijsspecificatie | `Programme` | te grof: draagt 7 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Keuzedeelruimte` | Onderwijsspecificatie | `Programme` | te grof: draagt 7 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Leergelegenheid` | Onderwijsaanbod | `LearningComponentOffering` | te grof: draagt 2 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Leergelegenheid resultaat` | Onderwijsresultaat | `Result` | buiten scope: de leslaag valt buiten de uitwisseling |
| `Leergelegenheid verbintenis` | Onderwijsverbintenis | `LearningComponentOfferingAssociation` | te grof: draagt 2 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Leeronderdeel specificatie` | Onderwijsspecificatie | `LearningComponent` | volstaat |
| `Leeruitkomst` | Onderwijskundig kader instelling | `LearningOutcome` | volstaat |
| `Les specificatie` | Onderwijsspecificatie | `LearningComponent` | buiten scope: de leslaag valt buiten de uitwisseling |
| `Lesgelegenheid` | Onderwijsaanbod | `LearningComponentOffering` | te grof: draagt 2 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Lesgelegenheid resultaat` | Onderwijsresultaat | `Result` | te grof: draagt 8 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Lesgelegenheid verbintenis` | Onderwijsverbintenis | `LearningComponentOfferingAssociation` | te grof: draagt 2 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Lesgroep` | Onderwijsverbintenis | `Group` | te grof: draagt 3 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Minor aanbod` | Onderwijsaanbod | `ProgrammeOffering` | te grof: draagt 4 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Minor aanbod verbintenis` | Onderwijsverbintenis | `ProgrammeOfferingAssociation` | te grof: draagt 4 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Minor resultaat` | Onderwijsresultaat | `Result` | te grof: draagt 8 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Minor ruimte` | Onderwijsspecificatie | `Programme` | te grof: draagt 7 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Minor specificatie` | Onderwijsspecificatie | `Programme` | te grof: draagt 7 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Nominale Leerroute` | Onderwijsspecificatie | `Programme` | te grof: draagt 7 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Onderwijseenheid aanbod` | Onderwijsaanbod | `CourseOffering` | volstaat |
| `Onderwijseenheid aanbod verbintenis` | Onderwijsverbintenis | `CourseOfferingAssociation` | volstaat |
| `Onderwijseenheid resultaat` | Onderwijsresultaat | `Result` | te grof: draagt 8 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Onderwijseenheid specificatie` | Onderwijsspecificatie | `Course` | volstaat |
| `Onderwijslocatie` | Onderwijsaanbod | `Building` | volstaat |
| `Onderwijslocatie` | Onderwijsaanbod | `Room` | volstaat |
| `Onderwijslocatie type` | Onderwijsspecificatie | `roomType` | volstaat |
| `Opleiding aanbod` | Onderwijsaanbod | `ProgrammeOffering` | te grof: draagt 4 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Opleiding aanbod verbintenis` | Onderwijsverbintenis | `ProgrammeOfferingAssociation` | te grof: draagt 4 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Opleiding resultaat` | Onderwijsresultaat | `Result` | te grof: draagt 8 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Opleiding specificatie` | Onderwijsspecificatie | `Programme` | te grof: draagt 7 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Opleidingsprogramma aanbod` | Onderwijsaanbod | `ProgrammeOffering` | te grof: draagt 4 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Opleidingsprogramma aanbod verbintenis` | Onderwijsverbintenis | `ProgrammeOfferingAssociation` | te grof: draagt 4 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Opleidingsprogramma resultaat` | Onderwijsresultaat | `Result` | te grof: draagt 8 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Opleidingsprogramma specificatie` | Onderwijsspecificatie | `Programme` | te grof: draagt 7 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Persoon` | buiten de kolommen | `Person` | volstaat |
| `Plaatsingsgroep` | Onderwijsverbintenis | `Group` | te grof: draagt 3 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Planningsgroep` | Onderwijsverbintenis | `Group` | te grof: draagt 3 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Toetsgelegenheid` | Onderwijsaanbod | `TestComponentOffering` | te grof: draagt 2 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Toetsgelegenheid resultaat` | Onderwijsresultaat | `Result` | te grof: draagt 8 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Toetsgelegenheid verbintenis` | Onderwijsverbintenis | `TestComponentOfferingAssociation` | te grof: draagt 2 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |
| `Toetsonderdeel specificatie` | Onderwijsspecificatie | `TestComponent` | te grof: draagt 2 OKx-objecttypen binnen scope, het onderscheid ligt buiten de standaard |

##### 3.10.6.2 OKx-objecttypen zonder OEAPI-equivalent

Voor deze 24 objecttypen binnen scope is nog geen equivalent in OEAPI v6 geïdentificeerd. Per groep staat waarom, en wat het besluit vraagt: een signalering richting de standaard, of een bewuste afwijking.

| Groep | Objecttypen | Waarom geen equivalent | Besluit |
|---|---|---|---|
| Kwalificatiekader | `Kwalificatie dossier`, `Kwalificatie`, `Kerntaak`, `Werkproces` | Nationale kaderstelling is in OEAPI geen object; de vraag hoe OEAPI een kwalificatiekader draagt ligt bij de kerngroep techniek van OKx, het technisch overleg met instellingen en leveranciers | open |
| Resultaatstructuur | `Summatieve resultaat structuur`, `Formatieve resultaat structuur`, `Examenonderdeel weging`, `Toetsonderdeel weging`, `Summatief Afrondingscriterium` | OEAPI kent `weight` per resultaat en het afrondingscriterium alleen als vrije tekst; OKx legt de structuur vast in [`result-structure.json`](schemas/result-structure.json) | open |
| Onderwijsresultaat | `Summatief resultaat`, `Formatief resultaat`, `Summatieve beoordeling`, `Formatieve beoordeling` | `Result` in OEAPI hangt aan een association of attempt en heeft `final`, `pass`, `score` en `assessor` als velden; het onderscheid formatief of summatief en de beoordeling als eigen object kent OEAPI niet | open |
| Rollen | `Student`, `Medewerker` | OEAPI kent ze niet als object maar als `affiliations` op `Person` | open: rol als attribuut van `Person` volstaat mogelijk |
| Aanwezigheid | `Aanwezigheid` | OEAPI kent aanwezigheid alleen als attribuut op een association, niet als eigen object | open |
| Keuze en verzoek | `Student keuze regelset`, `Verzoek tot Aanbod / Intekening op specificatie` | Geen object in OEAPI voor de regelset (OKx legt die vast in `rule-set.json`) en voor het verzoek om nieuw aanbod te maken | open |
| Aanmelding en inschrijving | `Aanmelding`, `Inschrijving` | OEAPI kent geen eigen object: een aanmelding is een association met `state` `pending` of `queued`, een inschrijving dezelfde association met `state` `associated`. De toestand van de association draagt wat op de plaat twee objecttypen zijn | open: mapping op de associationtoestand ligt voor de hand |
| Cohort | `Cohort / periode` | OEAPI kent `AcademicSession` (schooljaar, periode) als tijdvak; de groepering van studenten onder dezelfde onderwijs- en examenregeling is er niet als object | open |
| Overig | `Opleidingsaanbod van Instelling`, `Waarde document (diploma / certificaat)`, `Persoonlijke ontwikkeling` | Geen object in OEAPI gevonden | open |

##### 3.10.6.3 OEAPI-objecten zonder OKx-objecttype

De omgekeerde dekking: objecten die OEAPI v6 wel kent en die op de plaat geen objecttype hebben. Per object of het bewust buiten scope valt of nog niet is gemodelleerd.

| OEAPI-object | Wat het draagt | Stand op de plaat |
|---|---|---|
| `Organisation` | De onderwijsaanbieder en zijn organisatie-eenheden, met `parent` en `root` | Nog niet gemodelleerd; ook in het logisch gegevensmodel alleen als `ORGANISATIE_EENHEID` |
| `AcademicSession` | Schooljaar en periode, waar een offering aan hangt | Op de plaat is `Cohort / periode` het tijdvak dat studenten onder dezelfde regeling groepeert; nog niet gemapt |
| `Group` en `Membership` | Een groep met leden, rol en status | `Plaatsingsgroep` is op `Group` gemapt; het lidmaatschap als eigen object ontbreekt |
| `TestComponentOfferingAssociationAttempt` | Een poging op een toetsonderdeel, met `attempt`, `opportunity`, `attendance` en een eigen `result` | Nog niet gemodelleerd: de plaat kent geen poging of herkansing als objecttype |

#### 3.10.7 Verwante documenten

| Document | Verhouding |
|---|---|
| [Informatiemodel OKx](#3-conceptueel-informatiemodel) | Het model zelf, zonder de standaard ernaast |
| [Koppelvlakspecificaties](../Koppelvlakspecificaties/README.md) | Werken de mapping uit tot attribuutniveau |
| [`informatiemodel.json`](informatiemodel.json) | De mapping machineleesbaar, gegenereerd uit het ArchiMate-model in de meta-repository |


<!-- pagina-einde -->

## 4 Logisch gegevensmodel

Per begrippenfamilie de entiteiten, hun velden en hun onderlinge relaties, onafhankelijk van de techniek waarin ze worden uitgewisseld. Wat een diagram niet kan uitdrukken staat in [regels bij de schema's](#47-regels-bij-de-schemas); de technische vorm die hieruit volgt staat in de [schema's](schemas).

### 4.1 Onderwijsspecificatie

Alle specificaties zijn hetzelfde objecttype, gespecialiseerd via `specificatieType`. In het informatiemodel hieronder betekent `onderdeel_van` additief (de studielast telt op) en `variant_van` alternatief (een keuze tussen varianten, geen optelling). Elke entiteit draagt daarnaast `versie` (semver); dat is voor de leesbaarheid niet in elke box herhaald.

```mermaid
erDiagram
    OPLEIDINGSSPECIFICATIE ||--o{ OPLEIDINGSPROGRAMMASPECIFICATIE_LEERWEG : variant_van
    OPLEIDINGSPROGRAMMASPECIFICATIE_LEERWEG ||--o{ OPLEIDINGSPROGRAMMASPECIFICATIE_DOELGROEP : variant_van
    OPLEIDINGSPROGRAMMASPECIFICATIE_DOELGROEP ||--o{ ONDERWIJSEENHEIDSPECIFICATIE : onderdeel_van
    OPLEIDINGSPROGRAMMASPECIFICATIE_DOELGROEP ||--|| KEUZEDEELRUIMTESPECIFICATIE : bevat
    ONDERWIJSEENHEIDSPECIFICATIE ||--o{ LEERONDERDEELSPECIFICATIE : onderdeel_van
    KEUZEDEELRUIMTESPECIFICATIE }o--o{ REGELSET : regelsetVerwijzingen
    REGELSET }o--o{ KEUZEDEELPROGRAMMASPECIFICATIE : kiesbaar
    REGELSET }o--o{ LEERUITKOMST : "stelt deelname-voorwaarden in behaalde leeruitkomsten"
    KEUZEDEELPROGRAMMASPECIFICATIE ||--o{ ONDERWIJSEENHEIDSPECIFICATIE : onderdeel_van

    OPLEIDINGSSPECIFICATIE ||--o{ SPECIFICATIE_LEERUITKOMST : "verankert op"
    OPLEIDINGSPROGRAMMASPECIFICATIE_LEERWEG ||--o{ SPECIFICATIE_LEERUITKOMST : "verankert op"
    OPLEIDINGSPROGRAMMASPECIFICATIE_DOELGROEP ||--o{ SPECIFICATIE_LEERUITKOMST : "verankert op"
    ONDERWIJSEENHEIDSPECIFICATIE ||--o{ SPECIFICATIE_LEERUITKOMST : "verankert op"
    LEERONDERDEELSPECIFICATIE ||--o{ SPECIFICATIE_LEERUITKOMST : "verankert op"
    KEUZEDEELPROGRAMMASPECIFICATIE ||--o{ SPECIFICATIE_LEERUITKOMST : "verankert op"
    SPECIFICATIE_LEERUITKOMST }o--|| LEERUITKOMST : "verwijst naar"
    LEERUITKOMST ||--o{ LEERUITKOMST_KWALIFICATIEKADER : "draagt bij aan"
    LEERUITKOMST ||--o{ LEERUITKOMST : "aggregeert bottom-up en top-down"
    LEERUITKOMST {
        uuid id PK
        string versie "eigen lifecycle"
        string naam
        uuid bovenliggendLeeruitkomstId FK "recursief, orde van grootte per niveau"
        string waardedocument "diploma, certificaat, later microcredential"
        array indicatieveOmvang "SBU en/of EC naast elkaar ([ADR 0004](../Referentiemateriaal/adr/0004-leeruitkomsten-sbu-ec-logistieke-containergrootte.md))"
        string omschrijving "optioneel, per gebruiksprofiel"
        string resultaat "optioneel"
        array gedrag "optioneel"
        int nlqfNiveau
    }
    LEERUITKOMST_KWALIFICATIEKADER {
        uuid leeruitkomstId FK "sleutel naar leeruitkomst"
        object bron "standaard (nu sbb-kwalificatiekader, later bv. competentnl) + type + code"
    }
    SPECIFICATIE_LEERUITKOMST {
        uuid specificatieId FK "sleutel naar de specificatie"
        string specificatieVersie
        uuid leeruitkomstId FK "sleutel naar leeruitkomst"
    }
    OPLEIDINGSSPECIFICATIE {
        uuid id PK
        string specificatieType "opleidingsspecificatie"
        uuid bovenliggendSpecificatieId "null"
        string naam
        string curriculumtype
        string versie
        date geldigVanaf
        date geldigTot
        object studielast "waarde + SBU"
        array manifest "pins: id + version + relatie"
        string status
    }
    OPLEIDINGSPROGRAMMASPECIFICATIE_LEERWEG {
        uuid id PK
        string specificatieType "opleidingsprogrammaspecificatie"
        uuid bovenliggendSpecificatieId FK "opleiding"
        string programmaLaag "leerweg"
        string leerweg "BOL of BBL"
        string programmatype "diplomaprogramma"
        object studielast
    }
    OPLEIDINGSPROGRAMMASPECIFICATIE_DOELGROEP {
        uuid id PK
        string specificatieType "opleidingsprogrammaspecificatie"
        uuid bovenliggendSpecificatieId FK "leerweg-programma"
        string programmaLaag "doelgroep"
        string doelgroep "regulier, zijinstromer, hybride, organisatiespecifiek"
        string leerweg
        string curriculumtype
        object organisatie "optioneel, bv. Ziekenhuis 12"
        string cohort
        date startdatum
        date geldigVanaf
        date geldigTot
        object studielast
        array manifest "pins: id + version + relatie"
    }
    ONDERWIJSEENHEIDSPECIFICATIE {
        uuid id PK
        string specificatieType "onderwijseenheidspecificatie"
        uuid bovenliggendSpecificatieId FK "programma of keuzedeelprogramma"
        string naam
        object studielast
    }
    LEERONDERDEELSPECIFICATIE {
        uuid id PK
        string specificatieType "leeronderdeelspecificatie"
        uuid bovenliggendSpecificatieId FK "onderwijseenheid"
        string naam
        string tijdsverdeling "BOT of OOT"
        object studielast
    }
    KEUZEDEELRUIMTESPECIFICATIE {
        uuid id PK
        string specificatieType "keuzedeelruimtespecificatie"
        uuid bovenliggendSpecificatieId FK "doelgroep-programma"
        object studielast "keuzeruimte in SBU"
        array regelsetVerwijzingen FK "naar REGELSET"
    }
    KEUZEDEELPROGRAMMASPECIFICATIE {
        uuid id PK
        string specificatieType "opleidingsprogrammaspecificatie"
        uuid bovenliggendSpecificatieId "null, zelfstandig"
        string programmatype "keuzedeelprogramma"
        string keuzedeelKlasse "algemeen-verbredend of beroepsspecifiek-verdiepend"
        object studielast
    }
    REGELSET {
        uuid id PK
        string naam
        uuid vanToepassingOp FK "keuzedeelruimte"
        array regels "kiesbaar + voorwaardeVooraf in behaalde leeruitkomsten"
    }
```

Leeruitkomsten hangen aan twee kanten veel-op-veel, en daarom staat er aan elke kant een koppeltabel ([ontwerpkeuze 2 in het informatiemodel](#38-ontwerpkeuzes)):

| Koppeltabel | Wat zij koppelt | Waarom |
|---|---|---|
| `LEERUITKOMST_KWALIFICATIEKADER` | een leeruitkomst aan een kwalificatie, kerntaak, werkproces of keuzedeel | een werkproces draagt bij aan meerdere leeruitkomsten en een leeruitkomst dekt meerdere werkprocessen; per regel blijft herleidbaar aan welk deel van het kwalificatiekader een leeruitkomst bijdraagt, want het examenplan draagt die relatie verplicht |
| `SPECIFICATIE_LEERUITKOMST` | een specificatie in een bepaalde versie aan een leeruitkomst | een specificatie verankert op meerdere leeruitkomsten, en een leeruitkomst is via meerdere specificaties te bereiken |

Hoeveel een leeruitkomst bijdraagt staat in de summatieve resultaatstructuur, die de wegingen draagt; de koppeltabellen dragen alleen de relatie. Voorstel. De schema's volgen in een volgende versie: de payload draagt nu nog één `leeruitkomstId` per specificatie en één `bron` per leeruitkomst.

### 4.2 Onderwijsaanbod

```mermaid
erDiagram
    AANBODINSTANTIE ||--o{ AANBODINSTANTIE : bovenliggendAanbodId
    AANBODINSTANTIE }o--|| ONDERWIJSSPECIFICATIE : specificatieVerwijzing
    AANBODINSTANTIE }o--o| LOCATIE : locatieId
    AANBODINSTANTIE }o--o| ORGANISATIE_EENHEID : uitvoerendTeamId
    AANBODINSTANTIE ||--o{ GROEP : groepen
    LOCATIE ||--o{ LOCATIE : valtBinnenLocatieId
    ORGANISATIE_EENHEID ||--o{ ORGANISATIE_EENHEID : bovenliggendeEenheidId

    AANBODINSTANTIE {
        uuid id PK
        string aanbodType "opleidingsaanbod tot leergelegenheid"
        string versie "semver"
        uuid bovenliggendAanbodId FK "null op root"
        object specificatieVerwijzing "specificatieId + versie"
        string naam
        string status
        array knelpunten "code + omschrijving (par. 3.4)"
        string cohort
        object periode "start + eind"
        int minAantalStudenten
        int maxAantalStudenten
        uuid locatieId FK
        uuid uitvoerendTeamId FK
    }
    GROEP {
        uuid id PK
        string naam
        int capaciteit
    }
    LOCATIE {
        uuid id PK
        string locatieType "campus tot ruimte, virtueel"
        string naam
        uuid valtBinnenLocatieId FK "recursief"
        object adres
        object geolocatie "breedtegraad + lengtegraad"
        string verdieping
        string vleugel
        string url "bij virtueel"
        array codes "externe identificaties"
    }
    ORGANISATIE_EENHEID {
        uuid id PK
        string eenheidType "instelling, sector, onderwijsteam"
        string naam
        uuid bovenliggendeEenheidId FK "recursief"
        array professionalIds "alleen uuid's"
    }
    ONDERWIJSSPECIFICATIE {
        uuid id PK
        string versie "gepinde versie, het object zelf staat in de onderwijsspecificatie-payload"
    }
```

### 4.3 Resultaatstructuur en examenplan

```mermaid
erDiagram
    EXAMENPLANSPECIFICATIE ||--o{ RESULTAATEENHEIDSPECIFICATIE : onderdeel_van
    RESULTAATEENHEIDSPECIFICATIE ||--o{ TOETSONDERDEELSPECIFICATIE : onderdeel_van
    EXAMENPLANSPECIFICATIE }o--|| OPLEIDINGSPROGRAMMASPECIFICATIE : geldtVoor
    RESULTAATEENHEIDSPECIFICATIE }o--o{ REGELSET : regelsetVerwijzingen

    EXAMENPLANSPECIFICATIE {
        uuid id PK
        string specificatieType "examenplanspecificatie"
        uuid bovenliggendSpecificatieId "null"
        uuid geldtVoor FK "opleidingsprogrammaspecificatie"
        uuid leeruitkomstId FK "sleutel naar de leeruitkomst"
        object leeruitkomst "leesbaar: type=kwalificatie, code=27141"
        string aggregatie "allenVoldoende"
        object resultaatmodel "schaal, cesuur"
        string versie
        date geldigVanaf
        date geldigTot
        array manifest "pins: id + version + relatie"
        string status
    }
    RESULTAATEENHEIDSPECIFICATIE {
        uuid id PK
        string specificatieType "resultaateenheidspecificatie"
        uuid bovenliggendSpecificatieId FK "examenplanspecificatie"
        uuid leeruitkomstId FK "sleutel naar de leeruitkomst"
        object leeruitkomst "leesbaar: type=kerntaak"
        uuid beoordeelt FK "onderwijseenheid of keuzedeelruimte, optioneel"
        number weging "relatief binnen ouder"
        string aggregatie
        object resultaatmodel
        boolean verplicht
        array regelsetVerwijzingen FK "naar REGELSET"
        array manifest
    }
    TOETSONDERDEELSPECIFICATIE {
        uuid id PK
        string specificatieType "toetsonderdeelspecificatie"
        uuid bovenliggendSpecificatieId FK "resultaateenheidspecificatie"
        uuid leeruitkomstId FK "sleutel naar de leeruitkomst"
        object leeruitkomst "leesbaar: type=kerntaak of werkproces"
        string aard "summatief of formatief"
        string toetsvorm
        number weging
        object resultaatmodel
        boolean verplicht
    }
    REGELSET {
        uuid id PK
        string naam
        array regels "welke resultaten meetellen"
    }
    OPLEIDINGSPROGRAMMASPECIFICATIE {
        uuid id PK
        string versie "gepinde versie, het object zelf staat in de onderwijsspecificatie-payload"
    }
```

### 4.4 Specificatie en opleidingsaanbod

De begrippen uit het semantisch kader en hun relaties, in de context van dit proces. Links de wereld van OC (specificeren), rechts die van P (instantiëren); de koppelingen [Onderwijsspecificatie ophalen](../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/onderwijsspecificatie-ophalen.md) en [Opleidingsaanbod aanmaken](../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/opleidingsaanbod-aanmaken.md) verbinden ze via de verwijzing "instantieert".

```mermaid
erDiagram
    ONDERWIJSSPECIFICATIE ||--o{ ONDERWIJSSPECIFICATIE : "bestaat uit"
    ONDERWIJSSPECIFICATIE }o--o{ LEERUITKOMST : "verankert op"
    ONDERWIJSSPECIFICATIE }o--o{ REGELSET : "kent keuzeregels via"
    ONDERWIJSAANBOD }o--|| ONDERWIJSSPECIFICATIE : "instantieert (id en versie)"
    ONDERWIJSAANBOD ||--o{ ONDERWIJSAANBOD : "bestaat uit"
    ONDERWIJSAANBOD }o--o| LOCATIE : "vindt plaats op"
    ONDERWIJSAANBOD }o--o| ONDERWIJSTEAM : "wordt uitgevoerd door"
    ONDERWIJSAANBOD ||--o{ GROEP : "kent"
    ROOSTER }o--|| ONDERWIJSAANBOD : "plaatst in de tijd (context)"
```

### 4.5 Specificatie en resultaat

Conform het ROSA Kernmodel Onderwijsinformatie (KOI) en [ADR 0022](../Referentiemateriaal/adr/0022-resultaatbegrippen-conform-rosa-koi.md): een onderwijsresultaat wordt behaald op leeruitkomsten, en meerdere toetsonderdeelresultaten leiden gewogen tot dat onderwijsresultaat. De verbintenis hoort bij het aanbod (ankertabel, [ADR 0043](../Referentiemateriaal/adr/0043-verbintenis-hoort-bij-het-aanbod.md)), niet bij de specificatie, en staat daarom niet in dit kernmodel.

```mermaid
erDiagram
    ONDERWIJSSPECIFICATIE ||--o{ ONDERWIJSSPECIFICATIE : "bestaat uit"
    ONDERWIJSSPECIFICATIE }o--o{ LEERUITKOMST : "verankert op"
    NOMINAAL_EXAMENPLAN }o--|| ONDERWIJSSPECIFICATIE : "geldt voor"
    NOMINAAL_EXAMENPLAN ||--o{ TOETSONDERDEEL : "weegt"
    KEUZEDEEL ||--o| KEUZEDEEL_EXAMENPLANDEEL : "kent eigen"
    KEUZEDEEL_EXAMENPLANDEEL ||--o{ TOETSONDERDEEL : "weegt"
    TOETSONDERDEEL }o--o{ LEERUITKOMST : "toetst"
    INDIVIDUELE_STRUCTUUR }o--|| ONDERWIJSSPECIFICATIE : "is kopie van nominaal template"
    INDIVIDUELE_STRUCTUUR }o--o{ KEUZEDEEL : "ingevuld met (keuze via SKS)"
    INDIVIDUEEL_EXAMENPLAN ||--|| INDIVIDUELE_STRUCTUUR : "hoort bij"
    INDIVIDUEEL_EXAMENPLAN }o--|| NOMINAAL_EXAMENPLAN : "samengesteld uit"
    INDIVIDUEEL_EXAMENPLAN }o--o{ KEUZEDEEL_EXAMENPLANDEEL : "plus delen van gekozen keuzedelen"
    TOETSONDERDEELRESULTAAT }o--|| TOETSONDERDEEL : "resultaat op"
    ONDERWIJSRESULTAAT }o--o{ TOETSONDERDEELRESULTAAT : "gewogen samengesteld uit"
    ONDERWIJSRESULTAAT }o--o{ LEERUITKOMST : "dicht af"
    ONDERWIJSRESULTAAT }o--|| INDIVIDUEEL_EXAMENPLAN : "telt mee in"
```

### 4.6 Specificatie en leeromgeving

```mermaid
erDiagram
    ONDERWIJSSPECIFICATIE ||--o{ ONDERWIJSSPECIFICATIE : "bestaat uit"
    ONDERWIJSSPECIFICATIE }o--o{ LEERUITKOMST : "verankert op"
    LEEROMGEVING_INRICHTING }o--|| ONDERWIJSSPECIFICATIE : "is ingericht naar (id en versie)"
    LEERMIDDELKOPPELING }o--|| ONDERWIJSSPECIFICATIE : "hoort bij (id en versie)"
    LEERMIDDELKOPPELING ||--o{ LEERMIDDELGROEP : "bundelt"
    LEERMIDDELGROEP ||--o{ LEERMIDDEL : "bevat"
```


<!-- pagina-einde -->

### 4.7 Regels bij de schema's

Wat een JSON Schema niet kan uitdrukken, maar wel geldt. Zonder deze regels valideren twee implementaties allebei en werken ze toch niet samen.

**Twee soorten ouder-verwijzing.** `bovenliggendSpecificatieId` draagt zowel onderdeel-van (additief, een kerntaak onder een programma) als variant-van (alternatief, een doelgroep onder een leerweg). Welke van de twee geldt staat in het `manifest` van de ouder, in `relatie`.

**Aggregatie-invariant.** `studielast` telt bottom-up op binnen onderdeel-van: de som van de onderdelen is gelijk aan de ouder. Over varianten telt hij niet op; een leerweg en een doelgroep zijn alternatieven, geen optelling.

**Keuzedelen staan als root.** Een keuzedeelprogramma draagt geen ouder-verwijzing en is alleen bereikbaar via `regelsetVerwijzingen`. Wie de structuur aflegt via de ouder-verwijzing mist ze. Ze zijn herbruikbaar over opleidingen heen (N:M via de regelset).

**Regels staan buiten de specificatie.** `regelsetVerwijzingen` kan op elke specificatie staan, niet alleen op de keuzeruimte. De regelset draagt de kiesbaarheid en de voorwaarde vooraf, uitgedrukt in **behaalde leeruitkomsten** en niet in afgeronde specificaties. De interne structuur van een regelset valt buiten deze schema's.

**Rekenregels staan op de resultaateenheid.** `aggregatie` en `weging` horen op de `resultaateenheidspecificatie`, niet op het toetsonderdeel: de rekenregel staat op het niveau waar hij geldt. `aard: formatief` betekent weging 0 en telt niet mee voor het diploma.

**Knelpuntcodes.** De code benoemt welke categorie randvoorwaarde onvervulbaar bleek. De lijst is een aanzet; een genormeerde codelijst met foutmodel volgt.

| Code | Geschonden constraint | Voorbeeld |
|---|---|---|
| `capaciteitTekort` | Inzetbare uren van team of professionals | 4 groepen vragen 960 contacturen, 666 beschikbaar |
| `expertiseTekort` | Vereist expertiseprofiel ontbreekt | Geen docent met profiel farmaceutische zorg |
| `ruimteTekort` | Ruimtetype of ruimtecapaciteit ontoereikend | Geen praktijklokaal beschikbaar in de periode |
| `locatieConflict` | Zelfde ruimte gelijktijdig dubbel nodig | Twee opleidingen claimen lokaal 2.14 in dezelfde weken |
| `volgordeConflict` | Voorwaarde vooraf past niet in de periodes | Wiskunde 1 en Ruimtelijk inzicht passen niet na elkaar binnen het jaar |
| `regelConflict` | Keuzeregels (regelset) onvervulbaar | De regelset sluit alle kiesbare keuzedelen uit |
| `groepsgrootteConflict` | Minimum of maximum aantal studenten | Prognose blijft onder het minimum |
| `kalenderConflict` | Urennorm of lesweken passen niet | Vereiste begeleide uren passen niet in de beschikbare weken |

**Versionering.** Semver per specificatie: MAJOR is brekend binnen dezelfde identiteit (leeruitkomsten, structuur, studielast), MINOR is additief, PATCH is een correctie. Het `id` is stabiel; een fundamentele wijziging — een nieuw kwalificatiedossier, gewijzigde wettelijke eisen — is een **nieuwe specificatie met een nieuw id**, geen MAJOR-ophoging. Temporele geldigheid loopt via `geldigVanaf` en `geldigTot`, niet via het versienummer: zo kunnen meerdere versies gelijktijdig actief zijn, de oude voor lopende studenten en de nieuwe voor nieuwe instroom. Eén partij geeft versienummers uit, de onderwijscatalogus.

**Momentopname en manifest.** Een geleverde payload is een momentopname: elke specificatie staat erin met haar `versie`, en de versie van de bovenste specificatie is de release-versie daarvan. Het `manifest` maakt de pin expliciet ([manifest-item.json](schemas/manifest-item.json)). Een MAJOR-ophoging van een onderdeel propageert **niet** automatisch omhoog: dat gebeurt alleen als de afhankelijkheid breekt, dus wanneer leeruitkomsten, weging of het recht op een waardedocument veranderen. Anders is het enkel een nieuwe pin.

| Breekt onderdeel A de bovenliggende specificatie? | Bovenliggende specificatie | Manifest pint |
|---|---|---|
| Ja (leeruitkomst, weging of diploma-eligibility) | `2.1` naar `3.0` (MAJOR) | A `2.0` |
| Nee (interne herstructurering van A) | `2.1` naar `2.2` (MINOR) | A `2.0` |

**Deactiveren, niet verwijderen.** Zodra er aanbod, een verbintenis of een resultaat aan een specificatie hangt, is verwijderen geen optie: een lopende student moet herleidbaar blijven tot de versie waarop hij is ingeschreven. Daarvoor is de status `gedeactiveerd`.

**Wijzigingsklasse.** `changeClass` in [specification-changed.json](schemas/specification-changed.json) zegt wat de ontvanger moet doen.

| Waarde | Wat het betekent | Gevolg voor de ontvanger |
|---|---|---|
| `fundamenteel` | Nieuw kwalificatiedossier, gewijzigde wettelijke eisen, nieuwe onderwijsvisie | Nieuwe specificatie met een nieuw id; meestal alleen voor nieuwe instroom |
| `examenplan` | Aanpassing van de summatieve resultaatstructuur | Alleen na expliciete impactanalyse en besluit; de strengste regels, want het examenplan is een contractuele afspraak met de student |
| `onderdeel` | Update van een onderwijseenheid- of leeronderdeelspecificatie | Nieuwe versie van het onderdeel; de bovenliggende specificatie volgt alleen bij een brekende afhankelijkheid |
| `niet-brekend` | Actualisatie van lessen, materiaal of uitvoeringsvorm | PATCH of MINOR binnen dezelfde identiteit |
| `na-planning-of-roostering` | Wijziging nadat aanbod of rooster is gepubliceerd | Alleen bij uitzondering en na ketenafstemming |

**Locatie en organisatie.** Eén object `locatie` dekt elke korrelgrootte via `locatieType`, van campus tot ruimte en ook virtueel; `valtBinnenLocatieId` legt de ruimtelijke hiërarchie vast. Een locatie kan een adres en onafhankelijk daarvan een geopunt dragen. `organisatieEenheden` volgt hetzelfde recursiepatroon via `bovenliggendeEenheidId`; `professionalIds` draagt alleen uuid's, want inzet en beschikbaarheid leven in het plan-van-inzetsysteem.


<!-- pagina-einde -->

## 5 Technisch gegevensmodel

<!-- pagina-einde -->

### 5.1 address.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/address/alfa",
  "title": "Address",
  "DutchName": "Adres",
  "$comment": "Alfa en indicatief. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld.",
  "type": "object",
  "properties": {
    "street": { "type": "string", "DutchName": "straat" },
    "houseNumber": { "type": "string", "DutchName": "huisnummer" },
    "postcode": { "type": "string", "DutchName": "postcode" },
    "city": { "type": "string", "DutchName": "plaats" },
    "country": { "type": "string", "DutchName": "land" }
  }
}
```

### 5.2 application.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/application/alfa",
  "title": "Application",
  "DutchName": "Aanmelding",
  "$comment": "Alfa en indicatief. De voorziening voor centraal aanmelden levert dit bericht aan bij de kernregistratie; de verbintenissen die eruit ontstaan komen terug op de melding aanmelding-verwerkt.",
  "type": "object",
  "required": ["externalId", "submittedAt", "person", "offeringId", "offeringVersion"],
  "properties": {
    "id": {
      "type": "string",
      "format": "uuid",
      "DutchName": "aanmeldingId",
      "$comment": "Toegekend door de kernregistratie; afwezig bij aanlevering."
    },
    "externalId": {
      "type": "string",
      "DutchName": "externeAanmeldingId",
      "$comment": "De identificatie die de voorziening voor centraal aanmelden zelf voert."
    },
    "submittedAt": {
      "type": "string",
      "format": "date-time",
      "DutchName": "aangemeldOp"
    },
    "person": {
      "type": "object",
      "DutchName": "persoon",
      "required": ["identifier", "givenName", "familyName", "dateOfBirth"],
      "properties": {
        "identifier": {
          "type": "string",
          "DutchName": "persoonsidentificatie",
          "$comment": "Welke identificatie de voorziening en de instelling delen, staat open."
        },
        "givenName": { "type": "string", "DutchName": "voornaam" },
        "familyName": { "type": "string", "DutchName": "achternaam" },
        "dateOfBirth": { "type": "string", "format": "date", "DutchName": "geboortedatum" }
      }
    },
    "offeringId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "opleidingsprogrammaAanbodId"
    },
    "offeringVersion": {
      "type": "string",
      "DutchName": "opleidingsprogrammaAanbodVersie"
    },
    "state": {
      "type": "string",
      "DutchName": "toestand",
      "enum": ["aangemeld", "ingeschreven", "afgewezen", "ingetrokken"],
      "$comment": "Toegekend door de kernregistratie; aangemeld bij aanname."
    }
  }
}
```

### 5.3 arrangement-status.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/arrangement-status/alfa",
  "title": "Arrangement status",
  "DutchName": "Inrichtingsstatus",
  "$comment": "Alfa en indicatief. De inrichtingsstatus: de uitkomst waarmee een afnemer meldt of hij zijn inrichting op een specificatie of op een aanbod heeft kunnen maken. De vorm volgt processing-status.json; de specificatieverwijzing is verplicht en de aanbodverwijzing komt erbij waar de inrichting een aanbod betreft.",
  "type": "object",
  "required": [
    "status",
    "specificationReference"
  ],
  "properties": {
    "eventId": {
      "type": "string",
      "format": "uuid",
      "$comment": "U5 vraagt een stabiel id waarop de ontvanger een herhaalde aflevering herkent",
      "DutchName": "eventId"
    },
    "status": {
      "enum": [
        "ontvangen",
        "gestart",
        "afgekeurd",
        "ingericht",
        "nietIngericht",
        "verwerkt",
        "nietVerwerkt"
      ],
      "$comment": "ontvangen en gestart melden de aanname, afgekeurd een validatiefout op het bericht, ingericht en nietIngericht de uitkomst van het inrichten. De acceptatietoets bij een nieuwe versie voegt verwerkt en nietVerwerkt toe",
      "DutchName": "status"
    },
    "offeringReference": {
      "$ref": "./offering-reference.json",
      "$comment": "het aanbod waarover de melding gaat, wanneer de inrichting op een aanbod slaat. Verplicht stellen zou een inrichting op alleen de specificatie uitsluiten, zoals het leermanagementsysteem die meldt. processing-status.json draagt programmeOfferingId (opleidingsaanbodId) als losse sleutel en sleutelt op de specificatie",
      "DutchName": "aanbodVerwijzing"
    },
    "specificationReference": {
      "$ref": "./specification-reference.json",
      "$comment": "de specificatie-id en versie die de dienstpagina van de onderwijscatalogus in deze payload vraagt, en die processing-status.json verplicht",
      "DutchName": "specificatieVerwijzing"
    },
    "arrangementReference": {
      "type": "string",
      "format": "uuid",
      "$comment": "de referentie naar de inrichting bij de afnemer. De kernregistratie kent haar toe bij het inrichten",
      "DutchName": "inrichtingReferentie"
    },
    "reason": {
      "type": "string",
      "$comment": "de reden achter afgekeurd, nietIngericht en nietVerwerkt, in leesbare tekst voor de beheerder van de catalogus",
      "DutchName": "reden"
    }
  },
  "additionalProperties": false,
  "allOf": [
    {
      "$comment": "een uitkomst die inrichting meldt, draagt de referentie naar die inrichting",
      "if": {
        "properties": {
          "status": {
            "enum": [
              "ingericht",
              "verwerkt"
            ]
          }
        },
        "required": [
          "status"
        ]
      },
      "then": {
        "required": [
          "arrangementReference"
        ]
      }
    },
    {
      "$comment": "een uitkomst die afwijzing meldt, draagt de reden",
      "if": {
        "properties": {
          "status": {
            "enum": [
              "afgekeurd",
              "nietIngericht",
              "nietVerwerkt"
            ]
          }
        },
        "required": [
          "status"
        ]
      },
      "then": {
        "required": [
          "reason"
        ]
      }
    }
  ]
}
```

### 5.4 assessment-scale.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/assessment-scale/alfa",
  "title": "Assessment scale",
  "DutchName": "Beoordelingsschaal",
  "$comment": "Alfa en indicatief. Een overlay op result-structure.json die de schaal per examenonderdeel toevoegt. Zonder de schaal kan een studentvolgsysteem een resultaat niet lezen; de afnamevorm draagt result-structure.json al als assessmentForm. Dit schema beschrijft de plek waar de schaal hangt en laat de rest van de lading aan result-structure.json over. Een payload valideert tegen result-structure.json en tegen deze overlay.",
  "type": "object",
  "properties": {
    "educationSpecifications": {
      "type": "array",
      "DutchName": "onderwijsspecificaties",
      "items": {
        "type": "object",
        "properties": {
          "scale": {
            "type": "object",
            "DutchName": "schaal",
            "required": ["type"],
            "properties": {
              "type": {
                "type": "string",
                "DutchName": "schaalsoort",
                "enum": ["cijfer", "voldoendeOnvoldoende", "behaaldNietBehaald", "rubric"],
                "$comment": "De reeks is indicatief; welke waarden de sector voert, staat open."
              },
              "passingValue": {
                "type": "string",
                "DutchName": "voldoendegrens",
                "$comment": "Afwezig bij een schaal die geen grens kent, zoals rubric."
              },
              "minimum": { "type": "string", "DutchName": "ondergrens" },
              "maximum": { "type": "string", "DutchName": "bovengrens" }
            }
          }
        }
      }
    }
  }
}
```

### 5.5 bottleneck.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/bottleneck/alfa",
  "title": "Bottleneck",
  "DutchName": "Knelpunt",
  "$comment": "Alfa en indicatief. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld.",
  "type": "object",
  "required": [
    "code",
    "description"
  ],
  "properties": {
    "code": {
      "type": "string",
      "DutchName": "code",
      "enum": [
        "capaciteitTekort",
        "expertiseTekort",
        "ruimteTekort",
        "locatieConflict",
        "volgordeConflict",
        "regelConflict",
        "groepsgrootteConflict",
        "kalenderConflict"
      ]
    },
    "description": {
      "type": "string",
      "DutchName": "omschrijving"
    },
    "involvedSpecificationIds": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "DutchName": "betrokkenSpecificatieIds"
    }
  }
}
```

### 5.6 code.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/code/alfa",
  "title": "Code",
  "DutchName": "Code",
  "$comment": "Alfa en indicatief. Externe identificatie, bijvoorbeeld een vestigingscode. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld.",
  "type": "object",
  "properties": {
    "codeType": { "type": "string", "DutchName": "codeType" },
    "code": { "type": "string", "DutchName": "code" }
  }
}
```

### 5.7 education-design.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/education-design/alfa",
  "title": "Education design",
  "DutchName": "Onderwijsontwerp",
  "$comment": "Alfa en indicatief. Een overlay op education-specification.json en result-structure.json: het voegt de uitvoeringskenmerken van het onderwijsontwerp toe aan de specificatieobjecten die die twee schema's al dragen, en laat hun overige velden onaangeroerd. Beide dragen hun specificaties in dezelfde array educationSpecifications, dus dekt de overlay de specificatiekant en de toetskant. Een payload valideert tegen het dragende schema en tegen deze overlay.",
  "type": "object",
  "properties": {
    "educationSpecifications": {
      "type": "array",
      "items": { "$ref": "#/$defs/designedSpecification" },
      "$comment": "dezelfde array die education-specification.json en result-structure.json dragen",
      "DutchName": "onderwijsspecificaties"
    },
    "roomTypes": {
      "type": "array",
      "items": { "$ref": "./room-type.json" },
      "$comment": "de ruimteprofielen die de specificaties in hun veld roomType aanwijzen",
      "DutchName": "onderwijslocatieTypen"
    },
    "expertiseProfiles": {
      "type": "array",
      "items": { "$ref": "./expertise-profile.json" },
      "$comment": "naast ruleSets en learningOutcomes een eigen platte array, volgens uitgangspunt U7",
      "DutchName": "expertiseprofielen"
    },
    "learningResourceGroups": {
      "type": "array",
      "items": { "$ref": "./learning-resource-group.json" },
      "$comment": "de leermiddelen bij een leeronderdeel en het toetsinstrument bij een examenonderdeel",
      "DutchName": "leermiddelgroepen"
    }
  },
  "$defs": {
    "designedSpecification": {
      "title": "Designed specification",
      "DutchName": "Specificatie met onderwijsontwerp",
      "$comment": "De ontwerpvelden op een onderwijseenheidspecificatie, een leeronderdeelspecificatie of een toetsonderdeelspecificatie. Het dragende schema houdt de overige velden, dus is hier alleen id verplicht. Elk ontwerpveld is optioneel: een specificatie zonder ontwerp blijft geldig, zoals de specificatie die ter vaststelling wordt aangeleverd.",
      "type": "object",
      "required": ["id"],
      "properties": {
        "id": { "type": "string", "format": "uuid", "DutchName": "id" },
        "educationForm": {
          "type": "string",
          "$comment": "open lijst: simulatie, theorie, praktijk, beroepspraktijkvorming, zelfstudie. Objecttype Onderwijsvorm, dat de leeronderdeelspecificatie beschrijft",
          "DutchName": "onderwijsvorm"
        },
        "roomType": {
          "type": "string",
          "$comment": "de code van een profiel in roomTypes; OEAPI draagt deze sleutel op Course, en het informatiemodel voert Onderwijslocatie type onder dezelfde naam",
          "DutchName": "onderwijslocatieType"
        },
        "expertiseProfileIds": {
          "type": "array",
          "items": { "type": "string", "format": "uuid" },
          "$comment": "verwijst naar expertiseProfiles",
          "DutchName": "expertiseprofielIds"
        },
        "learningResourceGroupIds": {
          "type": "array",
          "items": { "type": "string", "format": "uuid" },
          "$comment": "verwijst naar learningResourceGroups met doel onderwijs",
          "DutchName": "leermiddelgroepIds"
        },
        "timeDistributions": {
          "type": "array",
          "items": { "$ref": "#/$defs/timeDistributionShare" },
          "$comment": "de verdeling van de studielast over de tijdsoorten, naast het enkelvoudige timeDistribution in education-specification.json. De som sluit op studyLoad van dezelfde specificatie",
          "DutchName": "tijdsverdelingen"
        },
        "assessmentInstrumentId": {
          "type": "string",
          "format": "uuid",
          "$comment": "verwijst naar een groep in learningResourceGroups met doel toetsing; op de conceptplaat is Toetsinstrument een Collectie van Leermiddelgroepen",
          "DutchName": "toetsinstrumentId"
        },
        "assessmentDuration": {
          "$ref": "#/$defs/duration",
          "$comment": "de afnameduur bij een toetsonderdeelspecificatie, beeld F1-10: praktijkbeoordeling aan de balie, 45 minuten",
          "DutchName": "toetsduur"
        }
      }
    },
    "timeDistributionShare": {
      "title": "Time distribution share",
      "DutchName": "Aandeel per tijdsoort",
      "$comment": "Objecttype Studiebelasting en begeleide onderwijstijd indicatie van de conceptplaat Onderwijsontwerp, beeld F1-06 en F1-13: BOT 50 / OOT 50 SBU.",
      "type": "object",
      "required": ["timeDistribution", "volume"],
      "properties": {
        "timeDistribution": {
          "type": "string",
          "$comment": "dezelfde open lijst als timeDistribution in education-specification.json: BOT (begeleide onderwijstijd), OOT (overige onderwijstijd), BPV",
          "DutchName": "tijdsverdeling"
        },
        "volume": {
          "$ref": "./volume.json",
          "DutchName": "omvang"
        }
      }
    },
    "duration": {
      "title": "Duration",
      "DutchName": "Duur",
      "type": "object",
      "required": ["value", "unit"],
      "properties": {
        "value": { "type": "number", "DutchName": "waarde" },
        "unit": { "enum": ["minuten", "uren"], "DutchName": "eenheid" }
      }
    }
  }
}
```

### 5.8 education-offering-delta.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/education-offering-delta/alfa",
  "title": "Education offering delta",
  "DutchName": "Onderwijsaanbod-delta",
  "$comment": "Alfa en indicatief. JSON Patch (RFC 6902) tussen twee versies van een aanbodstructuur, de deltavorm die U11 naast de volledige structuur vraagt. RFC 6902 is de normatieve definitie van de operatievorm; dit schema legt vast dat de respons daaraan voldoet. De vorm volgt education-specification-delta.json.",
  "type": "array",
  "items": {
    "type": "object",
    "required": ["op", "path"],
    "properties": {
      "op": { "enum": ["add", "remove", "replace", "move", "copy", "test"], "DutchName": "op" },
      "path": { "type": "string", "DutchName": "path" },
      "from": { "type": "string", "DutchName": "from" },
      "value": { "DutchName": "value" }
    }
  }
}
```

### 5.9 education-offering.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/education-offering/alfa",
  "title": "Education offering",
  "DutchName": "Onderwijsaanbod",
  "$comment": "Alfa en indicatief. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld.",
  "type": "object",
  "required": ["offeringInstances"],
  "properties": {
    "offeringInstances": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["id", "offeringType", "version", "parentOfferingId", "specificationReference", "name", "status"],
        "properties": {
          "id": { "type": "string", "format": "uuid", "DutchName": "id" },
          "offeringType": { "enum": ["opleidingsaanbod", "opleidingsprogramma-aanbod", "onderwijseenheid-aanbod", "leergelegenheid"], "DutchName": "aanbodType" },
          "version": { "type": "string", "pattern": "^\\d+\\.\\d+\\.\\d+$", "DutchName": "versie" },
          "parentOfferingId": { "type": ["string", "null"], "format": "uuid", "DutchName": "bovenliggendAanbodId" },
          "specificationReference": { "$ref": "./specification-reference.json", "DutchName": "specificatieVerwijzing" },
          "name": { "type": "string", "DutchName": "naam" },
          "status": { "enum": ["inPlanning", "gepland", "nietRealiseerbaar", "geannuleerd"], "DutchName": "status" },
          "bottlenecks": {
            "type": "array",
            "items": { "$ref": "./bottleneck.json" },
            "DutchName": "knelpunten"
          },
          "cohort": { "type": "string", "DutchName": "cohort" },
          "period": { "$ref": "./period.json", "DutchName": "periode" },
          "minStudentCount": { "type": "integer", "DutchName": "minAantalStudenten" },
          "maxStudentCount": { "type": "integer", "DutchName": "maxAantalStudenten" },
          "locationId": { "type": "string", "format": "uuid", "DutchName": "locatieId" },
          "executingTeamId": { "type": "string", "format": "uuid", "DutchName": "uitvoerendTeamId" },
          "groups": {
            "type": "array",
            "items": { "$ref": "./group.json" },
            "DutchName": "groepen"
          }
        }
      },
      "DutchName": "aanbodInstanties"
    },
    "locations": {
      "type": "array",
      "items": { "$ref": "./location.json" },
      "DutchName": "locaties"
    },
    "organisationUnits": {
      "type": "array",
      "items": { "$ref": "./organisation-unit.json" },
      "DutchName": "organisatieEenheden"
    }
  }
}
```

### 5.10 education-specification-delta.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/education-specification-delta/alfa",
  "title": "Education specification delta",
  "DutchName": "Onderwijsspecificatie-delta",
  "$comment": "Alfa en indicatief. JSON Patch (RFC 6902) tussen twee versies van de onderwijsspecificatiestructuur; RFC 6902 is de normatieve definitie van de operatievorm, dit schema legt vast dat de respons daaraan voldoet.",
  "type": "array",
  "items": {
    "type": "object",
    "required": ["op", "path"],
    "properties": {
      "op": { "enum": ["add", "remove", "replace", "move", "copy", "test"], "DutchName": "op" },
      "path": { "type": "string", "DutchName": "path" },
      "from": { "type": "string", "DutchName": "from" },
      "value": { "DutchName": "value" }
    }
  }
}
```

### 5.11 education-specification.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/education-specification/alfa",
  "title": "Education specification",
  "DutchName": "Onderwijsspecificatie",
  "$comment": "Alfa en indicatief. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld.",
  "type": "object",
  "required": ["educationSpecifications"],
  "$comment_required": "Alleen onderwijsspecificaties is altijd aanwezig. Of leeruitkomsten en regelsets meekomen bepaalt het gebruiksprofiel van de koppeling; in de koppeling Onderwijsspecificatie ophalen laat het planningssysteem de leeruitkomsten liggen ([gebruiksprofielen](../gebruiksprofielen.md), [ADR 0026](../../Referentiemateriaal/adr/0026-leeruitkomst-als-verbindende-sleutel.md)).",
  "properties": {
    "learningOutcomes": {
      "type": "array",
      "items": { "$ref": "./learning-outcome.json" },
      "DutchName": "leeruitkomsten"
    },
    "educationSpecifications": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["id", "specificationType", "version", "parentSpecificationId", "name", "studyLoad"],
        "properties": {
          "id": { "type": "string", "format": "uuid", "DutchName": "id" },
          "specificationType": { "enum": ["opleidingsspecificatie", "opleidingsprogrammaspecificatie", "onderwijseenheidspecificatie", "leeronderdeelspecificatie", "keuzedeelruimtespecificatie", "toetsonderdeelspecificatie", "examenplanspecificatie", "resultaateenheidspecificatie"], "DutchName": "specificatieType" },
          "version": { "type": "string", "pattern": "^\\d+\\.\\d+\\.\\d+$", "DutchName": "versie" },
          "parentSpecificationId": { "type": ["string", "null"], "format": "uuid", "DutchName": "bovenliggendSpecificatieId" },
          "learningOutcomeId": { "type": "string", "format": "uuid", "DutchName": "leeruitkomstId" },
          "name": { "type": "string", "DutchName": "naam" },
          "description": { "type": "string", "DutchName": "omschrijving" },
          "status": { "enum": ["concept", "vastgesteld", "gepubliceerd", "gedeactiveerd", "vervallen", "gearchiveerd"], "DutchName": "status" },
          "studyLoad": { "$ref": "./volume.json", "DutchName": "studielast" },
          "curriculumType": { "enum": ["nominaal", "hybride", "flexibel"], "DutchName": "curriculumtype" },
          "programmeType": { "type": "string", "$comment": "open lijst: diplomaprogramma, keuzedeelprogramma, certificaatprogramma", "DutchName": "programmatype" },
          "programmeLayer": { "enum": ["leerweg", "doelgroep"], "DutchName": "programmaLaag" },
          "learningPathway": { "enum": ["BOL", "BBL"], "DutchName": "leerweg" },
          "targetGroup": { "type": "string", "$comment": "open lijst: regulier, zijinstromer, hybride, organisatiespecifiek", "DutchName": "doelgroep" },
          "electiveUnitClass": { "type": "string", "$comment": "open lijst: algemeen-verbredend, beroepsspecifiek-verdiepend", "DutchName": "keuzedeelKlasse" },
          "organisation": { "$ref": "./organisation-unit.json", "$comment": "de organisatie waarvoor deze variant geldt, bijvoorbeeld een leerbedrijf", "DutchName": "organisatie" },
          "cohort": { "type": "string", "DutchName": "cohort" },
          "startDate": { "type": "string", "format": "date", "DutchName": "startdatum" },
          "validFrom": { "type": "string", "format": "date", "DutchName": "geldigVanaf" },
          "validUntil": { "type": ["string", "null"], "format": "date", "DutchName": "geldigTot" },
          "timeDistribution": { "type": "string", "$comment": "open lijst: BOT (begeleide onderwijstijd), OOT (overige onderwijstijd), BPV", "DutchName": "tijdsverdeling" },
          "explanation": { "type": "string", "DutchName": "toelichting" },
          "ruleSetReferences": { "type": "array", "items": { "type": "string", "format": "uuid" }, "DutchName": "regelsetVerwijzingen" },
          "manifest": {
            "type": "array",
            "items": { "$ref": "./manifest-item.json" },
            "DutchName": "manifest"
          }
        }
      },
      "DutchName": "onderwijsspecificaties"
    },
    "ruleSets": {
      "type": "array",
      "items": { "$ref": "./rule-set.json" },
      "DutchName": "regelsets"
    }
  }
}
```

### 5.12 expertise-profile.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/expertise-profile/alfa",
  "title": "Expertise profile",
  "DutchName": "Expertise- of functieprofiel",
  "$comment": "Alfa en indicatief. Het profiel zegt welke expertise de uitvoering van een specificatie of een toets vraagt; de persoon zelf volgt bij het plannen. Objecttype Expertise of functieprofiel, dat Competenties / Skills aggregeert met Vaardigheid, Kennis en Inzicht eronder. De knelpuntcode expertiseTekort in bottleneck.json veronderstelt dit profiel.",
  "type": "object",
  "required": ["id", "name"],
  "properties": {
    "id": { "type": "string", "format": "uuid", "DutchName": "id" },
    "name": { "type": "string", "DutchName": "naam" },
    "role": {
      "type": "string",
      "$comment": "open lijst: docent, examinator, praktijkbegeleider",
      "DutchName": "rol"
    },
    "description": { "type": "string", "DutchName": "omschrijving" },
    "organisationUnitId": {
      "type": "string",
      "format": "uuid",
      "$comment": "de organisatie-eenheid die deze expertise nodig heeft; informatiemodel: Organisatie-eenheid heeft behoefte aan Expertise of functieprofiel. De eenheid zelf volgt organisation-unit.json",
      "DutchName": "organisatieEenheidId"
    },
    "competences": {
      "type": "array",
      "items": { "$ref": "#/$defs/competence" },
      "$comment": "objecttype Competenties / Skills, dat Vaardigheid, Kennis en Inzicht aggregeert",
      "DutchName": "competenties"
    }
  },
  "$defs": {
    "competence": {
      "title": "Competence",
      "DutchName": "Competentie",
      "$comment": "Een onderdeel van Competenties / Skills: een Vaardigheid, Kennis of Inzicht. Die drie dragen scope buiten in het informatiemodel, dus houdt een kader buiten OKx de betekenis en draagt het item de verwijzing daarheen.",
      "type": "object",
      "required": ["type", "name"],
      "properties": {
        "type": {
          "enum": ["vaardigheid", "kennis", "inzicht"],
          "$comment": "de drie objecttypen die Competenties / Skills aggregeert",
          "DutchName": "type"
        },
        "name": { "type": "string", "DutchName": "naam" },
        "framework": {
          "type": "string",
          "$comment": "open lijst: competentnl, isced-f. Dezelfde rol als standaard in source.json, die competentnl al als vervolgwaarde noemt",
          "DutchName": "kader"
        },
        "code": {
          "type": "string",
          "$comment": "de code binnen dat kader, bijvoorbeeld 0916 in ISCED-F",
          "DutchName": "code"
        },
        "level": {
          "type": "string",
          "$comment": "de laag binnen dat kader, bijvoorbeeld laag 2 in CompetentNL",
          "DutchName": "niveau"
        }
      }
    }
  }
}
```

### 5.13 geolocation.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/geolocation/alfa",
  "title": "Geolocation",
  "DutchName": "Geolocatie",
  "$comment": "Alfa en indicatief. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld.",
  "type": "object",
  "properties": {
    "latitude": { "type": "number", "DutchName": "breedtegraad" },
    "longitude": { "type": "number", "DutchName": "lengtegraad" }
  }
}
```

### 5.14 group.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/group/alfa",
  "title": "Group",
  "DutchName": "Groep",
  "$comment": "Alfa en indicatief. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld.",
  "type": "object",
  "required": ["id", "name"],
  "properties": {
    "id": { "type": "string", "format": "uuid", "DutchName": "id" },
    "name": { "type": "string", "DutchName": "naam" },
    "capacity": { "type": "integer", "DutchName": "capaciteit" }
  }
}
```

### 5.15 intake-finding.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/intake-finding/alfa",
  "title": "Intake finding",
  "DutchName": "Innamebevinding",
  "$comment": "Alfa en indicatief. Een bevinding zegt op welke grond de onderwijscatalogus een aanlevering afkeurt. De vorm volgt bottleneck.json; de codelijst volgt de invarianten uit regels.md.",
  "type": "object",
  "required": ["code", "description"],
  "properties": {
    "code": {
      "DutchName": "code",
      "enum": [
        "vormFout",
        "studielastTeltNietOp",
        "leeruitkomstOnbekend",
        "ouderOnbekend",
        "verwijzingOnbekend",
        "manifestMismatch",
        "versieConflict",
        "statusNietVastgesteld"
      ]
    },
    "description": { "type": "string", "DutchName": "omschrijving" },
    "location": {
      "type": "string",
      "DutchName": "locatie",
      "$comment": "JSON Pointer (RFC 6901) naar het element in de aangeleverde lading, bijvoorbeeld /educationSpecifications/3/studyLoad"
    },
    "involvedSpecificationIds": {
      "type": "array",
      "items": { "type": "string", "format": "uuid" },
      "DutchName": "betrokkenSpecificatieIds"
    },
    "expectedValue": { "type": "string", "DutchName": "verwachteWaarde" },
    "foundValue": { "type": "string", "DutchName": "aangetroffenWaarde" }
  }
}
```

### 5.16 intake-outcome.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/intake-outcome/alfa",
  "title": "Intake outcome",
  "DutchName": "Innameuitkomst",
  "$comment": "Alfa en indicatief. De toestand van een levering: als antwoord op de aanlevering (HTTP 202), als uitkomstmelding op verwerkingsuitkomst en als opvraag op /leveringen/{leveringId}. Dit is processing-status.json met twee sleutels erbij: een leveringsid voor de correlatie en de bevindingen als grond bij een afkeuring. Elk document dat tegen dit schema valideert en een specificatieverwijzing draagt, valideert ook tegen processing-status.json. Waar andere uitkomstmeldingen hun reden als leesbare tekst dragen, draagt de inname haar grond als bevinding met een code.",
  "type": "object",
  "required": ["deliveryId", "status"],
  "properties": {
    "deliveryId": {
      "type": "string",
      "format": "uuid",
      "$comment": "de onderwijscatalogus kent dit id toe bij aanname en houdt het stabiel over elke uitkomst van dezelfde levering",
      "DutchName": "leveringId"
    },
    "status": {
      "enum": ["ontvangen", "gestart", "afgekeurd", "gelukt", "nietGelukt"],
      "DutchName": "status"
    },
    "specificationReference": {
      "$ref": "./specification-reference.json",
      "$comment": "de identiteit en de versie die de onderwijscatalogus aan de opgenomen wortel toekent",
      "DutchName": "specificatieVerwijzing"
    },
    "findings": {
      "type": "array",
      "items": { "$ref": "./intake-finding.json" },
      "$comment": "gevuld bij afgekeurd en bij nietGelukt",
      "DutchName": "bevindingen"
    },
    "eventId": {
      "type": "string",
      "format": "uuid",
      "$comment": "stabiel per melding, waarop de ontvanger een herhaald bericht herkent",
      "DutchName": "eventId"
    }
  },
  "allOf": [
    {
      "$comment": "op gelukt staat de toegekende identiteit en versie in de uitkomst",
      "if": {
        "type": "object",
        "required": ["status"],
        "properties": { "status": { "const": "gelukt" } }
      },
      "then": { "required": ["specificationReference"] }
    },
    {
      "$comment": "een afkeuring draagt haar grond",
      "if": {
        "type": "object",
        "required": ["status"],
        "properties": { "status": { "enum": ["afgekeurd", "nietGelukt"] } }
      },
      "then": {
        "required": ["findings"],
        "properties": { "findings": { "minItems": 1 } }
      }
    }
  ]
}
```

### 5.17 intake-rejection.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/intake-rejection/alfa",
  "title": "Intake rejection",
  "DutchName": "Innameafkeuring",
  "$comment": "Alfa en indicatief. Het antwoordlichaam waarmee de onderwijscatalogus een aanlevering bij de poort houdt (HTTP 400, 404 of 409): er komt geen levering en de aanleverende partij herstelt de lading. Een afkeuring na aanname komt als innameuitkomst met status afgekeurd.",
  "type": "object",
  "required": ["findings"],
  "properties": {
    "findings": {
      "type": "array",
      "minItems": 1,
      "items": { "$ref": "./intake-finding.json" },
      "DutchName": "bevindingen"
    },
    "specificationReference": {
      "$ref": "./specification-reference.json",
      "$comment": "de wortel van de aangeleverde lading, zodra die te lezen is",
      "DutchName": "specificatieVerwijzing"
    }
  }
}
```

### 5.18 learning-outcome-designation.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/learning-outcome-designation/alfa",
  "title": "Learning outcome designation",
  "DutchName": "Leeruitkomst-aanduiding",
  "$comment": "Alfa en indicatief. Leesbare aanduiding naast de sleutel (leeruitkomstId); type en code komen uit het kwalificatiekader. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld.",
  "type": "object",
  "required": ["type", "code"],
  "properties": {
    "type": { "type": "string", "DutchName": "type" },
    "code": { "type": "string", "DutchName": "code" }
  }
}
```

### 5.19 learning-outcome.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/learning-outcome/alfa",
  "title": "Learning outcome",
  "DutchName": "Leeruitkomst",
  "$comment": "Alfa en indicatief. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld.",
  "type": "object",
  "required": ["id", "version", "name", "source", "parentLearningOutcomeId", "indicativeVolume"],
  "properties": {
    "id": { "type": "string", "format": "uuid", "DutchName": "id" },
    "version": { "type": "string", "pattern": "^\\d+\\.\\d+\\.\\d+$", "DutchName": "versie" },
    "name": { "type": "string", "DutchName": "naam" },
    "source": { "$ref": "./source.json", "DutchName": "bron" },
    "parentLearningOutcomeId": { "type": ["string", "null"], "format": "uuid", "DutchName": "bovenliggendLeeruitkomstId" },
    "indicativeVolume": {
      "type": "array",
      "items": { "$ref": "./volume.json" },
      "DutchName": "indicatieveOmvang"
    },
    "nlqfLevel": { "type": "integer", "minimum": 1, "maximum": 8, "DutchName": "nlqfNiveau" },
    "credentialDocument": { "type": "string", "$comment": "open lijst: diploma, mbo-certificaat, microcredential", "DutchName": "waardedocument" },
    "description": { "type": "string", "DutchName": "omschrijving" },
    "result": { "type": "string", "DutchName": "resultaat" },
    "behaviour": { "type": "array", "items": { "type": "string" }, "DutchName": "gedrag" }
  }
}
```

### 5.20 learning-resource-group.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/learning-resource-group/alfa",
  "title": "Learning resource group",
  "DutchName": "Leermiddelgroep",
  "$comment": "Alfa en indicatief. Dit schema draagt zowel de leermiddelen bij een leeronderdeel als het toetsinstrument bij een examenonderdeel: op de conceptplaat Onderwijsontwerp is Toetsinstrument een Collectie van Leermiddelgroepen, en een collectie aggregeert groepen via partOfLearningResourceGroupId. De kern volgt wat gebruiksprofielen.md voor de leermiddelkoppeling-payload verwacht: id, versie en per specificatie een specificatieverwijzing.",
  "type": "object",
  "required": ["id", "name"],
  "properties": {
    "id": { "type": "string", "format": "uuid", "DutchName": "id" },
    "version": {
      "type": "string",
      "pattern": "^\\d+\\.\\d+\\.\\d+$",
      "$comment": "eigen versie van de groep, zoals gebruiksprofielen.md die voor de leermiddelkoppeling-payload verwacht",
      "DutchName": "versie"
    },
    "name": { "type": "string", "DutchName": "naam" },
    "description": { "type": "string", "DutchName": "omschrijving" },
    "purpose": {
      "enum": ["onderwijs", "toetsing"],
      "$comment": "onderwijs bij een leeronderdeel (beeld F1-06), toetsing bij een examenonderdeel (beeld F1-10)",
      "DutchName": "doel"
    },
    "sourcing": {
      "enum": ["ingekocht", "geconstrueerd"],
      "$comment": "beeld F1-10: de examencommissie besluit inkopen of construeren",
      "DutchName": "herkomst"
    },
    "resources": {
      "type": "array",
      "items": { "type": "string" },
      "$comment": "de leermiddelen in deze groep, bijvoorbeeld apotheekbalie-opstelling, receptenlijnsysteem en oefenmedicatie",
      "DutchName": "leermiddelen"
    },
    "partOfLearningResourceGroupId": {
      "type": ["string", "null"],
      "format": "uuid",
      "$comment": "de collectie waarvan deze groep onderdeel is; dezelfde vorm als partOfLocationId in location.json",
      "DutchName": "valtBinnenLeermiddelgroepId"
    },
    "specificationReference": {
      "$ref": "./specification-reference.json",
      "$comment": "de specificatie waarvoor deze groep geldt, voor het geval de groep apart reist over de leermiddelkoppeling; binnen de onderwijsspecificatie-payload wijst de specificatie de groep aan met learningResourceGroupIds",
      "DutchName": "specificatieVerwijzing"
    }
  }
}
```

### 5.21 location.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/location/alfa",
  "title": "Location",
  "DutchName": "Locatie",
  "$comment": "Alfa en indicatief. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld.",
  "type": "object",
  "required": ["id", "locationType", "name"],
  "properties": {
    "id": { "type": "string", "format": "uuid", "DutchName": "id" },
    "locationType": { "enum": ["campus", "vestiging", "gebouw", "ruimte", "balie", "adres", "geopunt", "virtueel"], "DutchName": "locatieType" },
    "name": { "type": "string", "DutchName": "naam" },
    "partOfLocationId": { "type": ["string", "null"], "format": "uuid", "DutchName": "valtBinnenLocatieId" },
    "address": { "$ref": "./address.json", "DutchName": "adres" },
    "geolocation": { "$ref": "./geolocation.json", "DutchName": "geolocatie" },
    "floor": { "type": "string", "DutchName": "verdieping" },
    "wing": { "type": "string", "DutchName": "vleugel" },
    "url": { "type": "string", "DutchName": "url" },
    "codes": {
      "type": "array",
      "items": { "$ref": "./code.json" },
      "DutchName": "codes"
    }
  }
}
```

### 5.22 manifest-item.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/manifest-item/alfa",
  "title": "Manifest item",
  "DutchName": "Manifest-item",
  "$comment": "Alfa en indicatief. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld.",
  "type": "object",
  "required": ["specificationId", "version", "relation"],
  "properties": {
    "specificationId": { "type": "string", "format": "uuid", "DutchName": "specificatieId" },
    "version": { "type": "string", "DutchName": "versie" },
    "relation": { "enum": ["onderdeel", "variant", "referentie"], "DutchName": "relatie" }
  }
}
```

### 5.23 offering-association-changed.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/offering-association-changed/alfa",
  "title": "Offering association changed",
  "DutchName": "Verbintenistoestand gewijzigd",
  "$comment": "Alfa en indicatief. De kernregistratie meldt hiermee dat de toestand van een onderwijsverbintenis is verschoven. Dezelfde vorm als specification-status-changed.json, met de verbintenis als onderwerp: een dun bericht met de oude en de nieuwe toestand, waarna de afnemer de verbintenissen ophaalt die sinds dat moment veranderden. Een afnemer abonneert zich erop met de meldingssoort verbintenistoestand-gewijzigd in subscription.json.",
  "type": "object",
  "required": [
    "eventId",
    "associationId",
    "associationType",
    "studentId",
    "newState",
    "occurredAt"
  ],
  "properties": {
    "eventId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "eventId",
      "$comment": "De sleutel waarop een herhaalde delivery idempotent blijft. Uitgangspunt U5 vraagt een stabiel event-id voor herhaalbare verwerking."
    },
    "associationId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "verbintenisId",
      "$comment": "De verbintenis waarover deze melding gaat, het veld id uit offering-association.json. specification-status-changed.json noemt dezelfde plek objectId."
    },
    "associationType": {
      "enum": [
        "opleiding-aanbod-verbintenis",
        "opleidingsprogramma-aanbod-verbintenis",
        "onderwijseenheid-aanbod-verbintenis",
        "leergelegenheid-verbintenis",
        "lesgelegenheid-verbintenis"
      ],
      "DutchName": "verbintenisType",
      "$comment": "Dezelfde reeks die offering-association.json draagt, zodat een afnemer die alleen het programmaniveau volgt de melding kan wegfilteren zonder iets op te halen."
    },
    "studentId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "studentId",
      "$comment": "De student van wie de verbintenis verschoof."
    },
    "programmeOfferingId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "opleidingsprogrammaAanbodId",
      "$comment": "het opleidingsprogramma-aanbod waaronder de verbintenis valt, zodat de afnemer de opvolgende opvraag kan stellen zonder eerst te zoeken."
    },
    "oldState": {
      "type": "string",
      "enum": [
        "aangemeld",
        "ingeschreven",
        "afgewezen",
        "ingetrokken"
      ],
      "DutchName": "oudeToestand",
      "$comment": "leeg bij de eerste toestand die een verbintenis krijgt."
    },
    "newState": {
      "type": "string",
      "enum": [
        "aangemeld",
        "ingeschreven",
        "afgewezen",
        "ingetrokken"
      ],
      "DutchName": "nieuweToestand"
    },
    "occurredAt": {
      "type": "string",
      "format": "date-time",
      "DutchName": "gewijzigdOp"
    }
  },
  "additionalProperties": false
}
```

### 5.24 offering-association.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/offering-association/alfa",
  "title": "Offering association",
  "DutchName": "Aanbodverbintenis",
  "$comment": "Alfa en indicatief. De kernregistratie ontsluit hiermee de bekostigde verbintenissen van een student per niveau, zodat het studentkeuzesysteem weet wie er mag kiezen en de leeromgeving weet wie zij verwacht. De verbintenissen staan plat in een array met een verwijzing naar hun bovenliggende verbintenis en naar hun student (U7); het niveau staat in een veld in plaats van in een schema per niveau, omdat de dienst verbintenistoestand de toestand per niveau draagt en de velden over de niveaus gelijk zijn. De reeks op state is dezelfde als op application.json; wat de uitvoering na ingeschreven ervan maakt, staat open.",
  "type": "object",
  "required": [
    "programmeOfferingId",
    "programmeOfferingVersion",
    "students",
    "associations"
  ],
  "properties": {
    "programmeOfferingId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "opleidingsprogrammaAanbodId",
      "$comment": "Het opleidingsprogramma-aanbod waarop de opvraag is gesteld en waaronder deze verbintenissen vallen."
    },
    "programmeOfferingVersion": {
      "type": "string",
      "pattern": "^\\d+\\.\\d+\\.\\d+$",
      "DutchName": "opleidingsprogrammaAanbodVersie"
    },
    "students": {
      "type": "array",
      "minItems": 1,
      "DutchName": "studenten",
      "$comment": "de studenten waarnaar de verbintenissen verwijzen. Zij staan los van de verbintenissen, zodat een student met drie verbintenissen een keer in het bericht staat.",
      "items": {
        "type": "object",
        "required": [
          "id",
          "personIdentifier"
        ],
        "properties": {
          "id": {
            "type": "string",
            "format": "uuid",
            "DutchName": "studentId",
            "$comment": "De student zoals de kernregistratie hem voert. Hij ontstaat bij de inschrijving en niet bij de aanmelding."
          },
          "personIdentifier": {
            "type": "string",
            "DutchName": "persoonsidentificatie",
            "$comment": "dezelfde identificatie die de aanmelding in application.json draagt, waarmee twee partijen dezelfde persoon herkennen. Welke identificatie dat is, staat open."
          },
          "givenName": {
            "type": "string",
            "DutchName": "voornaam",
            "$comment": "optioneel, want een afnemer die de student aan de voordeur authenticeert heeft zijn naam al."
          },
          "familyName": {
            "type": "string",
            "DutchName": "achternaam",
            "$comment": "optioneel, op dezelfde grond als voornaam."
          }
        },
        "additionalProperties": false
      }
    },
    "associations": {
      "type": "array",
      "minItems": 1,
      "DutchName": "verbintenissen",
      "items": {
        "type": "object",
        "required": [
          "id",
          "associationType",
          "studentId",
          "offeringId",
          "state",
          "stateChangedAt"
        ],
        "properties": {
          "id": {
            "type": "string",
            "format": "uuid",
            "DutchName": "verbintenisId",
            "$comment": "de sleutel van de verbintenis, toegekend door de kernregistratie."
          },
          "associationType": {
            "enum": [
              "opleiding-aanbod-verbintenis",
              "opleidingsprogramma-aanbod-verbintenis",
              "onderwijseenheid-aanbod-verbintenis",
              "leergelegenheid-verbintenis",
              "lesgelegenheid-verbintenis"
            ],
            "DutchName": "verbintenisType",
            "$comment": "de vijf verbintenissoorten die het informatiemodel draagt. De soort zegt op welk niveau de verbintenis hangt en welk objecttype zij is. Elk component levert de soorten die het zelf houdt: de kernregistratie alleen de bekostigde, de opleiding, het opleidingsprogramma en een ingeschreven keuzedeel; het studentkeuzesysteem en het roostersysteem ook die op de gelegenheden."
          },
          "parentAssociationId": {
            "type": [
              "string",
              "null"
            ],
            "format": "uuid",
            "DutchName": "bovenliggendVerbintenisId",
            "$comment": "de verbintenis een niveau hoger, leeg op het niveau van de opleiding. Een kale bovenliggendId is context-gevoelig, daarom staat het type in de naam (U7)."
          },
          "studentId": {
            "type": "string",
            "format": "uuid",
            "DutchName": "studentId",
            "$comment": "De student van wie deze verbintenis is, uit de array students."
          },
          "offeringId": {
            "type": "string",
            "format": "uuid",
            "DutchName": "aanbodId",
            "$comment": "het aanbod waarop deze verbintenis staat, op het niveau dat associationType noemt."
          },
          "state": {
            "type": "string",
            "enum": [
              "aangemeld",
              "ingeschreven",
              "afgewezen",
              "ingetrokken"
            ],
            "DutchName": "toestand",
            "$comment": "dezelfde vier waarden die application.json draagt. Een afnemer legt alleen een keuze voor aan een student wiens verbintenis op ingeschreven staat."
          },
          "stateChangedAt": {
            "type": "string",
            "format": "date-time",
            "DutchName": "toestandGewijzigdOp",
            "$comment": "het moment waarop de toestand deze waarde kreeg. De query parameter gewijzigdSinds filtert hierop."
          },
          "placementGroupIds": {
            "type": "array",
            "items": {
              "type": "string",
              "format": "uuid"
            },
            "DutchName": "plaatsingsgroepIds",
            "$comment": "de groepen waarin de student op dit niveau is geplaatst. De groep zelf komt met placement-group.json, zodat deze verbintenis alleen de verwijzing draagt."
          }
        },
        "additionalProperties": false,
        "allOf": [
          {
            "$comment": "een verbintenis onder het niveau van de opleiding hangt onder een verbintenis een niveau hoger",
            "if": {
              "properties": {
                "associationType": {
                  "enum": [
                    "opleidingsprogramma-aanbod-verbintenis",
                    "onderwijseenheid-aanbod-verbintenis",
                    "leergelegenheid-verbintenis",
                    "lesgelegenheid-verbintenis"
                  ]
                }
              },
              "required": [
                "associationType"
              ]
            },
            "then": {
              "required": [
                "parentAssociationId"
              ]
            }
          }
        ]
      }
    }
  },
  "additionalProperties": false
}
```

### 5.25 offering-open-for-application.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/offering-open-for-application/alfa",
  "title": "Offering open for application",
  "DutchName": "Aanmeldbaar aanbod voor centraal aanmelden",
  "$comment": "Alfa en indicatief. De snede van education-offering.json waarmee een afnemer een opleiding aanmeldbaar toont en een aspirant-student een startmoment kiest: twee aanbodlagen, met het aanmeldvenster, de uiterste inschrijfdatum en de herkomst in het kwalificatiekader erbij. Voor een voorziening die meer instellingen dient komen de leerweg, de doelgroep en de aanbieder erbij. De sloten (additionalProperties false) drukken de snede uit: groups (groepen), bottlenecks (knelpunten) en de lagen eronder blijven bij de instelling. Welke lagen en statuswaarden per koppeling reizen staat in het gebruiksprofiel van die koppeling.",
  "type": "object",
  "required": ["offeringInstances"],
  "properties": {
    "offeringInstances": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "required": ["id", "offeringType", "version", "parentOfferingId", "specificationReference", "name", "status"],
        "properties": {
          "id": { "type": "string", "format": "uuid", "DutchName": "id" },
          "offeringType": {
            "enum": ["opleidingsaanbod", "opleidingsprogramma-aanbod"],
            "DutchName": "aanbodType",
            "$comment": "De opleidingslaag groepeert, de programmalaag draagt het startmoment waarop de aanmelding ontstaat. De lagen onderwijseenheid-aanbod en leergelegenheid uit education-offering.json blijven buiten deze snede."
          },
          "version": { "type": "string", "pattern": "^\\d+\\.\\d+\\.\\d+$", "DutchName": "versie" },
          "parentOfferingId": {
            "type": ["string", "null"],
            "format": "uuid",
            "DutchName": "bovenliggendAanbodId",
            "$comment": "De programmalaag hangt hiermee onder de opleidingslaag, zodat de startmomenten van een opleiding bij elkaar staan."
          },
          "specificationReference": { "$ref": "./specification-reference.json", "DutchName": "specificatieVerwijzing" },
          "name": { "type": "string", "DutchName": "naam" },
          "status": {
            "enum": ["aanmeldbaar", "geannuleerd"],
            "DutchName": "status",
            "$comment": "de waarde aanmeldbaar naast de vier waarden van status in education-offering.json. Deze snede draagt de twee waarden die de voorziening voor centraal aanmelden aangaan: aanmeldbaar zet het aanbod in de etalage, geannuleerd haalt het eruit."
          },
          "cohort": { "type": "string", "DutchName": "cohort" },
          "period": {
            "$ref": "./period.json",
            "DutchName": "periode",
            "$comment": "start draagt het startmoment dat de aspirant-student kiest, end de verwachte einddatum."
          },
          "applicationWindow": {
            "$ref": "./period.json",
            "DutchName": "aanmeldvenster",
            "$comment": "de termijn waarin aanmelden op dit startmoment openstaat, in de vorm van period.json."
          },
          "enrolmentDeadline": {
            "type": "string",
            "format": "date",
            "DutchName": "uitersteInschrijfdatum",
            "$comment": "de uiterste inschrijfdatum, die het conceptueel gegevensoverzicht van leerroute 1 op de opleidingslaag legt, naast de opleidingsspecificatie."
          },
          "learningPathway": {
            "enum": ["BOL", "BBL"],
            "DutchName": "leerweg",
            "$comment": "de leerweg, met de sleutel en de waarden die learningPathway in education-specification.json draagt op de programmalaag leerweg."
          },
          "targetGroup": {
            "type": "string",
            "DutchName": "doelgroep",
            "$comment": "open lijst met de sleutel die targetGroup in education-specification.json draagt op de programmalaag doelgroep: regulier, zijinstromer, hybride, organisatiespecifiek."
          },
          "source": {
            "type": "array",
            "items": { "$ref": "./source.json" },
            "DutchName": "bron",
            "$comment": "de herkomst in het kwalificatiekader, zodat het crebo-dossier en de kwalificatie meekomen zonder de leeruitkomstboom. source.json staat op learning-outcome.json als enkel object; op de aanbodinstantie is het een array."
          },
          "providerId": {
            "type": "string",
            "format": "uuid",
            "DutchName": "aanbiederId",
            "$comment": "de onderwijsaanbieder uit de definitie van Opleiding aanbod, op de opleidingslaag, op te lossen in organisationUnits."
          },
          "minStudentCount": { "type": "integer", "minimum": 0, "DutchName": "minAantalStudenten" },
          "maxStudentCount": {
            "type": "integer",
            "minimum": 0,
            "DutchName": "maxAantalStudenten",
            "$comment": "De capaciteit instroom die het conceptueel gegevensoverzicht van leerroute 1 op de opleidingslaag legt."
          },
          "locationId": { "type": "string", "format": "uuid", "DutchName": "locatieId", "$comment": "Op te lossen in locations." },
          "executingTeamId": { "type": "string", "format": "uuid", "DutchName": "uitvoerendTeamId", "$comment": "Op te lossen in organisationUnits." }
        },
        "additionalProperties": false,
        "allOf": [
          {
            "$comment": "Een aanmeldbaar startmoment draagt het venster waarin aanmelden openstaat.",
            "if": {
              "properties": { "offeringType": { "const": "opleidingsprogramma-aanbod" }, "status": { "const": "aanmeldbaar" } },
              "required": ["offeringType", "status"]
            },
            "then": { "required": ["applicationWindow", "period"] }
          }
        ]
      },
      "DutchName": "aanbodInstanties"
    },
    "locations": {
      "type": "array",
      "items": { "$ref": "./location.json" },
      "DutchName": "locaties",
      "$comment": "codes draagt de vestigingscode, de sleutel waarop een sectorale partij de locatie terugvindt."
    },
    "organisationUnits": {
      "type": "array",
      "items": { "$ref": "./organisation-unit.json" },
      "DutchName": "organisatieEenheden"
    }
  },
  "additionalProperties": false
}
```

### 5.26 offering-processing-status.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/offering-processing-status/alfa",
  "title": "Offering processing status",
  "DutchName": "Verwerkingsstatus van aanbod",
  "$comment": "Alfa en indicatief. De verwerkingsstatus met het aanbod als onderwerp. processing-status.json sleutelt op een specificatie en verplicht specificationReference; de statuswaarden blijven gelijk aan die van dat schema. arrangement-status.json meldt de inrichting en draagt daarom eigen waarden.",
  "type": "object",
  "required": ["status", "offeringReference"],
  "properties": {
    "status": {
      "enum": ["ontvangen", "gestart", "afgekeurd", "gelukt", "nietGelukt"],
      "DutchName": "status",
      "$comment": "De vijf waarden van status in processing-status.json. Ontvangen en gestart melden de aanname, afgekeurd een validatiefout op het bericht, gelukt en nietGelukt de uitkomst van het publiceren."
    },
    "offeringReference": {
      "$ref": "./offering-reference.json",
      "DutchName": "aanbodVerwijzing",
      "$comment": "het aanbod als onderwerp. processing-status.json draagt programmeOfferingId (opleidingsaanbodId) als losse sleutel naast specificationReference."
    },
    "publicationReference": {
      "type": "string",
      "format": "uuid",
      "DutchName": "publicatieVerwijzing",
      "$comment": "de publicatie bij de voorziening voor centraal aanmelden, waarvoor het informatiemodel nog een objecttype krijgt. Hoort bij de waarde gelukt."
    },
    "reason": {
      "type": "string",
      "DutchName": "reden",
      "$comment": "de reden achter afgekeurd en nietGelukt, in leesbare tekst voor de beheerder van de kernregistratie."
    },
    "eventId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "eventId",
      "$comment": "het stabiele id waarop de ontvanger een herhaalde aflevering herkent, dat U5 vraagt."
    }
  },
  "additionalProperties": false,
  "allOf": [
    {
      "$comment": "Een uitkomst die afwijzing meldt, draagt de reden.",
      "if": { "properties": { "status": { "enum": ["afgekeurd", "nietGelukt"] } }, "required": ["status"] },
      "then": { "required": ["reason"] }
    }
  ]
}
```

### 5.27 offering-reference.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/offering-reference/alfa",
  "title": "Offering reference",
  "DutchName": "Aanbod-referentie",
  "$comment": "Alfa en indicatief. Dezelfde vorm als specification-reference.json, met het aanbod als onderwerp. arrangement-status.json en offering-processing-status.json wijzen er beide naar.",
  "type": "object",
  "required": ["offeringId", "version"],
  "properties": {
    "offeringId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "aanbodId"
    },
    "version": {
      "type": "string",
      "pattern": "^\\d+\\.\\d+\\.\\d+$",
      "DutchName": "versie"
    }
  },
  "additionalProperties": false
}
```

### 5.28 offering-request.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/offering-request/alfa",
  "title": "Offering request",
  "DutchName": "Verzoek tot aanbod",
  "$comment": "Alfa en indicatief. Het verzoek tot aanbod, objecttype Verzoek tot Aanbod / Intekening op specificatie: de planopgave die de onderwijscatalogus bij het planningssysteem neerlegt, met een eigen identiteit zodat de catalogus haar aanvraag kan terugvinden. specification-reference.json verwijst naar de planbare specificatie, met het verzoek-id, het aangevraagde cohort, het aanvraagmoment en de verwachte instroom eromheen. Een document dat tegen dit schema valideert draagt dezelfde verwijzing als de melding dat een specificatie beschikbaar is, dus blijft die melding leesbaar voor een ontvanger die alleen specification-reference.json kent.",
  "type": "object",
  "required": ["requestId", "specificationReference", "cohort"],
  "properties": {
    "requestId": {
      "type": "string",
      "format": "uuid",
      "$comment": "de onderwijscatalogus kent dit id toe bij het verzoek en houdt het stabiel, zodat de verwerkingsstatus en het geplande aanbod naar dezelfde planopgave terugwijzen",
      "DutchName": "verzoekId"
    },
    "specificationReference": {
      "$ref": "./specification-reference.json",
      "$comment": "de planbare specificatie met haar versie, de lading die de melding specificatie-planbaar vandaag draagt",
      "DutchName": "specificatieVerwijzing"
    },
    "name": {
      "type": "string",
      "$comment": "de naam van de planopgave, beeld F2-02: Planopgave Apothekersassistent, cohort 2026",
      "DutchName": "naam"
    },
    "cohort": {
      "type": "string",
      "$comment": "het cohort waarvoor het aanbod wordt gevraagd; dezelfde sleutel draagt het cohort in education-specification.json en education-offering.json",
      "DutchName": "cohort"
    },
    "requestedAt": {
      "type": "string",
      "format": "date",
      "$comment": "het moment waarop de catalogus het verzoek aanbiedt, in de datumvorm die de andere schema's aanhouden",
      "DutchName": "aanvraagmoment"
    },
    "expectedIntake": {
      "type": "integer",
      "minimum": 0,
      "$comment": "de instroom die de catalogus verwacht, waartegen planning haar capaciteit zet in minStudentCount en maxStudentCount van education-offering.json",
      "DutchName": "verwachteInstroom"
    }
  },
  "additionalProperties": false
}
```

### 5.29 offering-status-changed.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/offering-status-changed/alfa",
  "title": "Offering status changed",
  "DutchName": "Aanbod-status-gewijzigd",
  "$comment": "Alfa en indicatief. De melding dat een onderwijsaanbod van status wisselt, bijvoorbeeld van gepland naar aanmeldbaar. De vorm volgt specification-status-changed.json, met het aanbod als onderwerp en de statuswaarden van education-offering.json. De melding draagt de aanleiding en laat de inhoud bij de bezitter (U4). Welke overgangen over een koppeling reizen staat in het gebruiksprofiel van die koppeling.",
  "type": "object",
  "required": ["offeringId", "version", "offeringType", "specificationReference", "oldStatus", "newStatus"],
  "properties": {
    "offeringId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "aanbodId",
      "$comment": "De sleutel id uit education-offering.json, met de naam die offering-reference.json draagt. specification-status-changed.json noemt dezelfde plek objectId."
    },
    "version": { "type": "string", "pattern": "^\\d+\\.\\d+\\.\\d+$", "DutchName": "versie" },
    "offeringType": {
      "enum": ["opleidingsaanbod", "opleidingsprogramma-aanbod", "onderwijseenheid-aanbod", "leergelegenheid"],
      "DutchName": "aanbodType",
      "$comment": "De vier lagen van offeringType in education-offering.json. Welke lagen een koppeling meldt staat in haar gebruiksprofiel."
    },
    "specificationReference": { "$ref": "./specification-reference.json", "DutchName": "specificatieVerwijzing" },
    "oldStatus": {
      "enum": ["inPlanning", "gepland", "nietRealiseerbaar", "geannuleerd", "aanmeldbaar"],
      "DutchName": "oudeStatus",
      "$comment": "de vier waarden van status in education-offering.json plus aanmeldbaar."
    },
    "newStatus": {
      "enum": ["inPlanning", "gepland", "nietRealiseerbaar", "geannuleerd", "aanmeldbaar"],
      "DutchName": "nieuweStatus",
      "$comment": "dezelfde lijst als oldStatus."
    },
    "cohort": {
      "type": "string",
      "DutchName": "cohort",
      "$comment": "Het cohort waarop de afnemer zijn opvraag filtert, zoals parameter cohort van GET /aanmeldbaar-aanbod."
    },
    "eventId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "eventId",
      "$comment": "het stabiele id waarop de ontvanger een herhaalde aflevering herkent, dat U5 vraagt."
    }
  }
}
```

### 5.30 organisation-unit.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/organisation-unit/alfa",
  "title": "Organisation unit",
  "DutchName": "OrganisatieEenheid",
  "$comment": "Alfa en indicatief. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld.",
  "type": "object",
  "required": ["id", "unitType", "name"],
  "properties": {
    "id": { "type": "string", "format": "uuid", "DutchName": "id" },
    "unitType": { "type": "string", "$comment": "open lijst: instelling, sector, college, afdeling, onderwijsteam", "DutchName": "eenheidType" },
    "name": { "type": "string", "DutchName": "naam" },
    "parentUnitId": { "type": ["string", "null"], "format": "uuid", "DutchName": "bovenliggendeEenheidId" },
    "professionalIds": { "type": "array", "items": { "type": "string", "format": "uuid" }, "DutchName": "professionalIds" }
  }
}
```

### 5.31 period.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/period/alfa",
  "title": "Period",
  "DutchName": "Periode",
  "$comment": "Alfa en indicatief. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld.",
  "type": "object",
  "properties": {
    "start": { "type": "string", "format": "date", "DutchName": "start" },
    "end": { "type": "string", "format": "date", "DutchName": "eind" }
  }
}
```

### 5.32 placement-group-changed.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/placement-group-changed/alfa",
  "title": "Placement group changed",
  "DutchName": "Plaatsingsgroep-gewijzigd",
  "$comment": "Alfa en indicatief. Dezelfde vorm als specification-status-changed.json, met de plaatsingsgroep als onderwerp: een dun bericht met de aanleiding en de nieuwe omvang, waarna de afnemer de groep met een opvraag ophaalt. Een afnemer abonneert zich erop met de meldingssoort plaatsingsgroep-gewijzigd in subscription.json.",
  "type": "object",
  "required": ["eventId", "placementGroupId", "change", "changedAt"],
  "properties": {
    "eventId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "eventId",
      "$comment": "De sleutel waarop een herhaalde delivery idempotent blijft. Uitgangspunt U5 vraagt een stabiel event-id voor herhaalbare verwerking."
    },
    "placementGroupId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "plaatsingsgroepId",
      "$comment": "De groep waarop de wijziging slaat, het veld id uit placement-group.json. specification-status-changed.json noemt dezelfde plek objectId."
    },
    "change": {
      "enum": ["studentToegevoegd", "studentVerwijderd", "groepOpgeheven"],
      "DutchName": "wijziging",
      "$comment": "Wat er aan de plaatsing veranderde. Bij groepOpgeheven vervalt de groep en blijft studentId leeg."
    },
    "studentId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "studentId",
      "$comment": "De student die in of uit de groep ging."
    },
    "changedAt": {
      "type": "string",
      "format": "date-time",
      "DutchName": "gewijzigdOp"
    },
    "memberCount": {
      "type": "integer",
      "minimum": 0,
      "DutchName": "aantalLeden",
      "$comment": "De omvang van de groep na deze wijziging, zodat een afnemer op de aantallen besluit zonder de groep op te halen."
    }
  },
  "additionalProperties": false
}
```

### 5.33 placement-group-collection.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/placement-group-collection/alfa",
  "title": "Placement group collection",
  "DutchName": "Plaatsingsgroepen van een aanbod",
  "$comment": "Alfa en indicatief. De verzameling die een opvraag op plaatsingsgroepen teruggeeft, met de groep zelf in de vorm van placement-group.json. De omhulling staat naast die welke education-offering.json met offeringInstances draagt. Het planningssysteem haalt hiermee in een opvraag alle groepen van een aanbod op.",
  "type": "object",
  "required": ["placementGroups"],
  "properties": {
    "placementGroups": {
      "type": "array",
      "minItems": 1,
      "DutchName": "plaatsingsgroepen",
      "items": {
        "$ref": "./placement-group.json"
      }
    }
  },
  "additionalProperties": false
}
```

### 5.34 placement-group.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/placement-group/alfa",
  "title": "Placement group",
  "DutchName": "Plaatsingsgroep",
  "$comment": "Alfa en indicatief. De kernregistratie ontsluit hiermee een plaatsingsgroep met de studenten die erin zijn geplaatst, elk met de verbintenis waarop zij is geplaatst. group.json draagt de groep binnen een aanbodinstantie, met id, name en capacity en zonder leden; dit schema zet de groep zelf aan de wortel en voegt de leden en de aanbodverwijzing toe. De capaciteit blijft erbuiten: die komt van de planningszijde zelf, en deze groep draagt de werkelijke plaatsing.",
  "type": "object",
  "required": ["id", "name", "offeringId", "offeringVersion", "members"],
  "properties": {
    "id": {
      "type": "string",
      "format": "uuid",
      "DutchName": "id",
      "$comment": "Dezelfde sleutel die group.json draagt."
    },
    "name": {
      "type": "string",
      "DutchName": "naam",
      "$comment": "Dezelfde sleutel die group.json draagt, bijvoorbeeld APO26-1A."
    },
    "offeringId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "aanbodId",
      "$comment": "De aanbodlaag waarop de groep is gevormd, bijvoorbeeld het opleidingsprogramma-aanbod Regulier BOL 2026. Het informatiemodel hangt Plaatsingsgroep aan Persoon en aan de verbintenislagen en niet aan een aanbodlaag; dat verschil staat open."
    },
    "offeringVersion": {
      "type": "string",
      "pattern": "^\\d+\\.\\d+\\.\\d+$",
      "DutchName": "aanbodVersie"
    },
    "memberCount": {
      "type": "integer",
      "minimum": 0,
      "DutchName": "aantalLeden",
      "$comment": "Het aantal studenten dat in deze groep is geplaatst, de maat waarop het planningssysteem zijn eigen groepen en lokalen schaalt."
    },
    "members": {
      "type": "array",
      "DutchName": "leden",
      "$comment": "De studenten die in de groep zijn geplaatst. Het informatiemodel legt die plaatsing vast als de relatie van Persoon naar Plaatsingsgroep (Worden gegroepeerd via), en Student is een Persoon.",
      "items": {
        "type": "object",
        "required": ["studentId"],
        "properties": {
          "studentId": {
            "type": "string",
            "format": "uuid",
            "DutchName": "studentId"
          },
          "associationId": {
            "type": "string",
            "format": "uuid",
            "DutchName": "verbintenisId",
            "$comment": "De verbintenis waarop de student is geplaatst, bijvoorbeeld de opleidingsprogramma-aanbodverbintenis. Het model hangt Plaatsingsgroep aan negen verbintenislagen."
          },
          "placedOn": {
            "type": "string",
            "format": "date",
            "DutchName": "geplaatstOp",
            "$comment": "De datum waarop de student in deze groep kwam. Eigenschap van de plaatsing zelf, waarvoor het model geen plek op een relatie draagt; dat staat open."
          }
        },
        "additionalProperties": false
      }
    }
  },
  "additionalProperties": false
}
```

### 5.35 processing-status.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/processing-status/alfa",
  "title": "Processing status",
  "DutchName": "Verwerkingsstatus",
  "$comment": "Alfa en indicatief. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld.",
  "type": "object",
  "required": ["status", "specificationReference"],
  "properties": {
    "status": { "enum": ["ontvangen", "gestart", "afgekeurd", "gelukt", "nietGelukt"], "DutchName": "status" },
    "programmeOfferingId": { "type": ["string", "null"], "format": "uuid", "DutchName": "opleidingsaanbodId" },
    "specificationReference": { "$ref": "./specification-reference.json", "DutchName": "specificatieVerwijzing" }
  }
}
```

### 5.36 result-model.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/result-model/alfa",
  "title": "Result model",
  "DutchName": "Resultaatmodel",
  "$comment": "Alfa en indicatief. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld.",
  "type": "object",
  "properties": {
    "scale": { "type": "string", "$comment": "open lijst: cijfer-1-10, voldoende-onvoldoende, punten", "DutchName": "schaal" },
    "passMark": { "type": "number", "DutchName": "cesuur" },
    "decimalPlaces": { "type": "integer", "DutchName": "decimalen" }
  }
}
```

### 5.37 result-structure.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/result-structure/alfa",
  "title": "Result structure and exam plan",
  "DutchName": "Resultaatstructuur en examenplan",
  "$comment": "Alfa en indicatief. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld.",
  "type": "object",
  "required": ["educationSpecifications"],
  "properties": {
    "educationSpecifications": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["id", "specificationType", "version", "parentSpecificationId", "name", "status", "resultModel"],
        "properties": {
          "id": { "type": "string", "format": "uuid", "DutchName": "id" },
          "specificationType": { "enum": ["examenplanspecificatie", "resultaateenheidspecificatie", "toetsonderdeelspecificatie"], "DutchName": "specificatieType" },
          "version": { "type": "string", "pattern": "^\\d+\\.\\d+\\.\\d+$", "DutchName": "versie" },
          "parentSpecificationId": { "type": ["string", "null"], "format": "uuid", "DutchName": "bovenliggendSpecificatieId" },
          "name": { "type": "string", "DutchName": "naam" },
          "description": { "type": "string", "DutchName": "omschrijving" },
          "status": { "type": "string", "DutchName": "status" },
          "validFrom": { "type": "string", "format": "date", "DutchName": "geldigVanaf" },
          "validUntil": { "type": ["string", "null"], "format": "date", "DutchName": "geldigTot" },
          "appliesTo": { "type": "string", "format": "uuid", "$comment": "de opleidingsprogrammaspecificatie waarvoor dit examenplan geldt", "DutchName": "geldtVoor" },
          "assesses": { "type": "string", "format": "uuid", "$comment": "de specificatie die deze resultaateenheid beoordeelt", "DutchName": "beoordeelt" },
          "learningOutcomeId": { "type": "string", "format": "uuid", "$comment": "verwijst naar de leeruitkomst in de onderwijsspecificatie-payload; dit is de sleutel waarop het onderwijsresultaat wordt behaald (ADR 0022)", "DutchName": "leeruitkomstId" },
          "learningOutcome": { "$ref": "./learning-outcome-designation.json", "DutchName": "leeruitkomst" },
          "nature": { "enum": ["summatief", "formatief"], "DutchName": "aard" },
          "assessmentForm": { "type": "string", "$comment": "open lijst: proeveVanBekwaamheid, kennistoets, praktijkopdracht, portfolio, criteriumgesprek", "DutchName": "toetsvorm" },
          "aggregation": { "enum": ["gewogenGemiddelde", "som", "allenVoldoende", "minimaalAantal"], "DutchName": "aggregatie" },
          "weighting": { "type": "number", "$comment": "relatief binnen de ouder; 0 bij formatief", "DutchName": "weging" },
          "mandatory": { "type": "boolean", "DutchName": "verplicht" },
          "resultModel": { "$ref": "./result-model.json", "DutchName": "resultaatmodel" },
          "ruleSetReferences": { "type": "array", "items": { "type": "string", "format": "uuid" }, "DutchName": "regelsetVerwijzingen" },
          "manifest": {
            "type": "array",
            "items": { "$ref": "./manifest-item.json" },
            "DutchName": "manifest"
          }
        }
      },
      "DutchName": "onderwijsspecificaties"
    },
    "ruleSets": {
      "type": "array",
      "items": { "$ref": "./rule-set.json" },
      "DutchName": "regelsets"
    }
  }
}
```

### 5.38 room-type.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/room-type/alfa",
  "title": "Room type",
  "DutchName": "Onderwijslocatie type",
  "$comment": "Alfa en indicatief. Het ruimteprofiel dat het ontwerp vraagt, niet het lokaal: het concrete lokaal volgt bij het roosteren. De specificatie wijst dit profiel aan met de code in haar veld roomType, zoals de leeruitkomst het kwalificatiekader met source.code aanwijst. Objecttype Onderwijslocatie type, dat in OEAPI de sleutel roomType draagt.",
  "type": "object",
  "required": ["code", "name"],
  "properties": {
    "code": {
      "type": "string",
      "$comment": "de waarde die een specificatie in haar veld roomType draagt, bijvoorbeeld skillslab",
      "DutchName": "code"
    },
    "name": { "type": "string", "DutchName": "naam" },
    "description": { "type": "string", "DutchName": "omschrijving" },
    "capacity": {
      "type": "integer",
      "$comment": "het aantal studenten dat het ontwerp in deze ruimte kwijt moet; dezelfde sleutel als in group.json",
      "DutchName": "capaciteit"
    },
    "features": {
      "type": "array",
      "items": { "type": "string" },
      "$comment": "open lijst met de kenmerken die de ruimte geschikt maken, bijvoorbeeld balie-opstelling of afsluitbaar voor examinering",
      "DutchName": "kenmerken"
    },
    "locationIds": {
      "type": "array",
      "items": { "type": "string", "format": "uuid" },
      "$comment": "de onderwijslocaties waar dit ruimtetype beschikbaar is; informatiemodel: Onderwijslocatie type verwijst naar Onderwijslocatie, en de locatie zelf volgt location.json",
      "DutchName": "locatieIds"
    }
  }
}
```

### 5.39 rule-set.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/rule-set/alfa",
  "title": "Rule set",
  "DutchName": "Regelset",
  "$comment": "Alfa en indicatief. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld.",
  "type": "object",
  "required": ["id", "version", "name", "appliesTo", "rules"],
  "properties": {
    "id": { "type": "string", "format": "uuid", "DutchName": "id" },
    "version": { "type": "string", "DutchName": "versie" },
    "name": { "type": "string", "DutchName": "naam" },
    "description": { "type": "string", "DutchName": "omschrijving" },
    "appliesTo": { "type": "string", "format": "uuid", "DutchName": "vanToepassingOp" },
    "rules": { "type": "array", "items": { "type": "object" }, "DutchName": "regels" }
  }
}
```

### 5.40 schedule-notification.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/schedule-notification/alfa",
  "title": "Schedule notification",
  "DutchName": "Roostermelding",
  "$comment": "Alfa en indicatief. Het roostersysteem meldt hiermee dat er iets klaarstaat en laat de inhoud bij zich (U4, melden en dan ophalen): de melding draagt de aanleiding en een verwijzing, en de afnemer haalt daarna het rooster of de verbintenissen op. Dezelfde vorm dient twee meldingen, rooster-vastgesteld en verbintenis-geroosterd; eventType zegt welke. Beide staan als meldingssoort in de enum events van subscription.json.",
  "type": "object",
  "required": ["eventId", "eventType", "occurredAt", "programmeOfferingId"],
  "properties": {
    "eventId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "eventId",
      "$comment": "Het stabiele id waarop de ontvanger een herhaalde aflevering herkent, dat U5 vraagt."
    },
    "eventType": {
      "enum": ["rooster-vastgesteld", "verbintenis-geroosterd"],
      "DutchName": "eventType",
      "$comment": "rooster-vastgesteld wijst naar het geroosterde aanbod; verbintenis-geroosterd wijst naar de verbintenissen daarop."
    },
    "occurredAt": {
      "type": "string",
      "format": "date-time",
      "DutchName": "opgetredenOp"
    },
    "programmeOfferingId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "opleidingsprogrammaAanbodId",
      "$comment": "Het opleidingsprogramma-aanbod waarover deze melding gaat; het studentkeuzesysteem filtert zijn opvraag hierop."
    },
    "period": {
      "$ref": "./period.json",
      "DutchName": "periode",
      "$comment": "De periode waarvoor het rooster vaststaat, zodat de afnemer alleen die periode ophaalt."
    },
    "resourceUrl": {
      "type": "string",
      "format": "uri",
      "DutchName": "bronUrl",
      "$comment": "Het endpoint waar de afnemer de inhoud ophaalt, zodat de melding zelf geen structuur draagt."
    }
  }
}
```

### 5.41 scheduled-enrolment.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/scheduled-enrolment/alfa",
  "title": "Scheduled enrolment",
  "DutchName": "Geroosterde verbintenis",
  "$comment": "Alfa en indicatief. Het roostersysteem ontsluit hiermee de verbintenis die op een geroosterde gelegenheid is ontstaan. De vorm volgt offering-association.json, dat dezelfde dienst verbintenistoestand draagt: het niveau staat in een veld in plaats van in een eigen schema per niveau. Dit schema voegt de niveaus leergelegenheid en lesgelegenheid toe, de toestand geroosterd, en de vlag tijdelijk voor de lesgroep die de planner zelf vormt. De dienst verbintenistoestand draagt daarmee twee payloads, dit schema bij het roostersysteem en offering-association.json bij de kernregistratie; of dat er een wordt, staat open.",
  "type": "object",
  "required": ["id", "level", "state", "stateChangedAt", "studentId", "offeringId"],
  "properties": {
    "id": {
      "type": "string",
      "format": "uuid",
      "DutchName": "verbintenisId",
      "$comment": "de sleutel van de verbintenis, toegekend door wie haar laat ontstaan"
    },
    "level": {
      "enum": [
        "opleidingsprogramma",
        "onderwijseenheid",
        "leergelegenheid",
        "lesgelegenheid"
      ],
      "DutchName": "niveau",
      "$comment": "het niveau waarop deze verbintenis staat, en daarmee welk objecttype uit het informatiemodel zij draagt. offering-association.json kent opleiding, opleidingsprogramma en onderwijseenheid; bij het roosteren komen leergelegenheid en lesgelegenheid erbij"
    },
    "parentAssociationId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "bovenliggendVerbintenisId",
      "$comment": "de verbintenis een niveau hoger, afwezig op het hoogste niveau in de levering. Een kale bovenliggendId is context-gevoelig, daarom staat het type in de naam"
    },
    "state": {
      "type": "string",
      "enum": [
        "aangemeld",
        "ingeschreven",
        "geroosterd",
        "afgewezen",
        "ingetrokken"
      ],
      "DutchName": "toestand",
      "$comment": "de vier waarden van offering-association.json aangevuld met geroosterd, de toestand die het roosteren op de verbintenis zet"
    },
    "stateChangedAt": {
      "type": "string",
      "format": "date-time",
      "DutchName": "toestandGewijzigdOp",
      "$comment": "het moment waarop de toestand deze waarde kreeg, zodat een afnemer op gewijzigdSinds kan ophalen"
    },
    "studentId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "studentId",
      "$comment": "de student die de verbintenis draagt. Het roostersysteem kent hem als sleutel; zijn persoonsgegevens gaan niet over deze koppeling, anders dan bij offering-association.json waar de kernregistratie als bron ze wel kan meesturen"
    },
    "offeringId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "aanbodId",
      "$comment": "het aanbod waarop deze verbintenis staat, op het niveau dat level noemt, met de sleutel uit timetable.json"
    },
    "placementGroupIds": {
      "type": "array",
      "items": {
        "type": "string",
        "format": "uuid"
      },
      "DutchName": "plaatsingsgroepIds",
      "$comment": "de groepen waarlangs de student op deze gelegenheid terecht is gekomen. De groep zelf komt met placement-group.json, zodat deze verbintenis alleen de verwijzing draagt"
    },
    "temporary": {
      "type": "boolean",
      "DutchName": "tijdelijk",
      "$comment": "waar zodra de planner om logistieke redenen een eigen lesgroep vormt die in deelnemers van de plaatsingsgroep afwijkt. De verbintenis vervalt met die lesgroep"
    }
  },
  "additionalProperties": false,
  "allOf": [
    {
      "$comment": "een verbintenis onder het niveau opleidingsprogramma hangt onder een verbintenis een niveau hoger",
      "if": {
        "properties": {
          "level": {
            "enum": ["onderwijseenheid", "leergelegenheid", "lesgelegenheid"]
          }
        },
        "required": ["level"]
      },
      "then": {
        "required": ["parentAssociationId"]
      }
    }
  ]
}
```

### 5.42 scheduled-offering.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/scheduled-offering/alfa",
  "title": "Scheduled offering",
  "DutchName": "Geroosterd onderwijsaanbod",
  "$comment": "Alfa en indicatief. Het geroosterde onderwijsaanbod: het roostersysteem levert dit bericht uit op de opdracht die het met scheduling-request.json aannam, met de lesgelegenheid, haar tijdstip, haar lokaal en haar docent. education-offering.json kent in offeringType geen lesgelegenheid en in status geen geroosterd, waardoor het geroosterde aanbod daar geen drager heeft; zolang dat open staat draagt dit schema de lesgelegenheid zelf.",
  "type": "object",
  "required": ["requestId", "learningOpportunities", "sessions"],
  "properties": {
    "requestId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "verzoekId",
      "$comment": "de roosteropdracht waarop dit rooster volgt, met dezelfde sleutel als scheduling-request.json"
    },
    "learningOpportunities": {
      "type": "array",
      "minItems": 1,
      "DutchName": "leergelegenheden",
      "items": {
        "type": "object",
        "required": ["id", "status"],
        "properties": {
          "id": {
            "type": "string",
            "format": "uuid",
            "DutchName": "leergelegenheidId"
          },
          "status": {
            "type": "string",
            "enum": ["geroosterd", "nietRealiseerbaar"],
            "DutchName": "status",
            "$comment": "geroosterd zodra de leergelegenheid is geroosterd; nietRealiseerbaar komt uit status van education-offering.json en draagt de knelpunten"
          },
          "bottlenecks": {
            "type": "array",
            "items": {
              "$ref": "./bottleneck.json"
            },
            "DutchName": "knelpunten",
            "$comment": "bottleneck.json kent ruimteTekort, expertiseTekort en kalenderConflict, de drie waarop een roosteropdracht vastloopt"
          }
        }
      }
    },
    "sessions": {
      "type": "array",
      "minItems": 1,
      "DutchName": "lesgelegenheden",
      "items": {
        "type": "object",
        "required": ["id", "learningOpportunityId", "groupId", "start", "end", "locationId", "groupType"],
        "properties": {
          "id": {
            "type": "string",
            "format": "uuid",
            "DutchName": "lesgelegenheidId"
          },
          "learningOpportunityId": {
            "type": "string",
            "format": "uuid",
            "DutchName": "leergelegenheidId",
            "$comment": "informatiemodel: Leergelegenheid aggregeert Lesgelegenheid"
          },
          "groupId": {
            "type": "string",
            "format": "uuid",
            "DutchName": "groepId",
            "$comment": "de groep die deze les afneemt; groupType zegt welke soort groep het is"
          },
          "groupType": {
            "enum": ["plaatsingsgroep", "planningsgroep", "lesgroep"],
            "DutchName": "groepssoort",
            "$comment": "de soort zegt welke groep het veld ernaast draagt, en daarmee het objecttype: Plaatsingsgroep, Planningsgroep of Lesgroep. Zo draagt hetzelfde contract de plaatsingsgroep uit de kernregistratie, de planningsgroep van een keuzedeel en de lesgroep die de planner vormt."
          },
          "start": {
            "type": "string",
            "format": "date-time",
            "DutchName": "aanvangstijdstip"
          },
          "end": {
            "type": "string",
            "format": "date-time",
            "DutchName": "eindtijdstip"
          },
          "locationId": {
            "type": "string",
            "format": "uuid",
            "DutchName": "onderwijslocatieId",
            "$comment": "het lokaal waarin de les valt; het gevraagde lokaaltype van de opdracht is hier een lokaal geworden"
          },
          "staffIds": {
            "type": "array",
            "items": {
              "type": "string",
              "format": "uuid"
            },
            "DutchName": "medewerkerIds"
          }
        }
      }
    },
    "locations": {
      "type": "array",
      "items": {
        "$ref": "./location.json"
      },
      "DutchName": "locaties",
      "$comment": "de lokalen waarnaar de lesgelegenheden verwijzen, in de vorm die education-offering.json aanhoudt"
    },
    "staff": {
      "type": "array",
      "DutchName": "medewerkers",
      "items": {
        "type": "object",
        "required": ["id"],
        "properties": {
          "id": {
            "type": "string",
            "format": "uuid",
            "DutchName": "medewerkerId"
          },
          "personnelNumber": {
            "type": "string",
            "DutchName": "personeelsnummer",
            "$comment": "bijvoorbeeld 4711"
          },
          "expertiseProfileIds": {
            "type": "array",
            "items": {
              "type": "string",
              "format": "uuid"
            },
            "DutchName": "expertiseOfFunctieprofielIds",
            "$comment": "de expertise waarop het roostersysteem deze docent koos, terug te leggen op expertiseProfileId van de opdracht"
          }
        }
      }
    }
  }
}
```

### 5.43 scheduling-request.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/scheduling-request/alfa",
  "title": "Scheduling request",
  "DutchName": "Roosteropdracht",
  "$comment": "Alfa en indicatief. Het planningssysteem levert dit bericht aan bij het roostersysteem: de leergelegenheden van een periode met de kenmerken die roosteren nodig heeft, en de plaatsingsgroepen waaraan zij hangen. Het objecttype is Verzoek tot Aanbod / Intekening op specificatie, op zijn been Leidt tot Lesgelegenheid; of het verzoek tot aanbod in offering-request.json en deze roosteropdracht hetzelfde objecttype dragen, staat open.",
  "type": "object",
  "required": ["requestId", "requestedAt", "period", "learningOpportunities", "groups"],
  "properties": {
    "requestId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "verzoekId",
      "$comment": "het planningssysteem kent dit id toe en houdt het stabiel, zodat het geroosterde aanbod en de toestandsopvraag naar dezelfde opdracht terugwijzen; dezelfde sleutel draagt het verzoek in offering-request.json"
    },
    "requestedAt": {
      "type": "string",
      "format": "date-time",
      "DutchName": "aanvraagmoment"
    },
    "period": {
      "$ref": "./period.json",
      "DutchName": "periode",
      "$comment": "de periode waarvoor het roostersysteem roostert, bijvoorbeeld alleen periode 1 terwijl de latere perioden planbaar blijven"
    },
    "status": {
      "type": "string",
      "enum": ["aangenomen", "inBehandeling", "geroosterd", "nietRealiseerbaar"],
      "DutchName": "toestand",
      "$comment": "toegekend door het roostersysteem, aangenomen bij aanname. De reeks staat naast status van education-offering.json, die geroosterd nog niet kent"
    },
    "learningOpportunities": {
      "type": "array",
      "minItems": 1,
      "DutchName": "leergelegenheden",
      "items": {
        "type": "object",
        "required": ["id", "name", "unitOfferingId", "roomType", "sessionCount", "sessionDuration", "groupIds", "groupType"],
        "properties": {
          "id": {
            "type": "string",
            "format": "uuid",
            "DutchName": "leergelegenheidId"
          },
          "name": {
            "type": "string",
            "DutchName": "naam"
          },
          "unitOfferingId": {
            "type": "string",
            "format": "uuid",
            "DutchName": "onderwijseenheidAanbodId",
            "$comment": "informatiemodel: Onderwijseenheid aanbod aggregeert Leergelegenheid"
          },
          "roomType": {
            "type": "string",
            "DutchName": "onderwijslocatieTypeCode",
            "$comment": "de code uit room-type.json, bijvoorbeeld skillslab; het concrete lokaal volgt in scheduled-offering.json"
          },
          "expertiseProfileId": {
            "type": "string",
            "format": "uuid",
            "DutchName": "expertiseOfFunctieprofielId",
            "$comment": "het profiel uit expertise-profile.json; het informatiemodel legt geen lijn van Leergelegenheid naar Expertise of functieprofiel, en dat staat open"
          },
          "sessionCount": {
            "type": "integer",
            "minimum": 1,
            "DutchName": "aantalLesgelegenheden"
          },
          "sessionDuration": {
            "type": "integer",
            "minimum": 1,
            "DutchName": "lesduur",
            "$comment": "in minuten; zonder het aantal en de duur kan het roostersysteem geen lesgelegenheid plaatsen"
          },
          "groupIds": {
            "type": "array",
            "minItems": 1,
            "items": {
              "type": "string",
              "format": "uuid"
            },
            "DutchName": "groepIds",
            "$comment": "de groepen die deze leergelegenheid afnemen, alle van de soort in groupType"
          },
          "groupType": {
            "enum": ["plaatsingsgroep", "planningsgroep", "lesgroep"],
            "DutchName": "groepssoort",
            "$comment": "de soort zegt welke groep het veld ernaast draagt, en daarmee het objecttype: Plaatsingsgroep, Planningsgroep of Lesgroep. Zo draagt hetzelfde contract de plaatsingsgroep uit de kernregistratie, de planningsgroep van een keuzedeel en de lesgroep die de planner vormt."
          }
        }
      }
    },
    "groups": {
      "type": "array",
      "minItems": 1,
      "items": {
        "$ref": "./group.json"
      },
      "DutchName": "plaatsingsgroepen",
      "$comment": "de groepen staan naast de leergelegenheden en niet erin genest, omdat dezelfde groep meer dan een leergelegenheid afneemt; group.json draagt de capaciteit, en de groep mag bij de opdracht nog leeg zijn"
    }
  }
}
```

### 5.44 scheduling-result.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/scheduling-result/alfa",
  "title": "Scheduling result",
  "DutchName": "Roosteruitkomst",
  "$comment": "Alfa en indicatief. Het roostersysteem meldt hiermee wat het met een roosteropdracht deed: de leergelegenheid op geroosterd met haar lesgelegenheden, het lokaal en de docent, of de knelpunten waarop zij vastliep. Dit bericht is de uitkomst op een opdracht en niet het rooster van een periode: dat laatste gaat met timetable.json naar het studentkeuzesysteem, en of een schema beide draagt staat open. Waar het eventId voor een herhaalde aflevering landt, staat ook open.",
  "type": "object",
  "required": ["requestId", "status", "learningOpportunities"],
  "properties": {
    "requestId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "verzoekId",
      "$comment": "de roosteropdracht waarop deze uitkomst volgt, met dezelfde sleutel als scheduling-request.json"
    },
    "status": {
      "type": "string",
      "enum": ["geroosterd", "deelsGeroosterd", "nietRealiseerbaar"],
      "DutchName": "toestand",
      "$comment": "de toestand van de opdracht als geheel; de toestand per leergelegenheid staat eronder"
    },
    "scheduledAt": {
      "type": "string",
      "format": "date-time",
      "DutchName": "geroosterdOp"
    },
    "learningOpportunities": {
      "type": "array",
      "minItems": 1,
      "DutchName": "leergelegenheden",
      "items": {
        "type": "object",
        "required": ["id", "status"],
        "properties": {
          "id": {
            "type": "string",
            "format": "uuid",
            "DutchName": "leergelegenheidId"
          },
          "status": {
            "type": "string",
            "enum": ["geroosterd", "nietRealiseerbaar"],
            "DutchName": "status",
            "$comment": "status van education-offering.json kent de waarde geroosterd niet"
          },
          "bottlenecks": {
            "type": "array",
            "items": {
              "$ref": "./bottleneck.json"
            },
            "DutchName": "knelpunten",
            "$comment": "bottleneck.json kent ruimteTekort, expertiseTekort en kalenderConflict, de drie waarop een roosteropdracht vastloopt"
          }
        }
      }
    },
    "sessions": {
      "type": "array",
      "DutchName": "lesgelegenheden",
      "items": {
        "type": "object",
        "required": ["id", "learningOpportunityId", "groupId", "start", "end", "locationId", "groupType"],
        "properties": {
          "id": {
            "type": "string",
            "format": "uuid",
            "DutchName": "lesgelegenheidId"
          },
          "learningOpportunityId": {
            "type": "string",
            "format": "uuid",
            "DutchName": "leergelegenheidId",
            "$comment": "informatiemodel: Leergelegenheid aggregeert Lesgelegenheid"
          },
          "groupId": {
            "type": "string",
            "format": "uuid",
            "DutchName": "groepId",
            "$comment": "de groep die deze les afneemt; groupType zegt welke soort groep het is"
          },
          "groupType": {
            "enum": ["plaatsingsgroep", "planningsgroep", "lesgroep"],
            "DutchName": "groepssoort",
            "$comment": "de soort zegt welke groep het veld ernaast draagt, en daarmee het objecttype: Plaatsingsgroep, Planningsgroep of Lesgroep. Zo draagt hetzelfde contract de plaatsingsgroep uit de kernregistratie, de planningsgroep van een keuzedeel en de lesgroep die de planner vormt."
          },
          "start": {
            "type": "string",
            "format": "date-time",
            "DutchName": "aanvangstijdstip"
          },
          "end": {
            "type": "string",
            "format": "date-time",
            "DutchName": "eindtijdstip"
          },
          "locationId": {
            "type": "string",
            "format": "uuid",
            "DutchName": "onderwijslocatieId",
            "$comment": "het lokaaltype dat de opdracht vroeg is hier een lokaal geworden"
          },
          "staffIds": {
            "type": "array",
            "items": {
              "type": "string",
              "format": "uuid"
            },
            "DutchName": "medewerkerIds"
          }
        }
      }
    },
    "locations": {
      "type": "array",
      "items": {
        "$ref": "./location.json"
      },
      "DutchName": "locaties",
      "$comment": "de lokalen waarnaar de lesgelegenheden verwijzen, los van die lesgelegenheden zoals education-offering.json het doet"
    },
    "staff": {
      "type": "array",
      "DutchName": "medewerkers",
      "items": {
        "type": "object",
        "required": ["id"],
        "properties": {
          "id": {
            "type": "string",
            "format": "uuid",
            "DutchName": "medewerkerId"
          },
          "personnelNumber": {
            "type": "string",
            "DutchName": "personeelsnummer",
            "$comment": "bijvoorbeeld 4711. Welke expertise zij meebrengt staat bij de medewerker zelf en komt niet over deze koppeling; de opdracht vroeg het profiel en deze uitkomst noemt de persoon die eraan voldoet"
          }
        }
      }
    }
  }
}
```

### 5.45 source.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/source/alfa",
  "title": "Source",
  "DutchName": "Bron",
  "$comment": "Alfa en indicatief. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld.",
  "type": "object",
  "required": ["standard", "type", "code"],
  "properties": {
    "standard": { "type": "string", "$comment": "open lijst; nu sbb-kwalificatiekader, later bijvoorbeeld competentnl", "DutchName": "standaard" },
    "type": { "enum": ["kwalificatiedossier", "kwalificatie", "kerntaak", "werkproces", "keuzedeel"], "DutchName": "type" },
    "code": { "type": "string", "DutchName": "code" }
  }
}
```

### 5.46 specification-changed.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/specification-changed/alfa",
  "title": "Specification changed",
  "DutchName": "Specificatie-gewijzigd",
  "$comment": "Alfa en indicatief. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld. Wijzigingsklasse volgt de classificatie in regels.md, onder Wijzigingsklasse.",
  "type": "object",
  "required": ["objectId", "oldVersion", "newVersion", "changeClass"],
  "properties": {
    "objectId": { "type": "string", "format": "uuid", "DutchName": "objectId" },
    "oldVersion": { "type": "string", "DutchName": "oudeVersie" },
    "newVersion": { "type": "string", "DutchName": "nieuweVersie" },
    "changeClass": { "enum": ["fundamenteel", "examenplan", "onderdeel", "niet-brekend", "na-planning-of-roostering"], "DutchName": "wijzigingsklasse" }
  }
}
```

### 5.47 specification-reference.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/specification-reference/alfa",
  "title": "Specification reference",
  "DutchName": "Specificatie-referentie",
  "$comment": "Alfa en indicatief. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld.",
  "type": "object",
  "required": ["specificationId", "version"],
  "properties": {
    "specificationId": { "type": "string", "format": "uuid", "DutchName": "specificatieId" },
    "version": { "type": "string", "DutchName": "versie" }
  }
}
```

### 5.48 specification-status-changed.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/specification-status-changed/alfa",
  "title": "Specification status changed",
  "DutchName": "Specificatie-status-gewijzigd",
  "$comment": "Alfa en indicatief. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld. De statussen volgen regels.md, onder Deactiveren, niet verwijderen.",
  "type": "object",
  "required": ["objectId", "oldStatus", "newStatus"],
  "properties": {
    "objectId": { "type": "string", "format": "uuid", "DutchName": "objectId" },
    "oldStatus": { "enum": ["concept", "vastgesteld", "gepubliceerd", "gedeactiveerd", "gearchiveerd", "vervallen"], "DutchName": "oudeStatus" },
    "newStatus": { "enum": ["concept", "vastgesteld", "gepubliceerd", "gedeactiveerd", "gearchiveerd", "vervallen"], "DutchName": "nieuweStatus" }
  }
}
```

### 5.49 student-choice-rule.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/student-choice-rule/alfa",
  "title": "Student choice rule",
  "DutchName": "Student keuze regel",
  "$comment": "Alfa en indicatief. rule-set.json draagt de regelset en laat het regelobject vrij als een object zonder eigenschappen; daarmee staat elke sleutel binnen een regel buiten elk schema. Dit is een overlay op rule-set.json: het typeert dat regelobject en laat de regelset zelf onaangeroerd. Een payload met regelsets valideert tegen het dragende schema en tegen deze overlay. De overlay hangt aan de array ruleSets, die education-specification.json en result-structure.json beide dragen.",
  "type": "object",
  "properties": {
    "ruleSets": {
      "type": "array",
      "items": { "$ref": "#/$defs/typedRuleSet" },
      "$comment": "dezelfde array die education-specification.json en result-structure.json dragen",
      "DutchName": "regelsets"
    }
  },
  "$defs": {
    "typedRuleSet": {
      "title": "Typed rule set",
      "DutchName": "Regelset met getypeerde regels",
      "$comment": "rule-set.json houdt id, versie, naam, omschrijving en vanToepassingOp, dus is hier alleen id verplicht.",
      "type": "object",
      "required": ["id"],
      "properties": {
        "id": { "type": "string", "format": "uuid", "DutchName": "id" },
        "rules": {
          "type": "array",
          "items": { "$ref": "#/$defs/rule" },
          "$comment": "dezelfde array die rule-set.json draagt, daar als object zonder eigenschappen",
          "DutchName": "regels"
        }
      }
    },
    "rule": {
      "title": "Rule",
      "DutchName": "Regel",
      "$comment": "Objecttype Student keuze regelset, dat zijn regels zelf draagt. Elk regeltype vult een eigen deel van deze sleutels: kiesbaar werkt met bereik, keuzedeel en voorwaardeVooraf, minimaleStudielast met waarde, eenheid en bronSpecificatieId, en resultaatEis met bereik en eis.",
      "type": "object",
      "required": ["type"],
      "properties": {
        "type": {
          "enum": ["kiesbaar", "minimaleStudielast", "resultaatEis"],
          "$comment": "de gesloten en uitbreidbare set regeltypen. Een eerdere uitwerking voert vier Nederlandse typen (kiesbaarheid, deelnamevoorwaarde, keuzeomvang, beschikbaarheid); het gelijktrekken van beide reeksen staat open",
          "DutchName": "type"
        },
        "scope": {
          "type": "string",
          "$comment": "waar de regel over gaat, als benoemd bereik: een opsomming van specificaties, of een selectie op een attribuut van een specificatie zoals electiveUnitClass. Zolang het bereik geen eigen object met een id heeft, draagt deze sleutel de aanduiding als tekst",
          "DutchName": "bereik"
        },
        "electiveUnit": {
          "type": "string",
          "format": "uuid",
          "$comment": "het keuzedeel waarop de regel slaat; het informatiemodel verbindt Student keuze regelset met Keuzedeel",
          "DutchName": "keuzedeel"
        },
        "precondition": {
          "type": "array",
          "items": { "$ref": "#/$defs/precondition" },
          "$comment": "de deelnamevoorwaarde; regels.md drukt een voorwaarde uit in behaalde leeruitkomsten en niet in doorlopen specificaties",
          "DutchName": "voorwaardeVooraf"
        },
        "value": {
          "type": "number",
          "$comment": "de maat bij een omvangregel, de vorm van value in volume.json",
          "DutchName": "waarde"
        },
        "unit": {
          "enum": ["SBU", "EC"],
          "$comment": "dezelfde eenheden als unit in volume.json; ADR 0004 belegt SBU en EC als logistieke containergrootte",
          "DutchName": "eenheid"
        },
        "requirement": {
          "type": "string",
          "$comment": "het resultaat dat de regel verlangt, een waarde op de schaal uit result-model.json, in deze casus voldoende op de schaal voldoende-onvoldoende",
          "DutchName": "eis"
        },
        "sourceSpecificationId": {
          "type": "string",
          "format": "uuid",
          "$comment": "de specificatie waaruit de maat komt, in deze casus de keuzedeelruimte met haar studyLoad in education-specification.json",
          "DutchName": "bronSpecificatieId"
        }
      }
    },
    "precondition": {
      "title": "Precondition",
      "DutchName": "Voorwaarde vooraf",
      "$comment": "Objecttype Leeruitkomst als voorwaarde op Student keuze regelset. De status blijft behaald: de voorwaarde rust op een vastgesteld onderwijsresultaat op die leeruitkomst (ADR 0022).",
      "type": "object",
      "required": ["requiredLearningOutcomeId", "status"],
      "properties": {
        "requiredLearningOutcomeId": {
          "type": "string",
          "format": "uuid",
          "DutchName": "vereisteLeeruitkomstId"
        },
        "status": {
          "enum": ["behaald"],
          "DutchName": "status"
        }
      }
    }
  }
}
```

### 5.50 subscription.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/subscription/alfa",
  "title": "Subscription",
  "DutchName": "Abonnement",
  "$comment": "Alfa en indicatief. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld. `id` is afwezig in het verzoek en door de server toegekend in de respons.",
  "type": "object",
  "required": ["callbackUrl", "events"],
  "properties": {
    "id": { "type": "string", "format": "uuid", "DutchName": "id" },
    "callbackUrl": { "type": "string", "format": "uri", "DutchName": "callbackUrl" },
    "events": {
      "type": "array",
      "items": { "enum": ["specificatie-beschikbaar", "specificatie-gewijzigd", "specificatie-status-gewijzigd", "resultaatstructuur-beschikbaar", "examenplanspecificatie-gewijzigd", "leermiddelkoppeling-beschikbaar", "verwerkingsuitkomst", "ontwerp-gereed", "aanbod-aanmeldbaar", "verbintenistoestand-gewijzigd", "plaatsingsgroep-gewijzigd", "rooster-vastgesteld", "verbintenis-geroosterd", "aanmelding-verwerkt", "roosteropdracht-verwerkt"] },
      "DutchName": "events"
    }
  }
}
```

### 5.51 timetable.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/timetable/alfa",
  "title": "Timetable",
  "DutchName": "Rooster",
  "$comment": "Alfa en indicatief. Het roostersysteem ontsluit hiermee het vastgestelde rooster van een periode aan het studentkeuzesysteem: de leergelegenheid, haar lesgelegenheden met tijdstip, het lokaal en de docent. De veldnamen volgen scheduling-result.json, dat hetzelfde gegeven als uitkomst op een roosteropdracht naar planning terugvoert; dit schema zet de sleutel op het opleidingsprogramma-aanbod met zijn periode in plaats van op die opdracht, omdat het studentkeuzesysteem daarop filtert, en voegt de naam en het onderwijseenheid-aanbod toe waarop het de student het rooster toont. Of een schema beide draagt, staat open.",
  "type": "object",
  "required": ["programmeOfferingId", "period", "learningOpportunities", "sessions"],
  "properties": {
    "programmeOfferingId": {
      "type": "string",
      "format": "uuid",
      "DutchName": "opleidingsprogrammaAanbodId",
      "$comment": "het opleidingsprogramma-aanbod waaronder dit rooster valt, met dezelfde sleutel als education-offering.json"
    },
    "programmeOfferingVersion": {
      "type": "string",
      "pattern": "^\\d+\\.\\d+\\.\\d+$",
      "DutchName": "opleidingsprogrammaAanbodVersie"
    },
    "period": {
      "$ref": "./period.json",
      "DutchName": "periode",
      "$comment": "de periode die is geroosterd, bijvoorbeeld alleen periode 1 terwijl latere perioden planbaar blijven"
    },
    "determinedAt": {
      "type": "string",
      "format": "date-time",
      "DutchName": "vastgesteldOp",
      "$comment": "het moment waarop het rooster van deze periode vaststond, zodat een afnemer op gewijzigdSinds kan ophalen"
    },
    "learningOpportunities": {
      "type": "array",
      "minItems": 1,
      "DutchName": "leergelegenheden",
      "items": {
        "type": "object",
        "required": ["id", "courseOfferingId", "name", "status"],
        "properties": {
          "id": {
            "type": "string",
            "format": "uuid",
            "DutchName": "leergelegenheidId"
          },
          "courseOfferingId": {
            "type": "string",
            "format": "uuid",
            "DutchName": "onderwijseenheidAanbodId",
            "$comment": "informatiemodel: Onderwijseenheid aanbod aggregeert Leergelegenheid. Het studentkeuzesysteem groepeert het rooster hierop"
          },
          "name": {
            "type": "string",
            "DutchName": "naam",
            "$comment": "de naam waaronder de student de gelegenheid terugziet, zoals Baliegesprekken 101"
          },
          "status": {
            "type": "string",
            "enum": ["geroosterd", "geannuleerd"],
            "DutchName": "status",
            "$comment": "education-offering.json kent de waarde geroosterd nog niet"
          }
        }
      }
    },
    "sessions": {
      "type": "array",
      "minItems": 1,
      "DutchName": "lesgelegenheden",
      "items": {
        "type": "object",
        "required": ["id", "learningOpportunityId", "start", "end"],
        "properties": {
          "id": {
            "type": "string",
            "format": "uuid",
            "DutchName": "lesgelegenheidId"
          },
          "learningOpportunityId": {
            "type": "string",
            "format": "uuid",
            "DutchName": "leergelegenheidId",
            "$comment": "informatiemodel: Leergelegenheid aggregeert Lesgelegenheid"
          },
          "groupId": {
            "type": "string",
            "format": "uuid",
            "DutchName": "groepId",
            "$comment": "de groep die deze les afneemt; groupType zegt welke soort groep het is"
          },
          "groupType": {
            "enum": ["plaatsingsgroep", "planningsgroep", "lesgroep"],
            "DutchName": "groepssoort",
            "$comment": "de soort zegt welke groep het veld ernaast draagt, en daarmee het objecttype: Plaatsingsgroep, Planningsgroep of Lesgroep. Zo draagt hetzelfde contract de plaatsingsgroep uit de kernregistratie, de planningsgroep van een keuzedeel en de lesgroep die de planner vormt."
          },
          "start": {
            "type": "string",
            "format": "date-time",
            "DutchName": "aanvangstijdstip"
          },
          "end": {
            "type": "string",
            "format": "date-time",
            "DutchName": "eindtijdstip"
          },
          "locationId": {
            "type": "string",
            "format": "uuid",
            "DutchName": "onderwijslocatieId",
            "$comment": "het lokaal waarin de les valt; het lokaaltype uit de specificatie is bij het roosteren een lokaalnummer geworden"
          },
          "staffIds": {
            "type": "array",
            "items": {
              "type": "string",
              "format": "uuid"
            },
            "DutchName": "medewerkerIds"
          }
        }
      }
    },
    "locations": {
      "type": "array",
      "items": {
        "$ref": "./location.json"
      },
      "DutchName": "locaties",
      "$comment": "de lokalen waarnaar de lesgelegenheden verwijzen, in de vorm die education-offering.json aanhoudt"
    },
    "staff": {
      "type": "array",
      "DutchName": "medewerkers",
      "items": {
        "type": "object",
        "required": ["id"],
        "properties": {
          "id": {
            "type": "string",
            "format": "uuid",
            "DutchName": "medewerkerId"
          },
          "personnelNumber": {
            "type": "string",
            "DutchName": "personeelsnummer",
            "$comment": "bijvoorbeeld 4711. Welke medewerkergegevens over deze koppeling gaan en wat uit de identiteitsvoorziening komt, staat open"
          }
        }
      }
    }
  }
}
```

### 5.52 volume.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://okx.npuls.nl/schema/volume/alfa",
  "title": "Volume",
  "DutchName": "Omvang",
  "$comment": "Alfa en indicatief. Deze vorm onderbouwt welke velden het koppelvlak nodig heeft en kan wijzigen zolang de payload niet is vastgesteld.",
  "type": "object",
  "required": ["value", "unit"],
  "properties": {
    "value": { "type": "number", "DutchName": "waarde" },
    "unit": { "enum": ["SBU", "EC"], "DutchName": "eenheid" }
  }
}
```

<!-- pagina-einde -->

### 5.53 Voorbeeldpayloads

De waarden in deze voorbeelden zijn **indicatief**: ze illustreren de vorm en de samenhang, niet de inhoud van een bestaande opleiding.

#### 5.53.1 Voorbeeld onderwijsspecificatie

Leerroute 1, waarden indicatief. De `studielast` telt bottom-up op binnen onderdeel-van: de kerntaken 2000 plus 1200 plus 880 is 4080, plus de keuzeruimte van 720 komt op 4800 onder Regulier BOL. Programma-varianten tellen niet op. De inhoud hangt hier onder één doelgroep (Regulier BOL); de andere varianten zijn leeg gelaten. De voorwaarde vooraf van Wiskunde 1 voor Ruimtelijk inzicht komt uit de uitwerking van de keuzedeel-regels.

```json
{
  "leeruitkomsten": [
    {
      "id": "c5b64fe5-f7bf-490c-acaf-7af1bd24f980",
      "versie": "0.1.0",
      "naam": "Apothekersassistent (kwalificatiedossier 23450)",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "kwalificatiedossier",
        "code": "23450"
      },
      "indicatieveOmvang": [
        {
          "waarde": 4800,
          "eenheid": "SBU"
        },
        {
          "waarde": 171,
          "eenheid": "EC"
        }
      ],
      "bovenliggendLeeruitkomstId": null,
      "waardedocument": "diploma",
      "nlqfNiveau": 4
    },
    {
      "id": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4",
      "versie": "0.1.0",
      "naam": "Apothekersassistent (kwalificatie 27141)",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "kwalificatie",
        "code": "27141"
      },
      "indicatieveOmvang": [
        {
          "waarde": 4800,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "c5b64fe5-f7bf-490c-acaf-7af1bd24f980"
    },
    {
      "id": "12301838-92d4-4040-aea2-050bb131ceb7",
      "versie": "0.1.0",
      "naam": "Biedt farmaceutische patiëntenzorg",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "kerntaak",
        "code": "B1-K1"
      },
      "indicatieveOmvang": [
        {
          "waarde": 2000,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4"
    },
    {
      "id": "bedb4c31-b818-491c-8227-9b32146a3363",
      "versie": "0.1.0",
      "naam": "Voert logistieke taken uit in de apotheek",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "kerntaak",
        "code": "B1-K2"
      },
      "indicatieveOmvang": [
        {
          "waarde": 1200,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4"
    },
    {
      "id": "8b085118-ff81-4639-9152-ed2e447db2db",
      "versie": "0.1.0",
      "naam": "Werkt mee aan kwaliteit en deskundigheid",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "kerntaak",
        "code": "B1-K3"
      },
      "indicatieveOmvang": [
        {
          "waarde": 880,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4"
    },
    {
      "id": "78f25d62-9fd4-45c4-aa04-3d22f59213f5",
      "versie": "0.1.0",
      "naam": "Neemt de zorg-/adviesvraag in behandeling",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "B1-K1-W1"
      },
      "indicatieveOmvang": [
        {
          "waarde": 600,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "12301838-92d4-4040-aea2-050bb131ceb7",
      "omschrijving": "De beginnend beroepsbeoefenaar neemt de zorg-/adviesvraag in behandeling en staat de patiënt en/of naastbetrokkenen te woord, stelt gerichte vragen, verzamelt en controleert patiëntinformatie en brengt de situatie in kaart, en kiest op basis hiervan een vervolgstap.",
      "resultaat": "De zorg-/adviesvraag is in behandeling genomen.",
      "gedrag": [
        "is geduldig en empathisch",
        "maakt een realistische inschatting van de situatie",
        "legt logische verbanden",
        "past de communicatie aan op doel en doelgroep",
        "communiceert duidelijk en begrijpelijk",
        "gaat discreet om met vertrouwelijke informatie",
        "werkt volgens richtlijnen en protocollen"
      ]
    },
    {
      "id": "0ffa279f-c595-49d7-b033-c91f66d18bb1",
      "versie": "0.1.0",
      "naam": "Voert medicatiebewaking uit",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "B1-K1-W2"
      },
      "indicatieveOmvang": [
        {
          "waarde": 500,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "12301838-92d4-4040-aea2-050bb131ceb7"
    },
    {
      "id": "9d6a5081-9356-4058-8ac0-a4df8f8c60bd",
      "versie": "0.1.0",
      "naam": "Verstrekt (zelfzorg)medicijnen en/of hulpmiddelen",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "B1-K1-W3"
      },
      "indicatieveOmvang": [
        {
          "waarde": 500,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "12301838-92d4-4040-aea2-050bb131ceb7"
    },
    {
      "id": "71f42c36-dcfb-42ec-b492-8ed665639eda",
      "versie": "0.1.0",
      "naam": "Geeft informatie en advies over medicijngebruik, gezondheid en leefstijl",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "B1-K1-W4"
      },
      "indicatieveOmvang": [
        {
          "waarde": 400,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "12301838-92d4-4040-aea2-050bb131ceb7"
    },
    {
      "id": "1d5f3f8e-76d1-4bf1-bcf2-986a4a2fe7fd",
      "versie": "0.1.0",
      "naam": "Maakt medicijnen klaar voor gebruik en/of aflevering",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "B1-K2-W1"
      },
      "indicatieveOmvang": [
        {
          "waarde": 700,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "bedb4c31-b818-491c-8227-9b32146a3363"
    },
    {
      "id": "772c792b-f5ec-425f-9dd7-87d8fad4d2db",
      "versie": "0.1.0",
      "naam": "Houdt de voorraad bij",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "B1-K2-W2"
      },
      "indicatieveOmvang": [
        {
          "waarde": 500,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "bedb4c31-b818-491c-8227-9b32146a3363"
    },
    {
      "id": "d929b0df-9119-4b89-ada3-342ab6b9f937",
      "versie": "0.1.0",
      "naam": "Draagt bij aan sociaal veilige werkomgeving",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "B1-K3-W1"
      },
      "indicatieveOmvang": [
        {
          "waarde": 280,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "8b085118-ff81-4639-9152-ed2e447db2db"
    },
    {
      "id": "5cb6ce9c-82cc-4143-86bd-9f375b2901bc",
      "versie": "0.1.0",
      "naam": "Evalueert de werkzaamheden en ontwikkelt zichzelf als professional",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "B1-K3-W2"
      },
      "indicatieveOmvang": [
        {
          "waarde": 300,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "8b085118-ff81-4639-9152-ed2e447db2db"
    },
    {
      "id": "ac69e604-6192-4eaf-b786-ed2668dc0faf",
      "versie": "0.1.0",
      "naam": "Stemt de farmaceutische zorgverlening af",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "B1-K3-W3"
      },
      "indicatieveOmvang": [
        {
          "waarde": 300,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "8b085118-ff81-4639-9152-ed2e447db2db"
    },
    {
      "id": "4dca5ee6-ea76-4cc2-ac34-bbd466d7b6d3",
      "versie": "0.1.0",
      "naam": "Keuzedeel Ondernemerschap",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "keuzedeel",
        "code": "K0072"
      },
      "indicatieveOmvang": [
        {
          "waarde": 240,
          "eenheid": "SBU"
        },
        {
          "waarde": 8.6,
          "eenheid": "EC"
        }
      ],
      "bovenliggendLeeruitkomstId": null,
      "waardedocument": "mbo-certificaat"
    },
    {
      "id": "235745ac-bf0f-4a94-b966-aa4ebbfcdabb",
      "versie": "0.1.0",
      "naam": "Zet een onderneming op in de zorg (indicatief)",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "kerntaak",
        "code": "K0072-K1"
      },
      "indicatieveOmvang": [
        {
          "waarde": 240,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "4dca5ee6-ea76-4cc2-ac34-bbd466d7b6d3"
    },
    {
      "id": "bfcef8b4-49e6-4ba4-87a5-36389838969b",
      "versie": "0.1.0",
      "naam": "Stelt een ondernemingsplan op (indicatief)",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "K0072-K1-W1"
      },
      "indicatieveOmvang": [
        {
          "waarde": 240,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "235745ac-bf0f-4a94-b966-aa4ebbfcdabb"
    },
    {
      "id": "a12bbc9c-ce75-41df-837b-489f46df500d",
      "versie": "0.1.0",
      "naam": "Keuzedeel Ruimtelijk inzicht (illustratief)",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "keuzedeel",
        "code": "K0000-ri"
      },
      "indicatieveOmvang": [
        {
          "waarde": 240,
          "eenheid": "SBU"
        },
        {
          "waarde": 8.6,
          "eenheid": "EC"
        }
      ],
      "bovenliggendLeeruitkomstId": null,
      "waardedocument": "mbo-certificaat"
    },
    {
      "id": "3f9dea35-395d-4a4b-8474-64f0d45d19dd",
      "versie": "0.1.0",
      "naam": "Past ruimtelijk inzicht toe (illustratief)",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "kerntaak",
        "code": "K0000-ri-K1"
      },
      "indicatieveOmvang": [
        {
          "waarde": 240,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "a12bbc9c-ce75-41df-837b-489f46df500d"
    },
    {
      "id": "92476363-cd8e-4b3c-aeea-b70add98786f",
      "versie": "0.1.0",
      "naam": "Interpreteert ruimtelijke figuren (illustratief)",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "K0000-ri-K1-W1"
      },
      "indicatieveOmvang": [
        {
          "waarde": 240,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "3f9dea35-395d-4a4b-8474-64f0d45d19dd"
    },
    {
      "id": "0d83e73a-e0d8-47de-8b83-983d2b8226e8",
      "versie": "0.1.0",
      "naam": "Keuzedeel Wiskunde 1 (illustratief)",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "keuzedeel",
        "code": "K0000-w1"
      },
      "indicatieveOmvang": [
        {
          "waarde": 240,
          "eenheid": "SBU"
        },
        {
          "waarde": 8.6,
          "eenheid": "EC"
        }
      ],
      "bovenliggendLeeruitkomstId": null,
      "waardedocument": "mbo-certificaat"
    },
    {
      "id": "c980007d-93db-40c9-bd8e-405293f1b20f",
      "versie": "0.1.0",
      "naam": "Beheerst basale wiskunde (illustratief)",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "kerntaak",
        "code": "K0000-w1-K1"
      },
      "indicatieveOmvang": [
        {
          "waarde": 240,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "0d83e73a-e0d8-47de-8b83-983d2b8226e8"
    },
    {
      "id": "d44a185e-1348-4ed7-92a4-f0cb898dd85b",
      "versie": "0.1.0",
      "naam": "Rekent met verhoudingen en formules (illustratief)",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "K0000-w1-K1-W1"
      },
      "indicatieveOmvang": [
        {
          "waarde": 240,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "c980007d-93db-40c9-bd8e-405293f1b20f"
    }
  ],
  "onderwijsspecificaties": [
    {
      "id": "79736830-1c5c-470f-b2c2-005029c96733",
      "specificatieType": "opleidingsspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": null,
      "leeruitkomstId": "c5b64fe5-f7bf-490c-acaf-7af1bd24f980",
      "naam": "Apothekersassistent",
      "omschrijving": "Opleiding tot apothekersassistent. Domein Zorg en welzijn.",
      "curriculumtype": "nominaal",
      "status": "concept",
      "geldigVanaf": "2026-08-01",
      "geldigTot": null,
      "studielast": {
        "waarde": 4800,
        "eenheid": "SBU"
      },
      "manifest": [
        {
          "specificatieId": "5ef37812-ae0f-4232-904f-451b9928e45e",
          "versie": "0.1.0",
          "relatie": "variant"
        },
        {
          "specificatieId": "93f3c239-5baa-4d96-a56f-728c09d7fefe",
          "versie": "0.1.0",
          "relatie": "variant"
        }
      ]
    },
    {
      "id": "5ef37812-ae0f-4232-904f-451b9928e45e",
      "specificatieType": "opleidingsprogrammaspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "79736830-1c5c-470f-b2c2-005029c96733",
      "leeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4",
      "naam": "Apothekersassistent, leerweg BOL",
      "programmatype": "diplomaprogramma",
      "programmaLaag": "leerweg",
      "leerweg": "BOL",
      "status": "concept",
      "studielast": {
        "waarde": 4800,
        "eenheid": "SBU"
      }
    },
    {
      "id": "93f3c239-5baa-4d96-a56f-728c09d7fefe",
      "specificatieType": "opleidingsprogrammaspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "79736830-1c5c-470f-b2c2-005029c96733",
      "leeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4",
      "naam": "Apothekersassistent, leerweg BBL",
      "programmatype": "diplomaprogramma",
      "programmaLaag": "leerweg",
      "leerweg": "BBL",
      "status": "concept",
      "studielast": {
        "waarde": 4800,
        "eenheid": "SBU"
      }
    },
    {
      "id": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7",
      "specificatieType": "opleidingsprogrammaspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "5ef37812-ae0f-4232-904f-451b9928e45e",
      "leeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4",
      "naam": "Regulier BOL",
      "programmatype": "diplomaprogramma",
      "programmaLaag": "doelgroep",
      "doelgroep": "regulier",
      "leerweg": "BOL",
      "curriculumtype": "nominaal",
      "cohort": "2026",
      "startdatum": "2026-09-01",
      "geldigVanaf": "2026-09-01",
      "geldigTot": null,
      "status": "concept",
      "studielast": {
        "waarde": 4800,
        "eenheid": "SBU"
      },
      "manifest": [
        {
          "specificatieId": "402c2342-d897-4df4-a667-7fc5bd930944",
          "versie": "0.1.0",
          "relatie": "onderdeel"
        },
        {
          "specificatieId": "aa0a8af1-d383-4981-8a0f-6ec2ba4e6283",
          "versie": "0.1.0",
          "relatie": "onderdeel"
        },
        {
          "specificatieId": "f686a286-d555-4eda-bd22-001c5b60e4dc",
          "versie": "0.1.0",
          "relatie": "onderdeel"
        },
        {
          "specificatieId": "fb5be5ae-faa0-4b4b-8085-474fce9aae08",
          "versie": "0.1.0",
          "relatie": "onderdeel"
        }
      ]
    },
    {
      "id": "82de8b94-8a43-4ccf-8114-043f8f9bc2f8",
      "specificatieType": "opleidingsprogrammaspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "5ef37812-ae0f-4232-904f-451b9928e45e",
      "leeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4",
      "naam": "Zijstroom/LLO BOL (illustratief)",
      "programmatype": "diplomaprogramma",
      "programmaLaag": "doelgroep",
      "doelgroep": "zijinstromer",
      "leerweg": "BOL",
      "status": "concept",
      "studielast": {
        "waarde": 4800,
        "eenheid": "SBU"
      }
    },
    {
      "id": "685dc983-1597-46d5-9935-001d7e3715ca",
      "specificatieType": "opleidingsprogrammaspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "5ef37812-ae0f-4232-904f-451b9928e45e",
      "leeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4",
      "naam": "Hybride BOL (illustratief)",
      "programmatype": "diplomaprogramma",
      "programmaLaag": "doelgroep",
      "doelgroep": "hybride",
      "leerweg": "BOL",
      "curriculumtype": "hybride",
      "status": "concept",
      "studielast": {
        "waarde": 4800,
        "eenheid": "SBU"
      }
    },
    {
      "id": "23d18a33-dafc-47e7-a60e-84cd31d27613",
      "specificatieType": "opleidingsprogrammaspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "93f3c239-5baa-4d96-a56f-728c09d7fefe",
      "leeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4",
      "naam": "Regulier BBL (illustratief)",
      "programmatype": "diplomaprogramma",
      "programmaLaag": "doelgroep",
      "doelgroep": "regulier",
      "leerweg": "BBL",
      "status": "concept",
      "studielast": {
        "waarde": 4800,
        "eenheid": "SBU"
      }
    },
    {
      "id": "c295478c-c1c1-4647-9550-dc728aff1a7c",
      "specificatieType": "opleidingsprogrammaspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "93f3c239-5baa-4d96-a56f-728c09d7fefe",
      "leeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4",
      "naam": "BBL Ziekenhuis 12 (illustratief)",
      "programmatype": "diplomaprogramma",
      "programmaLaag": "doelgroep",
      "doelgroep": "organisatiespecifiek",
      "organisatie": {
        "naam": "Ziekenhuis 12"
      },
      "leerweg": "BBL",
      "toelichting": "BBL-variant, 4 dagen werken en 1 dag school.",
      "status": "concept",
      "studielast": {
        "waarde": 4800,
        "eenheid": "SBU"
      }
    },
    {
      "id": "402c2342-d897-4df4-a667-7fc5bd930944",
      "specificatieType": "onderwijseenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7",
      "leeruitkomstId": "12301838-92d4-4040-aea2-050bb131ceb7",
      "naam": "Biedt farmaceutische patiëntenzorg",
      "studielast": {
        "waarde": 2000,
        "eenheid": "SBU"
      }
    },
    {
      "id": "aa0a8af1-d383-4981-8a0f-6ec2ba4e6283",
      "specificatieType": "onderwijseenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7",
      "leeruitkomstId": "bedb4c31-b818-491c-8227-9b32146a3363",
      "naam": "Voert logistieke taken uit in de apotheek",
      "studielast": {
        "waarde": 1200,
        "eenheid": "SBU"
      }
    },
    {
      "id": "f686a286-d555-4eda-bd22-001c5b60e4dc",
      "specificatieType": "onderwijseenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7",
      "leeruitkomstId": "8b085118-ff81-4639-9152-ed2e447db2db",
      "naam": "Werkt mee aan kwaliteit en deskundigheid",
      "studielast": {
        "waarde": 880,
        "eenheid": "SBU"
      }
    },
    {
      "id": "327c8263-3516-4b5a-8d57-c16241ec008d",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "402c2342-d897-4df4-a667-7fc5bd930944",
      "leeruitkomstId": "78f25d62-9fd4-45c4-aa04-3d22f59213f5",
      "naam": "Neemt de zorg-/adviesvraag in behandeling",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 600,
        "eenheid": "SBU"
      }
    },
    {
      "id": "29522e42-fb32-46d2-a504-0869831f941f",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "402c2342-d897-4df4-a667-7fc5bd930944",
      "leeruitkomstId": "0ffa279f-c595-49d7-b033-c91f66d18bb1",
      "naam": "Voert medicatiebewaking uit",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 500,
        "eenheid": "SBU"
      }
    },
    {
      "id": "db4ae6c8-7dda-45ef-953e-a4e8bfc557f8",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "402c2342-d897-4df4-a667-7fc5bd930944",
      "leeruitkomstId": "9d6a5081-9356-4058-8ac0-a4df8f8c60bd",
      "naam": "Verstrekt (zelfzorg)medicijnen en/of hulpmiddelen",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 500,
        "eenheid": "SBU"
      }
    },
    {
      "id": "2a4e31d4-2b27-401f-a28c-f152b0d502db",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "402c2342-d897-4df4-a667-7fc5bd930944",
      "leeruitkomstId": "71f42c36-dcfb-42ec-b492-8ed665639eda",
      "naam": "Geeft informatie en advies over medicijngebruik, gezondheid en leefstijl",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 400,
        "eenheid": "SBU"
      }
    },
    {
      "id": "c36d635f-7b1c-4459-a035-adfca96768da",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "aa0a8af1-d383-4981-8a0f-6ec2ba4e6283",
      "leeruitkomstId": "1d5f3f8e-76d1-4bf1-bcf2-986a4a2fe7fd",
      "naam": "Maakt medicijnen klaar voor gebruik en/of aflevering",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 700,
        "eenheid": "SBU"
      }
    },
    {
      "id": "c5262133-0873-44a7-9b54-d15004c9d940",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "aa0a8af1-d383-4981-8a0f-6ec2ba4e6283",
      "leeruitkomstId": "772c792b-f5ec-425f-9dd7-87d8fad4d2db",
      "naam": "Houdt de voorraad bij",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 500,
        "eenheid": "SBU"
      }
    },
    {
      "id": "f956bad0-f49c-4b5c-a040-c084229b23e0",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "f686a286-d555-4eda-bd22-001c5b60e4dc",
      "leeruitkomstId": "d929b0df-9119-4b89-ada3-342ab6b9f937",
      "naam": "Draagt bij aan sociaal veilige werkomgeving",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 280,
        "eenheid": "SBU"
      }
    },
    {
      "id": "6d5b468e-ceac-47df-b221-d09dce4cce3c",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "f686a286-d555-4eda-bd22-001c5b60e4dc",
      "leeruitkomstId": "5cb6ce9c-82cc-4143-86bd-9f375b2901bc",
      "naam": "Evalueert de werkzaamheden en ontwikkelt zichzelf als professional",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 300,
        "eenheid": "SBU"
      }
    },
    {
      "id": "90245c2e-2f2d-4d58-b770-24427e717f97",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "f686a286-d555-4eda-bd22-001c5b60e4dc",
      "leeruitkomstId": "ac69e604-6192-4eaf-b786-ed2668dc0faf",
      "naam": "Stemt de farmaceutische zorgverlening af",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 300,
        "eenheid": "SBU"
      }
    },
    {
      "id": "fb5be5ae-faa0-4b4b-8085-474fce9aae08",
      "specificatieType": "keuzedeelruimtespecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7",
      "naam": "Keuzedeelruimte",
      "omschrijving": "Ruimte binnen de kwalificatie die met keuzedelen wordt ingevuld.",
      "studielast": {
        "waarde": 720,
        "eenheid": "SBU"
      },
      "regelsetVerwijzingen": [
        "e4037953-17d6-40a4-9e59-92ec1f9c19a8"
      ],
      "manifest": [
        {
          "specificatieId": "6a5ec549-da21-4034-b0cd-a709731de2eb",
          "versie": "0.1.0",
          "relatie": "referentie"
        },
        {
          "specificatieId": "ecf4a1ce-8fe4-4ed2-82d4-6c743862094e",
          "versie": "0.1.0",
          "relatie": "referentie"
        },
        {
          "specificatieId": "65342d39-7716-4d33-a5cd-a255cc1a2feb",
          "versie": "0.1.0",
          "relatie": "referentie"
        }
      ]
    },
    {
      "id": "6a5ec549-da21-4034-b0cd-a709731de2eb",
      "specificatieType": "opleidingsprogrammaspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": null,
      "leeruitkomstId": "4dca5ee6-ea76-4cc2-ac34-bbd466d7b6d3",
      "naam": "Keuzedeel Ondernemerschap",
      "programmatype": "keuzedeelprogramma",
      "keuzedeelKlasse": "algemeen-verbredend",
      "studielast": {
        "waarde": 240,
        "eenheid": "SBU"
      }
    },
    {
      "id": "7d4d9a10-bb71-4d05-9b30-0b79d7144be1",
      "specificatieType": "onderwijseenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "6a5ec549-da21-4034-b0cd-a709731de2eb",
      "leeruitkomstId": "235745ac-bf0f-4a94-b966-aa4ebbfcdabb",
      "naam": "Zet een onderneming op in de zorg (indicatief)",
      "studielast": {
        "waarde": 240,
        "eenheid": "SBU"
      }
    },
    {
      "id": "b4ec6046-fae8-442e-91df-163c5e9e72f2",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "7d4d9a10-bb71-4d05-9b30-0b79d7144be1",
      "leeruitkomstId": "bfcef8b4-49e6-4ba4-87a5-36389838969b",
      "naam": "Stelt een ondernemingsplan op (indicatief)",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 240,
        "eenheid": "SBU"
      }
    },
    {
      "id": "ecf4a1ce-8fe4-4ed2-82d4-6c743862094e",
      "specificatieType": "opleidingsprogrammaspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": null,
      "leeruitkomstId": "a12bbc9c-ce75-41df-837b-489f46df500d",
      "naam": "Keuzedeel Ruimtelijk inzicht (illustratief)",
      "programmatype": "keuzedeelprogramma",
      "keuzedeelKlasse": "beroepsspecifiek-verdiepend",
      "studielast": {
        "waarde": 240,
        "eenheid": "SBU"
      }
    },
    {
      "id": "20f1099a-949f-40b8-b893-1aa5bfea3f4c",
      "specificatieType": "onderwijseenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "ecf4a1ce-8fe4-4ed2-82d4-6c743862094e",
      "leeruitkomstId": "3f9dea35-395d-4a4b-8474-64f0d45d19dd",
      "naam": "Past ruimtelijk inzicht toe (illustratief)",
      "studielast": {
        "waarde": 240,
        "eenheid": "SBU"
      }
    },
    {
      "id": "9e74eb44-1155-4882-8eb4-24e58a9146b2",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "20f1099a-949f-40b8-b893-1aa5bfea3f4c",
      "leeruitkomstId": "92476363-cd8e-4b3c-aeea-b70add98786f",
      "naam": "Interpreteert ruimtelijke figuren (illustratief)",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 240,
        "eenheid": "SBU"
      }
    },
    {
      "id": "65342d39-7716-4d33-a5cd-a255cc1a2feb",
      "specificatieType": "opleidingsprogrammaspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": null,
      "leeruitkomstId": "0d83e73a-e0d8-47de-8b83-983d2b8226e8",
      "naam": "Keuzedeel Wiskunde 1 (illustratief)",
      "programmatype": "keuzedeelprogramma",
      "keuzedeelKlasse": "beroepsspecifiek-verdiepend",
      "studielast": {
        "waarde": 240,
        "eenheid": "SBU"
      }
    },
    {
      "id": "729972d9-b83a-418f-91ec-10db1ecb56da",
      "specificatieType": "onderwijseenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "65342d39-7716-4d33-a5cd-a255cc1a2feb",
      "leeruitkomstId": "c980007d-93db-40c9-bd8e-405293f1b20f",
      "naam": "Beheerst basale wiskunde (illustratief)",
      "studielast": {
        "waarde": 240,
        "eenheid": "SBU"
      }
    },
    {
      "id": "6952e0af-eca5-422e-aa6a-69cfd38f97c9",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "729972d9-b83a-418f-91ec-10db1ecb56da",
      "leeruitkomstId": "d44a185e-1348-4ed7-92a4-f0cb898dd85b",
      "naam": "Rekent met verhoudingen en formules (illustratief)",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 240,
        "eenheid": "SBU"
      }
    }
  ],
  "regelsets": [
    {
      "id": "e4037953-17d6-40a4-9e59-92ec1f9c19a8",
      "versie": "0.1.0",
      "naam": "Kiesbare keuzedelen voor Apothekersassistent (LR1)",
      "omschrijving": "Bepaalt welke keuzedelen in de keuzedeelruimte kiesbaar zijn. Deelname-voorwaarden zijn uitgedrukt in behaalde leeruitkomsten ([ADR 0022](../Referentiemateriaal/adr/0022-resultaatbegrippen-conform-rosa-koi.md)). De regelstructuur wordt in een aparte uitwerking behandeld; onderstaande regels zijn indicatief.",
      "vanToepassingOp": "fb5be5ae-faa0-4b4b-8085-474fce9aae08",
      "regels": [
        {
          "type": "kiesbaar",
          "bereik": "alle keuzedelen met keuzedeelKlasse algemeen-verbredend"
        },
        {
          "type": "kiesbaar",
          "keuzedeel": "ecf4a1ce-8fe4-4ed2-82d4-6c743862094e",
          "voorwaardeVooraf": [
            {
              "vereisteLeeruitkomstId": "0d83e73a-e0d8-47de-8b83-983d2b8226e8",
              "status": "behaald"
            }
          ]
        }
      ]
    }
  ]
}
```

De voorwaarde vooraf (Ruimtelijk inzicht vereist Wiskunde 1) staat in de regelset, niet in de specificatie, en is uitgedrukt in de **behaalde leeruitkomst** (`vereisteLeeruitkomstId`), niet in een afgeronde specificatie. Zo blijft de regel los van het item en toetst hij op wat er werkelijk behaald is ([ADR 0022](../Referentiemateriaal/adr/0022-resultaatbegrippen-conform-rosa-koi.md)).

De drie keuzedeelprogramma's staan als **losse roots**: ze hangen bewust niet onder een opleiding, want een keuzedeel is herbruikbaar over opleidingen heen. Ze zijn alleen bereikbaar via de regelset waarnaar de `keuzedeelruimtespecificatie` verwijst. Dat is precies de N-op-M-relatie die in de platte JSON onzichtbaar blijft.

De leeruitkomstboom volgt de opbouw van het kwalificatiekader: dossier, kwalificatie, kerntaken, werkprocessen. De keuzedeel-leeruitkomsten vormen eigen roots, om dezelfde reden als hierboven.

De bottom-up-optelling sluit alleen **binnen** de kwalificatiekader-tak. Op kwalificatieniveau staat 4800 SBU terwijl de drie kerntaken optellen tot 4080; het verschil is de keuzedeelruimte van 720 SBU, die per ontwerp geen eigen leeruitkomst heeft omdat pas bij de keuze duidelijk wordt welke leeruitkomsten erin vallen.

#### 5.53.2 Voorbeeld onderwijsaanbod

Leerroute 1. De `specificatieVerwijzing`-uuid's komen uit de [voorbeeld onderwijsspecificatie](#5531-voorbeeld-onderwijsspecificatie).

```json
{
  "aanbodInstanties": [
    {
      "id": "7aa6609f-1d1b-471a-a0f8-beae490d31b5",
      "aanbodType": "opleidingsaanbod",
      "versie": "0.1.0",
      "bovenliggendAanbodId": null,
      "specificatieVerwijzing": { "specificatieId": "79736830-1c5c-470f-b2c2-005029c96733", "versie": "0.1.0" },
      "naam": "Apothekersassistent, cohort 2026",
      "status": "gepland",
      "knelpunten": [],
      "cohort": "2026",
      "periode": { "start": "2026-09-01", "eind": "2029-07-15" },
      "uitvoerendTeamId": "d9561371-5ece-482d-a675-a076e63f980f"
    },
    {
      "id": "8c494250-b67a-4666-a762-6f9ec1e70aff",
      "aanbodType": "opleidingsprogramma-aanbod",
      "versie": "0.1.0",
      "bovenliggendAanbodId": "7aa6609f-1d1b-471a-a0f8-beae490d31b5",
      "specificatieVerwijzing": { "specificatieId": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7", "versie": "0.1.0" },
      "naam": "Regulier BOL, cohort 2026",
      "status": "gepland",
      "minAantalStudenten": 18,
      "maxAantalStudenten": 120,
      "periode": { "start": "2026-09-01", "eind": "2029-07-15" },
      "uitvoerendTeamId": "d9561371-5ece-482d-a675-a076e63f980f"
    },
    {
      "id": "04af26e6-96be-480a-8413-87a128164681",
      "aanbodType": "onderwijseenheid-aanbod",
      "versie": "0.1.0",
      "bovenliggendAanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
      "specificatieVerwijzing": { "specificatieId": "402c2342-d897-4df4-a667-7fc5bd930944", "versie": "0.1.0" },
      "naam": "Biedt farmaceutische patiëntenzorg, leerjaar 1-2",
      "status": "gepland",
      "periode": { "start": "2026-09-01", "eind": "2028-07-15" },
      "locatieId": "59807057-a6f1-473b-9084-114644557a68"
    },
    {
      "id": "04070a96-01e0-4958-9f7e-69b429c72eec",
      "aanbodType": "leergelegenheid",
      "versie": "0.1.0",
      "bovenliggendAanbodId": "04af26e6-96be-480a-8413-87a128164681",
      "specificatieVerwijzing": { "specificatieId": "327c8263-3516-4b5a-8d57-c16241ec008d", "versie": "0.1.0" },
      "naam": "Neemt de zorg-/adviesvraag in behandeling, periode 1",
      "status": "gepland",
      "periode": { "start": "2026-09-01", "eind": "2026-11-13" },
      "locatieId": "cfe4ae31-d8d1-40f8-9d62-eda917fefbd3",
      "uitvoerendTeamId": "d9561371-5ece-482d-a675-a076e63f980f",
      "groepen": [
        { "id": "13cc9125-6f0d-4faf-b483-9f0e4102790e", "naam": "APO26-1A", "capaciteit": 30 },
        { "id": "93937bfe-4e4a-4f6a-9d5b-2754613aa2df", "naam": "APO26-1B", "capaciteit": 30 }
      ]
    },
    {
      "id": "d18dd9d1-24f2-43c0-b6aa-0090953ac965",
      "aanbodType": "onderwijseenheid-aanbod",
      "versie": "0.1.0",
      "bovenliggendAanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
      "specificatieVerwijzing": { "specificatieId": "20f1099a-949f-40b8-b893-1aa5bfea3f4c", "versie": "0.1.0" },
      "naam": "Keuzedeel Ruimtelijk inzicht, periode 3, Utrecht",
      "status": "gepland",
      "periode": { "start": "2027-02-01", "eind": "2027-04-16" },
      "locatieId": "59807057-a6f1-473b-9084-114644557a68",
      "uitvoerendTeamId": "d9561371-5ece-482d-a675-a076e63f980f",
      "groepen": [
        { "id": "9c6dac69-845a-49d8-b3a5-f7a07cfbee5a", "naam": "KD-RI-27-P3-UTR", "capaciteit": 25 }
      ]
    }
  ],
  "locaties": [
    {
      "id": "6293d6a9-51b4-4983-b652-11d784a32aa9",
      "locatieType": "campus",
      "naam": "Campus Utrecht Zorg",
      "valtBinnenLocatieId": null,
      "adres": { "straat": "Zorglaan", "huisnummer": "1", "postcode": "3500 AA", "plaats": "Utrecht", "land": "NL" },
      "geolocatie": { "breedtegraad": 52.0907, "lengtegraad": 5.1214 }
    },
    {
      "id": "59807057-a6f1-473b-9084-114644557a68",
      "locatieType": "vestiging",
      "naam": "Hoofdlocatie Utrecht",
      "valtBinnenLocatieId": "6293d6a9-51b4-4983-b652-11d784a32aa9",
      "codes": [ { "codeType": "vestigingscode", "code": "UTR-01" } ]
    },
    {
      "id": "cfe4ae31-d8d1-40f8-9d62-eda917fefbd3",
      "locatieType": "ruimte",
      "naam": "Praktijklokaal farmacie 2.14",
      "valtBinnenLocatieId": "59807057-a6f1-473b-9084-114644557a68",
      "verdieping": "2",
      "vleugel": "B"
    },
    {
      "id": "7ea1af8f-fbac-4fac-891b-8cb7d85af376",
      "locatieType": "virtueel",
      "naam": "Online leeromgeving",
      "valtBinnenLocatieId": null,
      "url": "https://leren.instelling.nl"
    }
  ],
  "organisatieEenheden": [
    {
      "id": "2f1bd932-e862-4b27-9dec-cc1245c1c1c2",
      "eenheidType": "instelling",
      "naam": "ROC Voorbeeld",
      "bovenliggendeEenheidId": null
    },
    {
      "id": "2b76d57f-ab53-4e37-b40a-80d15bc77bc5",
      "eenheidType": "sector",
      "naam": "Sector Zorg en Welzijn",
      "bovenliggendeEenheidId": "2f1bd932-e862-4b27-9dec-cc1245c1c1c2"
    },
    {
      "id": "d9561371-5ece-482d-a675-a076e63f980f",
      "eenheidType": "onderwijsteam",
      "naam": "Onderwijsteam Farmacie",
      "bovenliggendeEenheidId": "2b76d57f-ab53-4e37-b40a-80d15bc77bc5",
      "professionalIds": ["a821c012-0ed7-4a40-9866-bfac43749342", "51842a28-426b-4edb-b028-1ef7298c4fa2"]
    }
  ]
}
```

Loopt de planning vast, dan bestaat de instantie wel maar draagt die status en knelpunten. Zie het faalpad in de [Planning niet gelukt melden](../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/opleidingsaanbod-aanmaken.md#planning-niet-gelukt-melden):

```json
{
  "aanbodInstanties": [
    {
      "id": "7aa6609f-1d1b-471a-a0f8-beae490d31b5",
      "aanbodType": "opleidingsaanbod",
      "versie": "0.1.0",
      "bovenliggendAanbodId": null,
      "specificatieVerwijzing": { "specificatieId": "79736830-1c5c-470f-b2c2-005029c96733", "versie": "0.1.0" },
      "naam": "Apothekersassistent, cohort 2026",
      "status": "nietRealiseerbaar",
      "knelpunten": [
        { "code": "expertiseTekort", "omschrijving": "Geen docent beschikbaar met expertiseprofiel farmaceutische zorg voor 4 parallelle groepen.", "betrokkenSpecificatieIds": ["402c2342-d897-4df4-a667-7fc5bd930944"] }
      ]
    }
  ]
}
```

#### 5.53.3 Voorbeeld resultaatstructuur en examenplan

```json
{
  "onderwijsspecificaties": [
    {
      "id": "08b4656d-27ec-4175-8c1b-1f1d51780785",
      "specificatieType": "examenplanspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": null,
      "geldtVoor": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7",
      "leeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4",
      "leeruitkomst": { "type": "kwalificatie", "code": "27141" },
      "naam": "Examenplan Apothekersassistent",
      "omschrijving": "Summatieve resultaatstructuur voor de kwalificatie 27141, leerweg BOL, doelgroep regulier.",
      "aggregatie": "allenVoldoende",
      "resultaatmodel": { "schaal": "voldoende-onvoldoende" },
      "status": "concept",
      "geldigVanaf": "2026-09-01",
      "geldigTot": null,
      "manifest": [
        { "specificatieId": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7", "versie": "0.1.0", "relatie": "referentie" },
        { "specificatieId": "0512c773-9c1b-42c4-ae0d-9af8554f2462", "versie": "0.1.0", "relatie": "onderdeel" },
        { "specificatieId": "aa15c5d9-133e-4976-9154-d2f6f9e7ad7c", "versie": "0.1.0", "relatie": "onderdeel" },
        { "specificatieId": "3c248e38-504c-4505-b0b8-d860d7b14919", "versie": "0.1.0", "relatie": "onderdeel" },
        { "specificatieId": "df0d3e50-c7c3-416e-b694-12fe5791eb7c", "versie": "0.1.0", "relatie": "onderdeel" }
      ]
    },
    {
      "id": "0512c773-9c1b-42c4-ae0d-9af8554f2462",
      "specificatieType": "resultaateenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "08b4656d-27ec-4175-8c1b-1f1d51780785",
      "leeruitkomstId": "12301838-92d4-4040-aea2-050bb131ceb7",
      "leeruitkomst": { "type": "kerntaak", "code": "B1-K1" },
      "beoordeelt": "402c2342-d897-4df4-a667-7fc5bd930944",
      "naam": "Resultaat kerntaak B1-K1, biedt farmaceutische patientenzorg",
      "weging": 1,
      "aggregatie": "gewogenGemiddelde",
      "resultaatmodel": { "schaal": "cijfer-1-10", "cesuur": 5.5, "decimalen": 1 },
      "verplicht": true,
      "status": "concept",
      "manifest": [
        { "specificatieId": "941f180d-b0af-4933-a580-6ab654dfadda", "versie": "0.1.0", "relatie": "onderdeel" },
        { "specificatieId": "b5dcc33e-681f-4c7e-ab9a-f65c745c855c", "versie": "0.1.0", "relatie": "onderdeel" },
        { "specificatieId": "f004ba43-1e0b-4b8f-a677-0644ce29f4ea", "versie": "0.1.0", "relatie": "onderdeel" }
      ]
    },
    {
      "id": "aa15c5d9-133e-4976-9154-d2f6f9e7ad7c",
      "specificatieType": "resultaateenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "08b4656d-27ec-4175-8c1b-1f1d51780785",
      "leeruitkomstId": "bedb4c31-b818-491c-8227-9b32146a3363",
      "leeruitkomst": { "type": "kerntaak", "code": "B1-K2" },
      "beoordeelt": "aa0a8af1-d383-4981-8a0f-6ec2ba4e6283",
      "naam": "Resultaat kerntaak B1-K2, voert logistieke taken uit in de apotheek",
      "weging": 1,
      "aggregatie": "gewogenGemiddelde",
      "resultaatmodel": { "schaal": "cijfer-1-10", "cesuur": 5.5, "decimalen": 1 },
      "verplicht": true,
      "status": "concept",
      "manifest": [
        { "specificatieId": "a1215600-e8c2-4fda-b3a5-be6adb433b71", "versie": "0.1.0", "relatie": "onderdeel" }
      ]
    },
    {
      "id": "3c248e38-504c-4505-b0b8-d860d7b14919",
      "specificatieType": "resultaateenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "08b4656d-27ec-4175-8c1b-1f1d51780785",
      "leeruitkomstId": "8b085118-ff81-4639-9152-ed2e447db2db",
      "leeruitkomst": { "type": "kerntaak", "code": "B1-K3" },
      "beoordeelt": "f686a286-d555-4eda-bd22-001c5b60e4dc",
      "naam": "Resultaat kerntaak B1-K3, werkt mee aan kwaliteit en deskundigheid",
      "weging": 1,
      "aggregatie": "gewogenGemiddelde",
      "resultaatmodel": { "schaal": "cijfer-1-10", "cesuur": 5.5, "decimalen": 1 },
      "verplicht": true,
      "status": "concept",
      "manifest": [
        { "specificatieId": "7fb3ffd3-621f-4d21-aec2-a1a2e58b7449", "versie": "0.1.0", "relatie": "onderdeel" }
      ]
    },
    {
      "id": "df0d3e50-c7c3-416e-b694-12fe5791eb7c",
      "specificatieType": "resultaateenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "08b4656d-27ec-4175-8c1b-1f1d51780785",
      "beoordeelt": "fb5be5ae-faa0-4b4b-8085-474fce9aae08",
      "naam": "Resultaat keuzedelen",
      "omschrijving": "Welke keuzedeelresultaten meetellen staat in de ruleset, niet in deze specificatie.",
      "weging": 1,
      "aggregatie": "minimaalAantal",
      "resultaatmodel": { "schaal": "voldoende-onvoldoende" },
      "verplicht": true,
      "status": "concept",
      "regelsetVerwijzingen": ["132f165a-973c-41c2-98df-e58d4ca6d7eb"]
    },
    {
      "id": "941f180d-b0af-4933-a580-6ab654dfadda",
      "specificatieType": "toetsonderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "0512c773-9c1b-42c4-ae0d-9af8554f2462",
      "leeruitkomstId": "12301838-92d4-4040-aea2-050bb131ceb7",
      "leeruitkomst": { "type": "kerntaak", "code": "B1-K1" },
      "naam": "Proeve van bekwaamheid farmaceutische patientenzorg",
      "aard": "summatief",
      "toetsvorm": "proeveVanBekwaamheid",
      "weging": 2,
      "resultaatmodel": { "schaal": "cijfer-1-10", "cesuur": 5.5, "decimalen": 1 },
      "verplicht": true,
      "status": "concept"
    },
    {
      "id": "b5dcc33e-681f-4c7e-ab9a-f65c745c855c",
      "specificatieType": "toetsonderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "0512c773-9c1b-42c4-ae0d-9af8554f2462",
      "leeruitkomstId": "0ffa279f-c595-49d7-b033-c91f66d18bb1",
      "leeruitkomst": { "type": "werkproces", "code": "B1-K1-W2" },
      "naam": "Kennistoets medicatiebewaking",
      "aard": "summatief",
      "toetsvorm": "kennistoets",
      "weging": 1,
      "resultaatmodel": { "schaal": "cijfer-1-10", "cesuur": 5.5, "decimalen": 1 },
      "verplicht": true,
      "status": "concept"
    },
    {
      "id": "f004ba43-1e0b-4b8f-a677-0644ce29f4ea",
      "specificatieType": "toetsonderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "0512c773-9c1b-42c4-ae0d-9af8554f2462",
      "leeruitkomstId": "78f25d62-9fd4-45c4-aa04-3d22f59213f5",
      "leeruitkomst": { "type": "werkproces", "code": "B1-K1-W1" },
      "naam": "Formatieve voortgangstoets zorg- en adviesvraag",
      "aard": "formatief",
      "toetsvorm": "criteriumgesprek",
      "weging": 0,
      "resultaatmodel": { "schaal": "voldoende-onvoldoende" },
      "verplicht": false,
      "status": "concept"
    },
    {
      "id": "a1215600-e8c2-4fda-b3a5-be6adb433b71",
      "specificatieType": "toetsonderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "aa15c5d9-133e-4976-9154-d2f6f9e7ad7c",
      "leeruitkomstId": "bedb4c31-b818-491c-8227-9b32146a3363",
      "leeruitkomst": { "type": "kerntaak", "code": "B1-K2" },
      "naam": "Praktijkopdracht logistiek in de apotheek",
      "aard": "summatief",
      "toetsvorm": "praktijkopdracht",
      "weging": 1,
      "resultaatmodel": { "schaal": "cijfer-1-10", "cesuur": 5.5, "decimalen": 1 },
      "verplicht": true,
      "status": "concept"
    },
    {
      "id": "7fb3ffd3-621f-4d21-aec2-a1a2e58b7449",
      "specificatieType": "toetsonderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "3c248e38-504c-4505-b0b8-d860d7b14919",
      "leeruitkomstId": "8b085118-ff81-4639-9152-ed2e447db2db",
      "leeruitkomst": { "type": "kerntaak", "code": "B1-K3" },
      "naam": "Portfolio professioneel handelen en samenwerken",
      "aard": "summatief",
      "toetsvorm": "portfolio",
      "weging": 1,
      "resultaatmodel": { "schaal": "cijfer-1-10", "cesuur": 5.5, "decimalen": 1 },
      "verplicht": true,
      "status": "concept"
    }
  ],
  "regelsets": [
    {
      "id": "132f165a-973c-41c2-98df-e58d4ca6d7eb",
      "versie": "0.1.0",
      "naam": "Meetellende keuzedeelresultaten Apothekersassistent",
      "omschrijving": "Bepaalt welke keuzedeelresultaten meetellen voor het diploma. De regelstructuur wordt in een aparte uitwerking behandeld; onderstaande regels zijn indicatief.",
      "vanToepassingOp": "df0d3e50-c7c3-416e-b694-12fe5791eb7c",
      "regels": [
        { "type": "minimaleStudielast", "waarde": 720, "eenheid": "SBU", "bron": "fb5be5ae-faa0-4b4b-8085-474fce9aae08" },
        { "type": "resultaatEis", "bereik": "elk gekozen keuzedeel", "eis": "voldoende" }
      ]
    }
  ]
}
```

**Hoe de weging doorwerkt.** Binnen kerntaak B1-K1 telt de proeve twee keer zo zwaar als de kennistoets (weging 2 tegen 1); de formatieve toets telt niet mee (weging 0). Het gewogen gemiddelde levert een cijfer met cesuur 5.5. Op examenplanniveau geldt `allenVoldoende`: alle vier de resultaateenheden moeten voldoende zijn voor het diploma.

De resultaateenheid Keuzedelen heeft geen toetsonderdelen onder zich: welke keuzedeelresultaten meetellen bepaalt de regelset, niet de structuur. Dat is het mechanisme waarmee een examenplan keuzes kan verwerken die nog niet bestonden toen het werd vastgesteld.

#### 5.53.4 Voorbeeld innameuitkomst

De onderwijscatalogus heeft een levering in [Specificatie ter vaststelling aanbieden](../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/specificatie-ter-vaststelling-aanbieden.md) aangenomen, rekent de studielast na en keurt af: de onderdelen van een onderwijseenheid tellen niet op naar de eenheid. De specificatie-id's komen uit de [voorbeeld onderwijsspecificatie](#5531-voorbeeld-onderwijsspecificatie). De `locatie` is een JSON Pointer in de aangeleverde lading. Schema [intake-outcome.json](schemas/intake-outcome.json); een bevinding volgt [intake-finding.json](schemas/intake-finding.json).

```json
{
  "leveringId": "d6d15731-fb31-4627-b51f-090a1e01be7b",
  "status": "afgekeurd",
  "specificatieVerwijzing": {
    "specificatieId": "79736830-1c5c-470f-b2c2-005029c96733",
    "versie": "0.1.0"
  },
  "bevindingen": [
    {
      "code": "studielastTeltNietOp",
      "omschrijving": "De onderdelen van Blok B1-K1 tellen op naar 600 SBU, terwijl de eenheid 2000 SBU draagt.",
      "locatie": "/onderwijsspecificaties/3/studielast",
      "betrokkenSpecificatieIds": [
        "402c2342-d897-4df4-a667-7fc5bd930944",
        "327c8263-3516-4b5a-8d57-c16241ec008d"
      ],
      "verwachteWaarde": "2000 SBU",
      "aangetroffenWaarde": "600 SBU"
    }
  ],
  "eventId": "e432bfdb-b64f-4f0c-b56c-4b1a87ba2a7d"
}
```

Bij `gelukt` vervallen de bevindingen en draagt `specificatieVerwijzing` de identiteit en de versie die de catalogus heeft toegekend.

#### 5.53.5 Voorbeeld innameafkeuring

Dezelfde aanlevering, nu gehouden bij de poort: een leeruitkomst waarnaar de lading verwijst, staat niet in de lading en niet bij de catalogus. Er ontstaat geen levering, dus ook geen leverings-id. Schema [intake-rejection.json](schemas/intake-rejection.json).

```json
{
  "specificatieVerwijzing": {
    "specificatieId": "79736830-1c5c-470f-b2c2-005029c96733",
    "versie": "0.1.0"
  },
  "bevindingen": [
    {
      "code": "leeruitkomstOnbekend",
      "omschrijving": "De leeruitkomst op kerntaakniveau ontbreekt in leeruitkomsten en bij de catalogus.",
      "locatie": "/onderwijsspecificaties/3/leeruitkomstId",
      "betrokkenSpecificatieIds": [
        "402c2342-d897-4df4-a667-7fc5bd930944"
      ],
      "aangetroffenWaarde": "12301838-92d4-4040-aea2-050bb131ceb7"
    }
  ]
}
```

#### 5.53.6 Voorbeeld onderwijsontwerp

De uitvoeringskenmerken die de onderwijscatalogus in [Onderwijsontwerp ophalen](../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/onderwijsontwerp-ophalen.md) bij de curriculum-ontwerptool ophaalt, op een onderwijseenheid en een leeronderdeel uit de [voorbeeld onderwijsspecificatie](#5531-voorbeeld-onderwijsspecificatie). De payload valideert tegen [education-specification.json](schemas/education-specification.json) en tegen de overlay [education-design.json](schemas/education-design.json). Het ontwerp verhoogt de versie van de specificaties van `0.1.0` naar `0.2.0`: de identiteit blijft, de kenmerken komen erbij. Een leeronderdeel verwijst naar een ruimtetype, een expertiseprofiel en een leermiddelgroep, die naast de specificaties staan.

```json
{
  "onderwijsspecificaties": [
    {
      "id": "402c2342-d897-4df4-a667-7fc5bd930944",
      "specificatieType": "onderwijseenheidspecificatie",
      "versie": "0.2.0",
      "bovenliggendSpecificatieId": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7",
      "leeruitkomstId": "12301838-92d4-4040-aea2-050bb131ceb7",
      "naam": "Blok B1-K1",
      "studielast": {
        "waarde": 2000,
        "eenheid": "SBU"
      },
      "onderwijsvorm": "simulatie",
      "onderwijslocatieType": "skillslab",
      "expertiseprofielIds": [
        "8e1dcda7-ef4e-45d0-931a-e47c3c77ddef"
      ],
      "toelichting": "Simulatie in de leerapotheek, theorie ondersteunend"
    },
    {
      "id": "327c8263-3516-4b5a-8d57-c16241ec008d",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.2.0",
      "bovenliggendSpecificatieId": "402c2342-d897-4df4-a667-7fc5bd930944",
      "leeruitkomstId": "78f25d62-9fd4-45c4-aa04-3d22f59213f5",
      "naam": "Baliegesprekken 101",
      "studielast": {
        "waarde": 600,
        "eenheid": "SBU"
      },
      "tijdsverdelingen": [
        {
          "tijdsverdeling": "BOT",
          "omvang": {
            "waarde": 300,
            "eenheid": "SBU"
          }
        },
        {
          "tijdsverdeling": "OOT",
          "omvang": {
            "waarde": 300,
            "eenheid": "SBU"
          }
        }
      ],
      "onderwijsvorm": "simulatie",
      "onderwijslocatieType": "skillslab",
      "expertiseprofielIds": [
        "8e1dcda7-ef4e-45d0-931a-e47c3c77ddef"
      ],
      "leermiddelgroepIds": [
        "7f220267-c1ec-4052-bfc0-fe6517f6f820"
      ],
      "toelichting": "Balie-simulatie in het skillslab, theorie ondersteunend"
    }
  ],
  "onderwijslocatieTypen": [
    {
      "code": "skillslab",
      "naam": "Skillslab met baliesimulatie",
      "capaciteit": 24,
      "kenmerken": [
        "balie-opstelling",
        "receptenlijnsysteem"
      ],
      "locatieIds": [
        "59807057-a6f1-473b-9084-114644557a68"
      ]
    }
  ],
  "expertiseprofielen": [
    {
      "id": "8e1dcda7-ef4e-45d0-931a-e47c3c77ddef",
      "naam": "Apothekersassistent-docent met baliepraktijk",
      "rol": "docent",
      "organisatieEenheidId": "d9561371-5ece-482d-a675-a076e63f980f",
      "competenties": [
        {
          "type": "vaardigheid",
          "naam": "Didactische en communicatieve vaardigheden",
          "kader": "competentnl",
          "niveau": "laag 2"
        },
        {
          "type": "kennis",
          "naam": "Farmacie",
          "kader": "isced-f",
          "code": "0916"
        }
      ]
    }
  ],
  "leermiddelgroepen": [
    {
      "id": "7f220267-c1ec-4052-bfc0-fe6517f6f820",
      "versie": "0.1.0",
      "naam": "Leermiddelen voor de baliesimulatie",
      "doel": "onderwijs",
      "leermiddelen": [
        "apotheekbalie-opstelling",
        "receptenlijnsysteem",
        "oefenmedicatie"
      ]
    }
  ]
}
```

#### 5.53.7 Voorbeeld verzoek tot aanbod

De planopgave voor een cohort, met de verwachte instroom erbij. Het verzoek draagt een eigen id, zodat de catalogus haar aanvraag kan terugvinden. Schema [offering-request.json](schemas/offering-request.json).

```json
{
  "verzoekId": "7ec74caa-0b5a-4de7-bf69-04415a02f214",
  "specificatieVerwijzing": {
    "specificatieId": "79736830-1c5c-470f-b2c2-005029c96733",
    "versie": "0.1.0"
  },
  "naam": "Planopgave Apothekersassistent, cohort 2026",
  "cohort": "2026",
  "aanvraagmoment": "2025-04-01",
  "verwachteInstroom": 48
}
```

#### 5.53.8 Voorbeeld aanmeldbaar aanbod

Wat de onderwijscatalogus in [Inschrijfbaar aanbod ontsluiten](../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/inschrijfbaar-aanbod-ontsluiten.md) levert: het opleidingsaanbod en het opleidingsprogramma-aanbod uit het [voorbeeld onderwijsaanbod](#5532-voorbeeld-onderwijsaanbod), met het aanmeldvenster, de capaciteit en de herkomst in het kwalificatiekader. Groepen, knelpunten en de lagen onder het opleidingsprogramma-aanbod blijven bij de catalogus. Schema [offering-open-for-application.json](schemas/offering-open-for-application.json).

```json
{
  "aanbodInstanties": [
    {
      "id": "7aa6609f-1d1b-471a-a0f8-beae490d31b5",
      "aanbodType": "opleidingsaanbod",
      "versie": "0.1.0",
      "bovenliggendAanbodId": null,
      "specificatieVerwijzing": {
        "specificatieId": "79736830-1c5c-470f-b2c2-005029c96733",
        "versie": "0.1.0"
      },
      "naam": "Apothekersassistent 2026",
      "status": "aanmeldbaar",
      "cohort": "2026",
      "periode": {
        "start": "2026-09-01",
        "eind": "2029-07-15"
      },
      "uitersteInschrijfdatum": "2026-08-01",
      "maxAantalStudenten": 48,
      "bron": [
        {
          "standaard": "sbb-kwalificatiekader",
          "type": "kwalificatiedossier",
          "code": "23450"
        },
        {
          "standaard": "sbb-kwalificatiekader",
          "type": "kwalificatie",
          "code": "27141"
        }
      ]
    },
    {
      "id": "8c494250-b67a-4666-a762-6f9ec1e70aff",
      "aanbodType": "opleidingsprogramma-aanbod",
      "versie": "0.1.0",
      "bovenliggendAanbodId": "7aa6609f-1d1b-471a-a0f8-beae490d31b5",
      "specificatieVerwijzing": {
        "specificatieId": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7",
        "versie": "0.1.0"
      },
      "naam": "Regulier BOL 2026",
      "status": "aanmeldbaar",
      "cohort": "2026",
      "periode": {
        "start": "2026-09-01",
        "eind": "2029-07-15"
      },
      "aanmeldvenster": {
        "start": "2025-10-01",
        "eind": "2026-08-01"
      },
      "minAantalStudenten": 24,
      "maxAantalStudenten": 48,
      "locatieId": "59807057-a6f1-473b-9084-114644557a68",
      "uitvoerendTeamId": "d9561371-5ece-482d-a675-a076e63f980f"
    }
  ],
  "locaties": [
    {
      "id": "59807057-a6f1-473b-9084-114644557a68",
      "locatieType": "vestiging",
      "naam": "Hoofdlocatie Utrecht",
      "valtBinnenLocatieId": null,
      "codes": [
        {
          "codeType": "vestigingscode",
          "code": "UTR-01"
        }
      ]
    }
  ],
  "organisatieEenheden": [
    {
      "id": "6132ece6-d75e-4e80-81ce-91ab7448794d",
      "eenheidType": "instelling",
      "naam": "ROC Leren Zonder Drempels",
      "bovenliggendeEenheidId": null
    },
    {
      "id": "d9561371-5ece-482d-a675-a076e63f980f",
      "eenheidType": "onderwijsteam",
      "naam": "Onderwijsteam Farmacie",
      "bovenliggendeEenheidId": "6132ece6-d75e-4e80-81ce-91ab7448794d"
    }
  ]
}
```

#### 5.53.9 Voorbeeld aanbod-status-gewijzigd

De melding die aan het ophalen voorafgaat: het opleidingsprogramma-aanbod gaat van `gepland` naar `aanmeldbaar`. Schema [offering-status-changed.json](schemas/offering-status-changed.json).

```json
{
  "aanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
  "versie": "0.1.0",
  "aanbodType": "opleidingsprogramma-aanbod",
  "specificatieVerwijzing": {
    "specificatieId": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7",
    "versie": "0.1.0"
  },
  "oudeStatus": "gepland",
  "nieuweStatus": "aanmeldbaar",
  "cohort": "2026"
}
```

#### 5.53.10 Voorbeeld onderwijsaanbod-delta

Het aanmeldvenster van het opleidingsprogramma-aanbod sluit eerder, en het aanbod krijgt versie `0.2.0`. De paden wijzen in het [aanmeldbare aanbod](#5538-voorbeeld-aanmeldbaar-aanbod). Schema [education-offering-delta.json](schemas/education-offering-delta.json).

```json
[
  {
    "op": "replace",
    "path": "/aanbodInstanties/1/aanmeldvenster/eind",
    "value": "2026-06-01"
  },
  {
    "op": "replace",
    "path": "/aanbodInstanties/1/versie",
    "value": "0.2.0"
  }
]
```

#### 5.53.11 Voorbeeld inrichtingsstatus

Het studentinformatiesysteem meldt dat het de inrichting op het aanmeldbare aanbod niet kon maken, met de reden erbij. Schema [arrangement-status.json](schemas/arrangement-status.json).

```json
{
  "status": "nietIngericht",
  "aanbodVerwijzing": {
    "aanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
    "versie": "0.1.0"
  },
  "specificatieVerwijzing": {
    "specificatieId": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7",
    "versie": "0.1.0"
  },
  "reden": "De resultaatstructuur achter specificatie 7ae25c1e staat bij de kernregistratie nog niet ingericht"
}
```

#### 5.53.12 Voorbeeld verwerkingsstatus van aanbod

Een afnemer van het aanmeldbare aanbod keurt het aanbod af, met de reden erbij. Schema [offering-processing-status.json](schemas/offering-processing-status.json).

```json
{
  "status": "afgekeurd",
  "aanbodVerwijzing": {
    "aanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
    "versie": "0.1.0"
  },
  "reden": "De vestigingscode UTR-01 staat niet bij deze instelling in het Register Instellingen en Opleidingen"
}
```

#### 5.53.13 Voorbeeld aanmelding

De voorziening voor centraal aanmelden levert de aanmelding van Jochem aan bij de kernregistratie, op het opleidingsprogramma-aanbod Regulier BOL 2026 uit het [voorbeeld aanmeldbaar aanbod](#5538-voorbeeld-aanmeldbaar-aanbod). Het id en de toestand `aangemeld` kent de kernregistratie bij aanname toe, dus die ontbreken hier. Schema [application.json](schemas/application.json).

```json
{
  "externeAanmeldingId": "CA-2026-0041872",
  "aangemeldOp": "2026-04-14T09:21:00Z",
  "persoon": {
    "persoonsidentificatie": "b1f0c7d2-5a84-4e3b-9f61-2c7d8e45a013",
    "voornaam": "Jochem",
    "achternaam": "de Vries",
    "geboortedatum": "2009-02-11"
  },
  "opleidingsprogrammaAanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
  "opleidingsprogrammaAanbodVersie": "0.1.0"
}
```

#### 5.53.14 Voorbeeld verbintenissen

Wat de kernregistratie het studentkeuzesysteem en de leeromgeving laat ophalen nadat de aanmelding een inschrijving is geworden: Jochem als student, met zijn bekostigde verbintenissen op het opleidingsaanbod en het opleidingsprogramma-aanbod, beide `ingeschreven`. De verbintenissen staan plat met een verwijzing naar hun bovenliggende verbintenis, en die op het programma noemt de groep uit het [voorbeeld plaatsingsgroepen](#55316-voorbeeld-plaatsingsgroepen). Schema [offering-association.json](schemas/offering-association.json).

```json
{
  "opleidingsprogrammaAanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
  "opleidingsprogrammaAanbodVersie": "0.1.0",
  "studenten": [
    {
      "studentId": "c4a2e918-7b36-4d50-8e29-1f6b3a97d824",
      "persoonsidentificatie": "b1f0c7d2-5a84-4e3b-9f61-2c7d8e45a013",
      "voornaam": "Jochem",
      "achternaam": "de Vries"
    }
  ],
  "verbintenissen": [
    {
      "verbintenisId": "e2c58f74-1d93-4b06-a7e5-8c4d9b31f206",
      "verbintenisType": "opleiding-aanbod-verbintenis",
      "bovenliggendVerbintenisId": null,
      "studentId": "c4a2e918-7b36-4d50-8e29-1f6b3a97d824",
      "aanbodId": "7aa6609f-1d1b-471a-a0f8-beae490d31b5",
      "toestand": "ingeschreven",
      "toestandGewijzigdOp": "2026-06-08T14:02:00Z"
    },
    {
      "verbintenisId": "f9b4d1a8-6e27-4c35-9d80-5a2e7f84c139",
      "verbintenisType": "opleidingsprogramma-aanbod-verbintenis",
      "bovenliggendVerbintenisId": "e2c58f74-1d93-4b06-a7e5-8c4d9b31f206",
      "studentId": "c4a2e918-7b36-4d50-8e29-1f6b3a97d824",
      "aanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
      "toestand": "ingeschreven",
      "toestandGewijzigdOp": "2026-06-08T14:02:00Z",
      "plaatsingsgroepIds": [
        "a3d9e6c5-2f18-4970-8b43-6d1c5e92a748"
      ]
    }
  ]
}
```

#### 5.53.15 Voorbeeld verbintenistoestand-gewijzigd

De melding dat Jochems verbintenis op het opleidingsprogramma-aanbod van `aangemeld` naar `ingeschreven` ging, waarna de afnemer de [verbintenissen](#55314-voorbeeld-verbintenissen) ophaalt. In deze voorbeelden draagt elke melding hetzelfde `eventId`, zodat een toets op idempotentie dezelfde aflevering kan herhalen. Schema [offering-association-changed.json](schemas/offering-association-changed.json).

```json
{
  "eventId": "9f3c2e81-4d7a-4b56-8e30-1c6f5b29d407",
  "verbintenisId": "f9b4d1a8-6e27-4c35-9d80-5a2e7f84c139",
  "verbintenisType": "opleidingsprogramma-aanbod-verbintenis",
  "studentId": "c4a2e918-7b36-4d50-8e29-1f6b3a97d824",
  "opleidingsprogrammaAanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
  "oudeToestand": "aangemeld",
  "nieuweToestand": "ingeschreven",
  "gewijzigdOp": "2026-06-08T14:02:00Z"
}
```

#### 5.53.16 Voorbeeld plaatsingsgroepen

Wat de kernregistratie het planningssysteem laat ophalen: de plaatsingsgroep APO26-1A op het opleidingsprogramma-aanbod, met dertig geplaatste studenten. Van de dertig leden noemt het voorbeeld alleen Jochem, met de verbintenis waarop hij is geplaatst. Schema [placement-group-collection.json](schemas/placement-group-collection.json); een groep volgt [placement-group.json](schemas/placement-group.json).

```json
{
  "plaatsingsgroepen": [
    {
      "id": "a3d9e6c5-2f18-4970-8b43-6d1c5e92a748",
      "naam": "APO26-1A",
      "aanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
      "aanbodVersie": "0.1.0",
      "aantalLeden": 30,
      "leden": [
        {
          "studentId": "c4a2e918-7b36-4d50-8e29-1f6b3a97d824",
          "verbintenisId": "f9b4d1a8-6e27-4c35-9d80-5a2e7f84c139",
          "geplaatstOp": "2026-06-08"
        }
      ]
    }
  ]
}
```

#### 5.53.17 Voorbeeld plaatsingsgroep-gewijzigd

De melding dat Jochem aan APO26-1A is toegevoegd, met de omvang van de groep daarna, zodat het planningssysteem op de aantallen kan besluiten zonder de groep op te halen. Schema [placement-group-changed.json](schemas/placement-group-changed.json).

```json
{
  "eventId": "9f3c2e81-4d7a-4b56-8e30-1c6f5b29d407",
  "plaatsingsgroepId": "a3d9e6c5-2f18-4970-8b43-6d1c5e92a748",
  "wijziging": "studentToegevoegd",
  "studentId": "c4a2e918-7b36-4d50-8e29-1f6b3a97d824",
  "gewijzigdOp": "2026-06-08T14:05:00Z",
  "aantalLeden": 30
}
```

#### 5.53.18 Voorbeeld roosteropdracht

Het planningssysteem levert een leergelegenheid van periode 1 aan bij het roostersysteem, met het lokaaltype en het expertiseprofiel uit het [voorbeeld onderwijsontwerp](#5536-voorbeeld-onderwijsontwerp), het aantal lessen en hun duur, en de twee plaatsingsgroepen die haar afnemen. De groepen staan naast de leergelegenheid en mogen nog leeg zijn. Schema [scheduling-request.json](schemas/scheduling-request.json).

```json
{
  "verzoekId": "da0a666e-04d4-4da4-811b-c22064cf28a1",
  "aanvraagmoment": "2026-06-15T10:00:00Z",
  "periode": {
    "start": "2026-09-01",
    "eind": "2026-11-06"
  },
  "leergelegenheden": [
    {
      "leergelegenheidId": "04070a96-01e0-4958-9f7e-69b429c72eec",
      "naam": "Baliegesprekken 101, periode 1",
      "onderwijseenheidAanbodId": "04af26e6-96be-480a-8413-87a128164681",
      "onderwijslocatieTypeCode": "skillslab",
      "expertiseOfFunctieprofielId": "8e1dcda7-ef4e-45d0-931a-e47c3c77ddef",
      "aantalLesgelegenheden": 8,
      "lesduur": 120,
      "groepIds": [
        "a3d9e6c5-2f18-4970-8b43-6d1c5e92a748",
        "ca26d662-48fc-463d-b9d1-b1957ec3d102"
      ],
      "groepssoort": "plaatsingsgroep"
    }
  ],
  "plaatsingsgroepen": [
    {
      "id": "a3d9e6c5-2f18-4970-8b43-6d1c5e92a748",
      "naam": "APO26-1A",
      "capaciteit": 24
    },
    {
      "id": "ca26d662-48fc-463d-b9d1-b1957ec3d102",
      "naam": "APO26-1B",
      "capaciteit": 24
    }
  ]
}
```

#### 5.53.19 Voorbeeld roosteruitkomst

Wat het roostersysteem op de [roosteropdracht](#55318-voorbeeld-roosteropdracht) terugmeldt: de leergelegenheid staat op `geroosterd`, met de eerste les van de reeks in Simulatieruimte 2.14 en de docent met personeelsnummer 4711. Het lokaaltype uit de opdracht is hier een lokaal geworden. Schema [scheduling-result.json](schemas/scheduling-result.json).

```json
{
  "verzoekId": "da0a666e-04d4-4da4-811b-c22064cf28a1",
  "toestand": "geroosterd",
  "geroosterdOp": "2026-07-02T14:30:00Z",
  "leergelegenheden": [
    {
      "leergelegenheidId": "04070a96-01e0-4958-9f7e-69b429c72eec",
      "status": "geroosterd"
    }
  ],
  "lesgelegenheden": [
    {
      "lesgelegenheidId": "2b47d9e6-5c81-4f03-a95d-8e16b7c43052",
      "leergelegenheidId": "04070a96-01e0-4958-9f7e-69b429c72eec",
      "groepId": "a3d9e6c5-2f18-4970-8b43-6d1c5e92a748",
      "groepssoort": "plaatsingsgroep",
      "aanvangstijdstip": "2026-09-01T09:00:00+02:00",
      "eindtijdstip": "2026-09-01T11:00:00+02:00",
      "onderwijslocatieId": "3c9e1a85-6d72-4b18-8a40-9f25d8e61347",
      "medewerkerIds": [
        "4a2d7f63-1b95-4e80-9c37-5d81a6f29e04"
      ]
    }
  ],
  "locaties": [
    {
      "id": "3c9e1a85-6d72-4b18-8a40-9f25d8e61347",
      "locatieType": "ruimte",
      "naam": "Simulatieruimte 2.14"
    }
  ],
  "medewerkers": [
    {
      "medewerkerId": "4a2d7f63-1b95-4e80-9c37-5d81a6f29e04",
      "personeelsnummer": "4711"
    }
  ]
}
```

#### 5.53.20 Voorbeeld rooster

Het vastgestelde rooster van periode 1 dat het studentkeuzesysteem bij het roostersysteem ophaalt, met de sleutel op het opleidingsprogramma-aanbod in plaats van op de roosteropdracht. Het draagt dezelfde les als de [roosteruitkomst](#55319-voorbeeld-roosteruitkomst), met de naam en het onderwijseenheid-aanbod waaronder de student haar terugziet. Schema [timetable.json](schemas/timetable.json).

```json
{
  "opleidingsprogrammaAanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
  "opleidingsprogrammaAanbodVersie": "0.1.0",
  "periode": {
    "start": "2026-09-01",
    "eind": "2026-11-06"
  },
  "vastgesteldOp": "2026-07-03T14:05:00Z",
  "leergelegenheden": [
    {
      "leergelegenheidId": "04070a96-01e0-4958-9f7e-69b429c72eec",
      "onderwijseenheidAanbodId": "04af26e6-96be-480a-8413-87a128164681",
      "naam": "Baliegesprekken 101, periode 1",
      "status": "geroosterd"
    }
  ],
  "lesgelegenheden": [
    {
      "lesgelegenheidId": "2b47d9e6-5c81-4f03-a95d-8e16b7c43052",
      "leergelegenheidId": "04070a96-01e0-4958-9f7e-69b429c72eec",
      "groepId": "a3d9e6c5-2f18-4970-8b43-6d1c5e92a748",
      "groepssoort": "plaatsingsgroep",
      "aanvangstijdstip": "2026-09-01T09:00:00+02:00",
      "eindtijdstip": "2026-09-01T11:00:00+02:00",
      "onderwijslocatieId": "3c9e1a85-6d72-4b18-8a40-9f25d8e61347",
      "medewerkerIds": [
        "4a2d7f63-1b95-4e80-9c37-5d81a6f29e04"
      ]
    }
  ],
  "locaties": [
    {
      "id": "3c9e1a85-6d72-4b18-8a40-9f25d8e61347",
      "locatieType": "ruimte",
      "naam": "Simulatieruimte 2.14",
      "verdieping": "2"
    }
  ],
  "medewerkers": [
    {
      "medewerkerId": "4a2d7f63-1b95-4e80-9c37-5d81a6f29e04",
      "personeelsnummer": "4711"
    }
  ]
}
```

#### 5.53.21 Voorbeeld geroosterde verbintenis

De verbintenis die bij het roosteren ontstaat: Jochem op de les uit het [voorbeeld rooster](#55320-voorbeeld-rooster), op het niveau `lesgelegenheid` en in de toestand `geroosterd`, onder zijn verbintenis op de leergelegenheid. Hij volgt de les met zijn plaatsingsgroep, dus is de verbintenis niet tijdelijk. Schema [scheduled-enrolment.json](schemas/scheduled-enrolment.json).

```json
{
  "verbintenisId": "7e94a26d-8c13-4f57-b021-3d75e8c4196a",
  "niveau": "lesgelegenheid",
  "bovenliggendVerbintenisId": "084ebac2-6ca8-44fc-b3f9-efca5b7bd1bd",
  "toestand": "geroosterd",
  "toestandGewijzigdOp": "2026-07-03T14:05:00Z",
  "studentId": "c4a2e918-7b36-4d50-8e29-1f6b3a97d824",
  "aanbodId": "2b47d9e6-5c81-4f03-a95d-8e16b7c43052",
  "plaatsingsgroepIds": [
    "a3d9e6c5-2f18-4970-8b43-6d1c5e92a748"
  ],
  "tijdelijk": false
}
```

#### 5.53.22 Voorbeeld rooster-vastgesteld

De melding dat het rooster van periode 1 vaststaat, met de plek waar het studentkeuzesysteem het ophaalt. Met `eventType` `verbintenis-geroosterd` meldt dezelfde vorm dat de verbintenissen op het rooster klaarstaan. Schema [schedule-notification.json](schemas/schedule-notification.json).

```json
{
  "eventId": "9f3c2e81-4d7a-4b56-8e30-1c6f5b29d407",
  "eventType": "rooster-vastgesteld",
  "opgetredenOp": "2026-07-03T14:05:12Z",
  "opleidingsprogrammaAanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
  "periode": {
    "start": "2026-09-01",
    "eind": "2026-11-06"
  },
  "bronUrl": "https://rooster.instelling.nl/geroosterd-aanbod?programmaAanbodId=8c494250-b67a-4666-a762-6f9ec1e70aff&periode=2026-09-01"
}
```

#### 5.53.23 Voorbeeld resultaatstructuur met beoordelingsschalen

De resultaatstructuur die de onderwijscatalogus het studentvolgsysteem laat ophalen, met per resultaateenheid en per toetsonderdeel de schaal waarop het resultaat wordt gegeven. Zonder die schaal kan het studentvolgsysteem een resultaat niet tegen een grens leggen. Schema [result-structure.json](schemas/result-structure.json), met de overlay [assessment-scale.json](schemas/assessment-scale.json).

```json
{
  "onderwijsspecificaties": [
    {
      "id": "08b4656d-27ec-4175-8c1b-1f1d51780785",
      "specificatieType": "examenplanspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": null,
      "geldtVoor": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7",
      "leeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4",
      "leeruitkomst": {
        "type": "kwalificatie",
        "code": "27141"
      },
      "naam": "Resultaatstructuur Apothekersassistent",
      "omschrijving": "Alle kerntaken voldoende, de keuzedeelruimte gevuld en afgerond, en het basisdeel behaald.",
      "aggregatie": "allenVoldoende",
      "resultaatmodel": {
        "schaal": "voldoende-onvoldoende"
      },
      "status": "vastgesteld",
      "geldigVanaf": "2026-09-01",
      "geldigTot": null,
      "manifest": [
        {
          "specificatieId": "0512c773-9c1b-42c4-ae0d-9af8554f2462",
          "versie": "0.1.0",
          "relatie": "onderdeel"
        },
        {
          "specificatieId": "df0d3e50-c7c3-416e-b694-12fe5791eb7c",
          "versie": "0.1.0",
          "relatie": "onderdeel"
        }
      ]
    },
    {
      "id": "0512c773-9c1b-42c4-ae0d-9af8554f2462",
      "specificatieType": "resultaateenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "08b4656d-27ec-4175-8c1b-1f1d51780785",
      "leeruitkomstId": "12301838-92d4-4040-aea2-050bb131ceb7",
      "leeruitkomst": {
        "type": "kerntaak",
        "code": "B1-K1"
      },
      "beoordeelt": "402c2342-d897-4df4-a667-7fc5bd930944",
      "naam": "Resultaat kerntaak B1-K1",
      "weging": 1,
      "aggregatie": "gewogenGemiddelde",
      "resultaatmodel": {
        "schaal": "cijfer-1-10",
        "cesuur": 5.5,
        "decimalen": 1
      },
      "verplicht": true,
      "status": "vastgesteld",
      "manifest": [
        {
          "specificatieId": "941f180d-b0af-4933-a580-6ab654dfadda",
          "versie": "0.1.0",
          "relatie": "onderdeel"
        },
        {
          "specificatieId": "6061f30c-e8fd-44b8-a553-e3078c07dc75",
          "versie": "0.1.0",
          "relatie": "onderdeel"
        },
        {
          "specificatieId": "f004ba43-1e0b-4b8f-a677-0644ce29f4ea",
          "versie": "0.1.0",
          "relatie": "onderdeel"
        }
      ],
      "schaal": {
        "schaalsoort": "voldoendeOnvoldoende",
        "voldoendegrens": "voldoende"
      }
    },
    {
      "id": "941f180d-b0af-4933-a580-6ab654dfadda",
      "specificatieType": "toetsonderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "0512c773-9c1b-42c4-ae0d-9af8554f2462",
      "leeruitkomstId": "12301838-92d4-4040-aea2-050bb131ceb7",
      "leeruitkomst": {
        "type": "kerntaak",
        "code": "B1-K1"
      },
      "naam": "Proeve van bekwaamheid B1-K1",
      "aard": "summatief",
      "toetsvorm": "proeveVanBekwaamheid",
      "weging": 2,
      "resultaatmodel": {
        "schaal": "cijfer-1-10",
        "cesuur": 5.5,
        "decimalen": 1
      },
      "verplicht": true,
      "status": "vastgesteld",
      "schaal": {
        "schaalsoort": "cijfer",
        "voldoendegrens": "5.5",
        "ondergrens": "1.0",
        "bovengrens": "10.0"
      }
    },
    {
      "id": "6061f30c-e8fd-44b8-a553-e3078c07dc75",
      "specificatieType": "toetsonderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "0512c773-9c1b-42c4-ae0d-9af8554f2462",
      "leeruitkomstId": "78f25d62-9fd4-45c4-aa04-3d22f59213f5",
      "leeruitkomst": {
        "type": "werkproces",
        "code": "B1-K1-W1"
      },
      "naam": "Praktijktoets baliegesprek (OSCE)",
      "aard": "summatief",
      "toetsvorm": "praktijkopdracht",
      "weging": 1,
      "resultaatmodel": {
        "schaal": "cijfer-1-10",
        "cesuur": 5.5,
        "decimalen": 1
      },
      "verplicht": true,
      "status": "vastgesteld",
      "schaal": {
        "schaalsoort": "cijfer",
        "voldoendegrens": "5.5",
        "ondergrens": "1.0",
        "bovengrens": "10.0"
      }
    },
    {
      "id": "f004ba43-1e0b-4b8f-a677-0644ce29f4ea",
      "specificatieType": "toetsonderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "0512c773-9c1b-42c4-ae0d-9af8554f2462",
      "leeruitkomstId": "78f25d62-9fd4-45c4-aa04-3d22f59213f5",
      "leeruitkomst": {
        "type": "werkproces",
        "code": "B1-K1-W1"
      },
      "naam": "Formatieve voortgang baliegesprek",
      "aard": "formatief",
      "toetsvorm": "criteriumgesprek",
      "weging": 0,
      "resultaatmodel": {
        "schaal": "voldoende-onvoldoende"
      },
      "verplicht": false,
      "status": "concept",
      "schaal": {
        "schaalsoort": "cijfer",
        "voldoendegrens": "5.5",
        "ondergrens": "1.0",
        "bovengrens": "10.0"
      }
    },
    {
      "id": "df0d3e50-c7c3-416e-b694-12fe5791eb7c",
      "specificatieType": "resultaateenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "08b4656d-27ec-4175-8c1b-1f1d51780785",
      "beoordeelt": "fb5be5ae-faa0-4b4b-8085-474fce9aae08",
      "naam": "Resultaat keuzedelen",
      "omschrijving": "Welke keuzedeelresultaten meetellen staat in de regelset.",
      "weging": 1,
      "aggregatie": "minimaalAantal",
      "resultaatmodel": {
        "schaal": "voldoende-onvoldoende"
      },
      "verplicht": true,
      "status": "vastgesteld",
      "schaal": {
        "schaalsoort": "voldoendeOnvoldoende",
        "voldoendegrens": "voldoende"
      }
    }
  ]
}
```


<!-- pagina-einde -->

### 5.54 Mapping veldnamen

De veldnamen in de [schema's](schemas) zijn vertaald van Nederlands naar Engels (UK). Dit document legt per model vast welke Engelse veldnaam bij welke oorspronkelijke Nederlandse naam hoort, zodat wie de modellen kent vanuit eerdere Nederlandstalige documentatie of werksessies de nieuwe velden kan terugvoeren op de bekende termen.

Elke tabel dekt de velden van één schema. Velden in geneste objecten — de items van een array-eigenschap, of een object onder een eigenschap — staan in een aparte tabel direct daaronder, met een verwijzing naar de eigenschap waar ze bij horen. Vertaald zijn alleen de veldnamen: de sleutels onder `properties` en `required`. Enumeratiewaarden (zoals status- en typewaarden), `$id`, bestandsnamen en de `title`- en `$comment`-velden van de schema's blijven ongewijzigd Nederlands.

#### 5.54.1 Aanbod-referentie — Offering reference

[`offering-reference.json`](schemas/offering-reference.json)

| English (UK) | Nederlands |
|---|---|
| offeringId | aanbodId |
| version | versie |

#### 5.54.2 Aanbod-status-gewijzigd — Offering status changed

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

#### 5.54.3 Aanbodverbintenis — Offering association

[`offering-association.json`](schemas/offering-association.json)

| English (UK) | Nederlands |
|---|---|
| programmeOfferingId | opleidingsprogrammaAanbodId |
| programmeOfferingVersion | opleidingsprogrammaAanbodVersie |
| students | studenten |
| associations | verbintenissen |

Velden per item in `students`:

| English (UK) | Nederlands |
|---|---|
| id | studentId |
| personIdentifier | persoonsidentificatie |
| givenName | voornaam |
| familyName | achternaam |

Velden per item in `associations`:

| English (UK) | Nederlands |
|---|---|
| id | verbintenisId |
| associationType | verbintenisType |
| parentAssociationId | bovenliggendVerbintenisId |
| studentId | studentId |
| offeringId | aanbodId |
| state | toestand |
| stateChangedAt | toestandGewijzigdOp |
| placementGroupIds | plaatsingsgroepIds |

#### 5.54.4 Aanmeldbaar aanbod voor centraal aanmelden — Offering open for application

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

#### 5.54.5 Aanmelding — Application

[`application.json`](schemas/application.json)

| English (UK) | Nederlands |
|---|---|
| id | aanmeldingId |
| externalId | externeAanmeldingId |
| submittedAt | aangemeldOp |
| person | persoon |
| offeringId | opleidingsprogrammaAanbodId |
| offeringVersion | opleidingsprogrammaAanbodVersie |
| state | toestand |

Velden in `person`:

| English (UK) | Nederlands |
|---|---|
| identifier | persoonsidentificatie |
| givenName | voornaam |
| familyName | achternaam |
| dateOfBirth | geboortedatum |

#### 5.54.6 Abonnement — Subscription

[`subscription.json`](schemas/subscription.json)

| English (UK) | Nederlands |
|---|---|
| id | id |
| callbackUrl | callbackUrl |
| events | events |

#### 5.54.7 Adres — Address

[`address.json`](schemas/address.json)

| English (UK) | Nederlands |
|---|---|
| street | straat |
| houseNumber | huisnummer |
| postcode | postcode |
| city | plaats |
| country | land |

#### 5.54.8 Beoordelingsschaal — Assessment scale

[`assessment-scale.json`](schemas/assessment-scale.json)

| English (UK) | Nederlands |
|---|---|
| educationSpecifications | onderwijsspecificaties |

Velden per item in `educationSpecifications`:

| English (UK) | Nederlands |
|---|---|
| scale | schaal |

Velden in `scale`:

| English (UK) | Nederlands |
|---|---|
| type | schaalsoort |
| passingValue | voldoendegrens |
| minimum | ondergrens |
| maximum | bovengrens |

#### 5.54.9 Bron — Source

[`source.json`](schemas/source.json)

| English (UK) | Nederlands |
|---|---|
| standard | standaard |
| type | type |
| code | code |

#### 5.54.10 Code — Code

[`code.json`](schemas/code.json)

| English (UK) | Nederlands |
|---|---|
| codeType | codeType |
| code | code |

#### 5.54.11 Expertise- of functieprofiel — Expertise profile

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

#### 5.54.12 Geolocatie — Geolocation

[`geolocation.json`](schemas/geolocation.json)

| English (UK) | Nederlands |
|---|---|
| latitude | breedtegraad |
| longitude | lengtegraad |

#### 5.54.13 Geroosterd onderwijsaanbod — Scheduled offering

[`scheduled-offering.json`](schemas/scheduled-offering.json)

| English (UK) | Nederlands |
|---|---|
| requestId | verzoekId |
| learningOpportunities | leergelegenheden |
| sessions | lesgelegenheden |
| locations | locaties |
| staff | medewerkers |

Velden per item in `learningOpportunities`:

| English (UK) | Nederlands |
|---|---|
| id | leergelegenheidId |
| status | status |
| bottlenecks | knelpunten |

Velden per item in `sessions`:

| English (UK) | Nederlands |
|---|---|
| id | lesgelegenheidId |
| learningOpportunityId | leergelegenheidId |
| groupId | groepId |
| groupType | groepssoort |
| start | aanvangstijdstip |
| end | eindtijdstip |
| locationId | onderwijslocatieId |
| staffIds | medewerkerIds |

Velden per item in `staff`:

| English (UK) | Nederlands |
|---|---|
| id | medewerkerId |
| personnelNumber | personeelsnummer |
| expertiseProfileIds | expertiseOfFunctieprofielIds |

#### 5.54.14 Geroosterde verbintenis — Scheduled enrolment

[`scheduled-enrolment.json`](schemas/scheduled-enrolment.json)

| English (UK) | Nederlands |
|---|---|
| id | verbintenisId |
| level | niveau |
| parentAssociationId | bovenliggendVerbintenisId |
| state | toestand |
| stateChangedAt | toestandGewijzigdOp |
| studentId | studentId |
| offeringId | aanbodId |
| placementGroupIds | plaatsingsgroepIds |
| temporary | tijdelijk |

#### 5.54.15 Groep — Group

[`group.json`](schemas/group.json)

| English (UK) | Nederlands |
|---|---|
| id | id |
| name | naam |
| capacity | capaciteit |

#### 5.54.16 Innameafkeuring — Intake rejection

[`intake-rejection.json`](schemas/intake-rejection.json)

| English (UK) | Nederlands |
|---|---|
| findings | bevindingen |
| specificationReference | specificatieVerwijzing |

#### 5.54.17 Innamebevinding — Intake finding

[`intake-finding.json`](schemas/intake-finding.json)

| English (UK) | Nederlands |
|---|---|
| code | code |
| description | omschrijving |
| location | locatie |
| involvedSpecificationIds | betrokkenSpecificatieIds |
| expectedValue | verwachteWaarde |
| foundValue | aangetroffenWaarde |

#### 5.54.18 Innameuitkomst — Intake outcome

[`intake-outcome.json`](schemas/intake-outcome.json)

| English (UK) | Nederlands |
|---|---|
| deliveryId | leveringId |
| status | status |
| specificationReference | specificatieVerwijzing |
| findings | bevindingen |
| eventId | eventId |

#### 5.54.19 Inrichtingsstatus — Arrangement status

[`arrangement-status.json`](schemas/arrangement-status.json)

| English (UK) | Nederlands |
|---|---|
| eventId | eventId |
| status | status |
| offeringReference | aanbodVerwijzing |
| specificationReference | specificatieVerwijzing |
| arrangementReference | inrichtingReferentie |
| reason | reden |

#### 5.54.20 Knelpunt — Bottleneck

[`bottleneck.json`](schemas/bottleneck.json)

| English (UK) | Nederlands |
|---|---|
| code | code |
| description | omschrijving |
| involvedSpecificationIds | betrokkenSpecificatieIds |

#### 5.54.21 Leermiddelgroep — Learning resource group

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

#### 5.54.22 Leeruitkomst-aanduiding — Learning outcome designation

[`learning-outcome-designation.json`](schemas/learning-outcome-designation.json)

| English (UK) | Nederlands |
|---|---|
| type | type |
| code | code |

#### 5.54.23 Leeruitkomst — Learning outcome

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

#### 5.54.24 Locatie — Location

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

#### 5.54.25 Manifest-item — Manifest item

[`manifest-item.json`](schemas/manifest-item.json)

| English (UK) | Nederlands |
|---|---|
| specificationId | specificatieId |
| version | versie |
| relation | relatie |

#### 5.54.26 Omvang — Volume

[`volume.json`](schemas/volume.json)

| English (UK) | Nederlands |
|---|---|
| value | waarde |
| unit | eenheid |

#### 5.54.27 Onderwijsaanbod — Education offering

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

#### 5.54.28 Onderwijsaanbod-delta — Education offering delta

[`education-offering-delta.json`](schemas/education-offering-delta.json)

| English (UK) | Nederlands |
|---|---|
| op | op |
| path | path |
| from | from |
| value | value |

#### 5.54.29 Onderwijslocatie type — Room type

[`room-type.json`](schemas/room-type.json)

| English (UK) | Nederlands |
|---|---|
| code | code |
| name | naam |
| description | omschrijving |
| capacity | capaciteit |
| features | kenmerken |
| locationIds | locatieIds |

#### 5.54.30 Onderwijsontwerp — Education design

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

#### 5.54.31 Onderwijsspecificatie-delta — Education specification delta

[`education-specification-delta.json`](schemas/education-specification-delta.json)

| English (UK) | Nederlands |
|---|---|
| op | op |
| path | path |
| from | from |
| value | value |

#### 5.54.32 Onderwijsspecificatie — Education specification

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

#### 5.54.33 OrganisatieEenheid — Organisation unit

[`organisation-unit.json`](schemas/organisation-unit.json)

| English (UK) | Nederlands |
|---|---|
| id | id |
| unitType | eenheidType |
| name | naam |
| parentUnitId | bovenliggendeEenheidId |
| professionalIds | professionalIds |

#### 5.54.34 Periode — Period

[`period.json`](schemas/period.json)

| English (UK) | Nederlands |
|---|---|
| start | start |
| end | eind |

#### 5.54.35 Plaatsingsgroep — Placement group

[`placement-group.json`](schemas/placement-group.json)

| English (UK) | Nederlands |
|---|---|
| id | id |
| name | naam |
| offeringId | aanbodId |
| offeringVersion | aanbodVersie |
| memberCount | aantalLeden |
| members | leden |

Velden per item in `members`:

| English (UK) | Nederlands |
|---|---|
| studentId | studentId |
| associationId | verbintenisId |
| placedOn | geplaatstOp |

#### 5.54.36 Plaatsingsgroep-gewijzigd — Placement group changed

[`placement-group-changed.json`](schemas/placement-group-changed.json)

| English (UK) | Nederlands |
|---|---|
| eventId | eventId |
| placementGroupId | plaatsingsgroepId |
| change | wijziging |
| studentId | studentId |
| changedAt | gewijzigdOp |
| memberCount | aantalLeden |

#### 5.54.37 Plaatsingsgroepen van een aanbod — Placement group collection

[`placement-group-collection.json`](schemas/placement-group-collection.json)

| English (UK) | Nederlands |
|---|---|
| placementGroups | plaatsingsgroepen |

#### 5.54.38 Regelset — Rule set

[`rule-set.json`](schemas/rule-set.json)

| English (UK) | Nederlands |
|---|---|
| id | id |
| version | versie |
| name | naam |
| description | omschrijving |
| appliesTo | vanToepassingOp |
| rules | regels |

#### 5.54.39 Resultaatmodel — Result model

[`result-model.json`](schemas/result-model.json)

| English (UK) | Nederlands |
|---|---|
| scale | schaal |
| passMark | cesuur |
| decimalPlaces | decimalen |

#### 5.54.40 Resultaatstructuur en examenplan — Result structure and exam plan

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

#### 5.54.41 Rooster — Timetable

[`timetable.json`](schemas/timetable.json)

| English (UK) | Nederlands |
|---|---|
| programmeOfferingId | opleidingsprogrammaAanbodId |
| programmeOfferingVersion | opleidingsprogrammaAanbodVersie |
| period | periode |
| determinedAt | vastgesteldOp |
| learningOpportunities | leergelegenheden |
| sessions | lesgelegenheden |
| locations | locaties |
| staff | medewerkers |

Velden per item in `learningOpportunities`:

| English (UK) | Nederlands |
|---|---|
| id | leergelegenheidId |
| courseOfferingId | onderwijseenheidAanbodId |
| name | naam |
| status | status |

Velden per item in `sessions`:

| English (UK) | Nederlands |
|---|---|
| id | lesgelegenheidId |
| learningOpportunityId | leergelegenheidId |
| groupId | groepId |
| groupType | groepssoort |
| start | aanvangstijdstip |
| end | eindtijdstip |
| locationId | onderwijslocatieId |
| staffIds | medewerkerIds |

Velden per item in `staff`:

| English (UK) | Nederlands |
|---|---|
| id | medewerkerId |
| personnelNumber | personeelsnummer |

#### 5.54.42 Roostermelding — Schedule notification

[`schedule-notification.json`](schemas/schedule-notification.json)

| English (UK) | Nederlands |
|---|---|
| eventId | eventId |
| eventType | eventType |
| occurredAt | opgetredenOp |
| programmeOfferingId | opleidingsprogrammaAanbodId |
| period | periode |
| resourceUrl | bronUrl |

#### 5.54.43 Roosteropdracht — Scheduling request

[`scheduling-request.json`](schemas/scheduling-request.json)

| English (UK) | Nederlands |
|---|---|
| requestId | verzoekId |
| requestedAt | aanvraagmoment |
| period | periode |
| status | toestand |
| learningOpportunities | leergelegenheden |
| groups | plaatsingsgroepen |

Velden per item in `learningOpportunities`:

| English (UK) | Nederlands |
|---|---|
| id | leergelegenheidId |
| name | naam |
| unitOfferingId | onderwijseenheidAanbodId |
| roomType | onderwijslocatieTypeCode |
| expertiseProfileId | expertiseOfFunctieprofielId |
| sessionCount | aantalLesgelegenheden |
| sessionDuration | lesduur |
| groupIds | groepIds |
| groupType | groepssoort |

#### 5.54.44 Roosteruitkomst — Scheduling result

[`scheduling-result.json`](schemas/scheduling-result.json)

| English (UK) | Nederlands |
|---|---|
| requestId | verzoekId |
| status | toestand |
| scheduledAt | geroosterdOp |
| learningOpportunities | leergelegenheden |
| sessions | lesgelegenheden |
| locations | locaties |
| staff | medewerkers |

Velden per item in `learningOpportunities`:

| English (UK) | Nederlands |
|---|---|
| id | leergelegenheidId |
| status | status |
| bottlenecks | knelpunten |

Velden per item in `sessions`:

| English (UK) | Nederlands |
|---|---|
| id | lesgelegenheidId |
| learningOpportunityId | leergelegenheidId |
| groupId | groepId |
| groupType | groepssoort |
| start | aanvangstijdstip |
| end | eindtijdstip |
| locationId | onderwijslocatieId |
| staffIds | medewerkerIds |

Velden per item in `staff`:

| English (UK) | Nederlands |
|---|---|
| id | medewerkerId |
| personnelNumber | personeelsnummer |

#### 5.54.45 Specificatie-gewijzigd — Specification changed

[`specification-changed.json`](schemas/specification-changed.json)

| English (UK) | Nederlands |
|---|---|
| objectId | objectId |
| oldVersion | oudeVersie |
| newVersion | nieuweVersie |
| changeClass | wijzigingsklasse |

#### 5.54.46 Specificatie-referentie — Specification reference

[`specification-reference.json`](schemas/specification-reference.json)

| English (UK) | Nederlands |
|---|---|
| specificationId | specificatieId |
| version | versie |

#### 5.54.47 Specificatie-status-gewijzigd — Specification status changed

[`specification-status-changed.json`](schemas/specification-status-changed.json)

| English (UK) | Nederlands |
|---|---|
| objectId | objectId |
| oldStatus | oudeStatus |
| newStatus | nieuweStatus |

#### 5.54.48 Student keuze regel — Student choice rule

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

#### 5.54.49 Verbintenistoestand gewijzigd — Offering association changed

[`offering-association-changed.json`](schemas/offering-association-changed.json)

| English (UK) | Nederlands |
|---|---|
| eventId | eventId |
| associationId | verbintenisId |
| associationType | verbintenisType |
| studentId | studentId |
| programmeOfferingId | opleidingsprogrammaAanbodId |
| oldState | oudeToestand |
| newState | nieuweToestand |
| occurredAt | gewijzigdOp |

#### 5.54.50 Verwerkingsstatus — Processing status

[`processing-status.json`](schemas/processing-status.json)

| English (UK) | Nederlands |
|---|---|
| status | status |
| programmeOfferingId | opleidingsaanbodId |
| specificationReference | specificatieVerwijzing |

#### 5.54.51 Verwerkingsstatus van aanbod — Offering processing status

[`offering-processing-status.json`](schemas/offering-processing-status.json)

| English (UK) | Nederlands |
|---|---|
| status | status |
| offeringReference | aanbodVerwijzing |
| publicationReference | publicatieVerwijzing |
| reason | reden |
| eventId | eventId |

#### 5.54.52 Verzoek tot aanbod — Offering request

[`offering-request.json`](schemas/offering-request.json)

| English (UK) | Nederlands |
|---|---|
| requestId | verzoekId |
| specificationReference | specificatieVerwijzing |
| name | naam |
| cohort | cohort |
| requestedAt | aanvraagmoment |
| expectedIntake | verwachteInstroom |


<!-- pagina-einde -->

## 6 Gebruiksprofielen

Elke afnemer van de koppeling [Onderwijsspecificatie ophalen](../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/onderwijsspecificatie-ophalen.md) haalt dezelfde onderwijsspecificatie-payload op; per afnemer verschilt welke onderdelen hij gebruikt. Dat verschil staat hier, niet in het schema: het schema legt de vorm vast, het profiel wat een afnemer ervan gebruikt.

| Onderdeel | Planningssysteem | Studentinformatiesysteem (SVS) | Leermanagementsysteem |
|---|---|---|---|
| `onderwijsspecificaties` | Volledig, inclusief manifest | Volledig, inclusief manifest (nominaal template) | Volledig tot en met `leeronderdeelspecificatie` |
| `regelsets` | Volledig; `voorwaardeVooraf` bevat leeruitkomst-ids uitsluitend als **verbindende sleutels** voor volgordebepaling: planning gebruikt ze zonder de inhoud te kennen ([ADR 0026](../Referentiemateriaal/adr/0026-leeruitkomst-als-verbindende-sleutel.md)) | Volledig (kiesbaarheid keuzedeelruimte, voorwaarden in behaalde leeruitkomsten) | **Niet nodig.** Kiesbaarheid is het domein van SKS en SIS |
| `leeruitkomsten` | **Niet nodig.** Planning heeft de betekenis, aggregatie en inhoud van leeruitkomsten niet nodig ([ADR 0026](../Referentiemateriaal/adr/0026-leeruitkomst-als-verbindende-sleutel.md)) | **Volledig**, inclusief aggregatie (`bovenliggendLeeruitkomstId`), `waardedocument` en `indicatieveOmvang`: de sleutel tussen specificatie, resultaatstructuur en onderwijsresultaat ([ADR 0022](../Referentiemateriaal/adr/0022-resultaatbegrippen-conform-rosa-koi.md)) | **Met inhoudsvelden** (`omschrijving`, `resultaat`, `gedrag`): dat is precies wat het LMS uitwerkt en aan de student exposet |

Wat een afnemer niet nodig heeft, laat hij liggen. De koppeling verbiedt de aanbieder niet om het mee te leveren, want alle afnemers halen op hetzelfde endpoint op ([ontwerpregels](../Algemeen/Koppelingen/README.md#ontwerpregels)). Een parameter waarmee een afnemer onderdelen uitsluit, is bij [onderwijsspecificatiestructuur-aanbieder](../Koppelvlakspecificaties/onderwijsaanbod/Koppelvlakdiensten/onderwijsspecificatiestructuur-aanbieder.md) nog niet vastgelegd.

De resultaatstructuur haalt het studentinformatiesysteem op in de koppeling [Resultaatstructuur ophalen](../Koppelvlakspecificaties/student-instroom/Koppelingen/resultaatstructuur-ophalen.md), met [result-structure.json](schemas/result-structure.json) als payload.

De payload van de leermiddelkoppeling in [Leeromgeving inrichten](../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/leeromgeving-inrichten.md) is nog niet uitgewerkt. Verwachte kern: `id`, `versie`, en per specificatie de leermiddelgroepen met een `specificatieVerwijzing` (id en versie).
