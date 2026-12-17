<!-- Gegenereerd door scripts/build-release.py uit release.json. Niet met de hand wijzigen: pas de bronnen aan en bouw opnieuw. -->

# Koppelvlakspecificatie student-instroom

Wat er tussen systemen gebeurt van de aanmelding van een student tot de start van de opleiding.

Versie 0.0.1

Bouwt op [Informatie- en gegevensmodellen v0.1.0](https://github.com/Npuls-OKx/Public/tree/informatie-en-gegevensmodellen-v0.1.0)


<!-- pagina-einde -->

## 1 Inleiding

Dit document specificeert het koppelvlak van elk systeem dat deelneemt aan de uitwisseling van onderwijsspecificaties. Het beschrijft welke koppelvlakdiensten een systeem implementeert en welke endpoints daarbij horen, per koppeling welk berichtverkeer daaroverheen gaat en in welke volgorde, en welke payload er bij elke interactie hoort. De vorm van die payloads staat in de [informatie- en gegevensmodellen](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/inleiding.md): het logisch gegevensmodel, de JSON Schema's en de regels die zo'n schema niet kan uitdrukken. Dat is een eigen releasepakket met een eigen versie, omdat de vorm van de gegevens en het berichtverkeer eromheen niet samen veranderen; deze specificatie bouwt op de versie die haar manifest noemt.

Waar de eisen vandaan komen staat in de [requirementsboom](#3-requirementsboom): van de opdracht via epics en features naar stories, en vandaar naar de berichtstroom in een koppeling die de story invult. Wat daarin vastligt en wat vrij is, leggen de [uitgangspunten](#9-uitgangspunten-voor-koppelingen) vast in U1: de bouwblokken zijn normatief, de keuze van koppelingen is aan de partijen. Daar staan ook de andere aannames die voor het hele pakket gelden. Elk document noemt zo'n uitgangspunt in één regel en verwijst erheen.

### 1.1 Kernbegrippen

- **Koppeling en koppelvlak** ([U2](#92-u2-koppeling-versus-koppelvlak)): een koppeling is één of meer endpoint-interacties met één doel, tussen een aanbieder en een afnemer; zij is afgeleid van een applicatiedienst uit de domeinarchitectuur en komt één op één overeen met een OEAPI-profiel. Het koppelvlak van een component is de verzameling koppelingen die dat component raken. De koppelvlakspecificatie van een component is daarmee de optelsom van zijn koppelingen.
- **Ankertabel, zes begrippenfamilies**: kader, beoogde leeruitkomst, specificatie, aanbod, verbintenis, resultaat. De leeruitkomst verbindt die families: specificaties verankeren erop en onderwijsresultaten worden erop behaald. De tabel staat voluit in het [kaderscenario leerroute 1](../../Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#betrokken-informatie-bij-proces).
- **Event notification**: het patroon onder vrijwel elke uitwisseling in dit document. De bezitter meldt dun, de afnemer haalt op. Uitgewerkt bij [Event Notification](#71-event-notification), als keuze vastgelegd in [U4](#94-u4-event-notification).

De uitwerking volgt leerroute 1, de reguliere route, aan de hand van persona Jochem en de opleiding Apothekersassistent; leerroute 2 en 3 staan erbij als verschil daarop. Het [kaderscenario leerroute 1](../../Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md) draagt die route en die persona voluit.

### 1.2 Koppelvlak versus koppeling

![Het koppelvlak van het leermanagementsysteem: de zeven koppelingen die het raken, elk met de rol die het daarin heeft](../../Algemeen/src/diagrammen/uitgangspunten/koppelvlak-versus-koppeling.png)

Een koppeling is één of meer endpoint-interacties met één doel; een koppelvlak is de optelsom van alle koppelingen die één component raken ([U2](#92-u2-koppeling-versus-koppelvlak)). Dit document volgt die knip: de koppelingen beschrijven per doel de berichtstromen en het berichtgedrag, en de applicatiecomponent-hoofdstukken tonen per component het koppelvlak met de endpoints en events die het serveert.

Elke interactie van een koppelvlak is te herleiden tot een informatiestroom op de informatiestromen-hoofdplaat:

![Informatiestromen-hoofdplaat v1.7.2](../../Algemeen/src/informatiestromen_hoofdplaat_v1_7_2.png)

Die lijn loopt van scenario naar informatiestroom, naar koppeling, naar koppelvlak: een scenario maakt zichtbaar welke informatie moet bewegen, de hoofdplaat toont die beweging als stroom (versie 1.7.2 is leidend; de legenda draagt nog "concept", dus richtinggevend), de koppelingen standaardiseren die stroom, elk voor één doel, en het koppelvlak bundelt wat één component daarvan serveert. Per component staat die bundel als view op de hoofdplaat in het bijbehorende hoofdstuk.

### 1.3 Afkortingen

| Afkorting | Betekenis |
|---|---|
| OC | Onderwijscatalogus, het distributiepunt voor onderwijsspecificaties |
| P&R | Planning en roostering (planningssysteem en roostersysteem) |
| LMS | Leermanagementsysteem, de online leeromgeving voor de student |
| SIS | Studentinformatiesysteem, hier de combinatie KRS en SVS |
| KRS | Kernregistratiesysteem studenten (inschrijving) |
| SVS | Studentvolgsysteem (individuele structuur, voortgang, resultaten) |
| SKS | Studentkeuzesysteem, waar de student zijn keuzes maakt |
| CO | Curriculum-ontwerptool, waar onderwijsspecificaties ontstaan |
| Leerroute 1-3 | De Npuls-leerroutes: regulier, temporiseren, en versnellen. Leerroute 1 is de basis, 2 en 3 worden als verschil beschreven |
| SBU | Studiebelastingsuren |
| EC | European Credit, de studiepunt-eenheid van het hoger onderwijs |
| BOL | Beroepsopleidende leerweg (voltijd op school, met stage) |
| BBL | Beroepsbegeleidende leerweg (werken en leren gecombineerd) |
| BPV | Beroepspraktijkvorming, het praktijkdeel van de opleiding |
| SBB | Samenwerkingsorganisatie Beroepsonderwijs Bedrijfsleven, beheerder van het kwalificatiekader |
| NLQF | Nederlands kwalificatieraamwerk, dat een niveau aan een leeruitkomst hangt |
| OER | Onderwijs- en examenregeling, de contractuele afspraak met de student |
| OEAPI | Open Onderwijs API, de sectorstandaard waarop OKx zoveel mogelijk aansluit |


<!-- pagina-einde -->

## Inhoudsopgave

- [1 Inleiding](#1-inleiding)
  - [1.1 Kernbegrippen](#11-kernbegrippen)
  - [1.2 Koppelvlak versus koppeling](#12-koppelvlak-versus-koppeling)
  - [1.3 Afkortingen](#13-afkortingen)
- [2 Interactieketen student-instroom](#2-interactieketen-student-instroom)
  - [2.1 Stromen](#21-stromen)
  - [2.2 Volgorde](#22-volgorde)
  - [2.3 Koppelvlakdiensten](#23-koppelvlakdiensten)
  - [2.4 Applicatiecomponenten](#24-applicatiecomponenten)
- [3 Requirementsboom](#3-requirementsboom)
  - [3.1 Visualisatie requirementsboom](#31-visualisatie-requirementsboom)
  - [3.2 Requirementsleeswijzer](#32-requirementsleeswijzer)
  - [3.3 Aansluiting op de techniek](#33-aansluiting-op-de-techniek)
  - [3.4 Bijdragen](#34-bijdragen)
  - [3.5 Scope](#35-scope)
  - [3.6 De opdracht: Leren zonder Drempels](#36-de-opdracht-leren-zonder-drempels)
    - [3.6.1 Context](#361-context)
    - [3.6.2 Projectdoelen](#362-projectdoelen)
    - [3.6.3 Van doel naar epic](#363-van-doel-naar-epic)
  - [3.7 Epics](#37-epics)
  - [3.8 Features](#38-features)
    - [3.8.1 Gezamenlijke taal en standaard](#381-gezamenlijke-taal-en-standaard)
    - [3.8.2 Onderwijsaanbod specificeren en ontsluiten](#382-onderwijsaanbod-specificeren-en-ontsluiten)
    - [3.8.3 Aanbod plannen en roosteren](#383-aanbod-plannen-en-roosteren)
    - [3.8.4 Betrouwbare en vervangbare koppelingen](#384-betrouwbare-en-vervangbare-koppelingen)
    - [3.8.5 Standaard beproeven en adopteren](#385-standaard-beproeven-en-adopteren)
    - [3.8.6 Student kiest onderwijsspecificaties](#386-student-kiest-onderwijsspecificaties)
    - [3.8.7 Keuze en verbintenis vastleggen](#387-keuze-en-verbintenis-vastleggen)
    - [3.8.8 Voortgang en resultaat op leeruitkomsten](#388-voortgang-en-resultaat-op-leeruitkomsten)
  - [3.9 Stories](#39-stories)
    - [3.9.1 Onderwijsaanbod specificeren en ontsluiten](#391-onderwijsaanbod-specificeren-en-ontsluiten)
    - [3.9.2 Aanbod plannen en roosteren](#392-aanbod-plannen-en-roosteren)
    - [3.9.3 Betrouwbare en vervangbare koppelingen](#393-betrouwbare-en-vervangbare-koppelingen)
    - [3.9.4 Student kiest onderwijsspecificaties](#394-student-kiest-onderwijsspecificaties)
    - [3.9.5 Keuze en verbintenis vastleggen](#395-keuze-en-verbintenis-vastleggen)
    - [3.9.6 Voortgang en resultaat op leeruitkomsten](#396-voortgang-en-resultaat-op-leeruitkomsten)
- [4 Applicatiecomponenten](#4-applicatiecomponenten)
  - [4.1 Ecosysteem](#41-ecosysteem)
  - [4.2 Studentinformatiesysteem (SIS)](#42-studentinformatiesysteem-sis)
    - [4.2.1 Koppelvlak](#421-koppelvlak)
    - [4.2.2 Koppelvlakdiensten](#422-koppelvlakdiensten)
    - [4.2.3 Koppelingen](#423-koppelingen)
  - [4.3 Studentkeuzesysteem (SKS)](#43-studentkeuzesysteem-sks)
    - [4.3.1 Koppelvlak](#431-koppelvlak)
    - [4.3.2 Koppelvlakdiensten](#432-koppelvlakdiensten)
    - [4.3.3 Koppelingen](#433-koppelingen)
  - [4.4 Planningssysteem (P)](#44-planningssysteem-p)
    - [4.4.1 Koppelvlak](#441-koppelvlak)
    - [4.4.2 Koppelvlakdiensten](#442-koppelvlakdiensten)
    - [4.4.3 Koppelingen](#443-koppelingen)
  - [4.5 Roostersysteem (R)](#45-roostersysteem-r)
    - [4.5.1 Koppelvlak](#451-koppelvlak)
    - [4.5.2 Koppelvlakdiensten](#452-koppelvlakdiensten)
    - [4.5.3 Koppelingen](#453-koppelingen)
  - [4.6 Leermanagementsysteem (LMS)](#46-leermanagementsysteem-lms)
    - [4.6.1 Koppelvlak](#461-koppelvlak)
    - [4.6.2 Koppelvlakdiensten](#462-koppelvlakdiensten)
    - [4.6.3 Koppelingen](#463-koppelingen)
  - [4.7 Onderwijscatalogus (OC)](#47-onderwijscatalogus-oc)
    - [4.7.1 Koppelvlak](#471-koppelvlak)
    - [4.7.2 Koppelvlakdiensten](#472-koppelvlakdiensten)
    - [4.7.3 Koppelingen](#473-koppelingen)
- [5 Koppelingen](#5-koppelingen)
  - [5.1 Ontwerpregels](#51-ontwerpregels)
  - [5.2 Overzicht](#52-overzicht)
  - [5.3 Aanmelding aanleveren](#53-aanmelding-aanleveren)
    - [5.3.1 Aanmelding aanbieden](#531-aanmelding-aanbieden)
  - [5.4 Opleidingsprogrammaverbintenis ontsluiten](#54-opleidingsprogrammaverbintenis-ontsluiten)
    - [5.4.1 Verbintenistoestand melden](#541-verbintenistoestand-melden)
    - [5.4.2 Plaatsingsgroep bij de verbintenis melden](#542-plaatsingsgroep-bij-de-verbintenis-melden)
  - [5.5 Plaatsingsgroepen ontsluiten](#55-plaatsingsgroepen-ontsluiten)
    - [5.5.1 Plaatsingsgroepen melden](#551-plaatsingsgroepen-melden)
  - [5.6 Leergelegenheden roosteren](#56-leergelegenheden-roosteren)
    - [5.6.1 Roosteren aanvragen](#561-roosteren-aanvragen)
  - [5.7 Geroosterde leergelegenheden ontsluiten](#57-geroosterde-leergelegenheden-ontsluiten)
    - [5.7.1 Geroosterde leergelegenheden melden](#571-geroosterde-leergelegenheden-melden)
    - [5.7.2 Geroosterde verbintenissen melden](#572-geroosterde-verbintenissen-melden)
  - [5.8 Resultaatstructuur ophalen](#58-resultaatstructuur-ophalen)
    - [5.8.1 Resultaatstructuur beschikbaar melden](#581-resultaatstructuur-beschikbaar-melden)
    - [5.8.2 Examenplanwijziging melden](#582-examenplanwijziging-melden)
  - [5.9 Nominaal template inrichten](#59-nominaal-template-inrichten)
    - [5.9.1 Stories](#591-stories)
    - [5.9.2 Nominaal template en resultaatstructuur inrichten](#592-nominaal-template-en-resultaatstructuur-inrichten)
  - [5.10 Onderwijsspecificatie ophalen](#510-onderwijsspecificatie-ophalen)
    - [5.10.1 Stories](#5101-stories)
    - [5.10.2 Specificatie beschikbaar melden](#5102-specificatie-beschikbaar-melden)
    - [5.10.3 Specificatiewijziging melden](#5103-specificatiewijziging-melden)
  - [5.11 Afleverabonnement registreren](#511-afleverabonnement-registreren)
    - [5.11.1 Stories](#5111-stories)
    - [5.11.2 Abonnement registreren](#5112-abonnement-registreren)
  - [5.12 Reconciliatie](#512-reconciliatie)
    - [5.12.1 Stories](#5121-stories)
    - [5.12.2 Reconciliatie na gemist event](#5122-reconciliatie-na-gemist-event)
- [6 Koppelvlakdiensten](#6-koppelvlakdiensten)
  - [6.1 Hoe een operatie beschreven staat](#61-hoe-een-operatie-beschreven-staat)
  - [6.2 Wat op elke dienst drukt](#62-wat-op-elke-dienst-drukt)
  - [6.3 Verbintenistoestand-aanbieder](#63-verbintenistoestand-aanbieder)
    - [6.3.1 Verplichtingen](#631-verplichtingen)
    - [6.3.2 Operaties](#632-operaties)
    - [6.3.3 Gebruikt in](#633-gebruikt-in)
  - [6.4 Verbintenistoestand-afnemer](#64-verbintenistoestand-afnemer)
    - [6.4.1 Verplichtingen](#641-verplichtingen)
    - [6.4.2 Gebruikt in](#642-gebruikt-in)
  - [6.5 Geroosterd-onderwijsaanbod-aanbieder](#65-geroosterd-onderwijsaanbod-aanbieder)
    - [6.5.1 Verplichtingen](#651-verplichtingen)
    - [6.5.2 Operaties](#652-operaties)
    - [6.5.3 Gebruikt in](#653-gebruikt-in)
  - [6.6 Geroosterd-onderwijsaanbod-afnemer](#66-geroosterd-onderwijsaanbod-afnemer)
    - [6.6.1 Verplichtingen](#661-verplichtingen)
    - [6.6.2 Gebruikt in](#662-gebruikt-in)
  - [6.7 Resultaatstructuur-aanbieder](#67-resultaatstructuur-aanbieder)
    - [6.7.1 Verplichtingen](#671-verplichtingen)
    - [6.7.2 Operaties](#672-operaties)
    - [6.7.3 Gebruikt in](#673-gebruikt-in)
  - [6.8 Resultaatstructuur-afnemer](#68-resultaatstructuur-afnemer)
    - [6.8.1 Verplichtingen](#681-verplichtingen)
    - [6.8.2 Gebruikt in](#682-gebruikt-in)
  - [6.9 Aanmelding-inname-aanbieder](#69-aanmelding-inname-aanbieder)
    - [6.9.1 Verplichtingen](#691-verplichtingen)
    - [6.9.2 Operaties](#692-operaties)
    - [6.9.3 Gebruikt in](#693-gebruikt-in)
  - [6.10 Aanmelding-inname-afnemer](#610-aanmelding-inname-afnemer)
    - [6.10.1 Verplichtingen](#6101-verplichtingen)
    - [6.10.2 Gebruikt in](#6102-gebruikt-in)
  - [6.11 Plaatsingsgroep-aanbieder](#611-plaatsingsgroep-aanbieder)
    - [6.11.1 Verplichtingen](#6111-verplichtingen)
    - [6.11.2 Operaties](#6112-operaties)
    - [6.11.3 Gebruikt in](#6113-gebruikt-in)
  - [6.12 Plaatsingsgroep-afnemer](#612-plaatsingsgroep-afnemer)
    - [6.12.1 Verplichtingen](#6121-verplichtingen)
    - [6.12.2 Gebruikt in](#6122-gebruikt-in)
  - [6.13 Roosteropdracht-inname-aanbieder](#613-roosteropdracht-inname-aanbieder)
    - [6.13.1 Verplichtingen](#6131-verplichtingen)
    - [6.13.2 Operaties](#6132-operaties)
    - [6.13.3 Gebruikt in](#6133-gebruikt-in)
  - [6.14 Roosteropdracht-inname-afnemer](#614-roosteropdracht-inname-afnemer)
    - [6.14.1 Verplichtingen](#6141-verplichtingen)
    - [6.14.2 Gebruikt in](#6142-gebruikt-in)
  - [6.15 Onderwijsspecificatiestructuur-aanbieder](#615-onderwijsspecificatiestructuur-aanbieder)
    - [6.15.1 Verplichtingen](#6151-verplichtingen)
    - [6.15.2 Operaties](#6152-operaties)
    - [6.15.3 Gebruikt in](#6153-gebruikt-in)
  - [6.16 Onderwijsspecificatiestructuur-afnemer](#616-onderwijsspecificatiestructuur-afnemer)
    - [6.16.1 Verplichtingen](#6161-verplichtingen)
    - [6.16.2 Operaties](#6162-operaties)
    - [6.16.3 Gebruikt in](#6163-gebruikt-in)
  - [6.17 Afleverabonnement-aanbieder](#617-afleverabonnement-aanbieder)
    - [6.17.1 Verplichtingen](#6171-verplichtingen)
    - [6.17.2 Operaties](#6172-operaties)
    - [6.17.3 Gebruikt in](#6173-gebruikt-in)
  - [6.18 Afleverabonnement-afnemer](#618-afleverabonnement-afnemer)
    - [6.18.1 Verplichtingen](#6181-verplichtingen)
    - [6.18.2 Gebruikt in](#6182-gebruikt-in)
  - [6.19 Verwerkingsuitkomst-aanbieder](#619-verwerkingsuitkomst-aanbieder)
    - [6.19.1 Verplichtingen](#6191-verplichtingen)
    - [6.19.2 De uitkomsten](#6192-de-uitkomsten)
    - [6.19.3 Gebruikt in](#6193-gebruikt-in)
  - [6.20 Verwerkingsuitkomst-afnemer](#620-verwerkingsuitkomst-afnemer)
    - [6.20.1 Verplichtingen](#6201-verplichtingen)
    - [6.20.2 Gebruikt in](#6202-gebruikt-in)
- [7 Interactiepatronen](#7-interactiepatronen)
  - [7.1 Event Notification](#71-event-notification)
    - [7.1.1 Wanneer](#711-wanneer)
    - [7.1.2 Verloop](#712-verloop)
    - [7.1.3 Eigenschappen](#713-eigenschappen)
    - [7.1.4 Toegepast in](#714-toegepast-in)
  - [7.2 Event-Carried State Transfer](#72-event-carried-state-transfer)
    - [7.2.1 Wanneer](#721-wanneer)
    - [7.2.2 Verloop](#722-verloop)
    - [7.2.3 Eigenschappen](#723-eigenschappen)
    - [7.2.4 Toegepast in](#724-toegepast-in)
  - [7.3 Asynchronous Request-Reply](#73-asynchronous-request-reply)
    - [7.3.1 Wanneer](#731-wanneer)
    - [7.3.2 Verloop](#732-verloop)
    - [7.3.3 Eigenschappen](#733-eigenschappen)
    - [7.3.4 Toegepast in](#734-toegepast-in)
  - [7.4 Request-Reply](#74-request-reply)
    - [7.4.1 Wanneer](#741-wanneer)
    - [7.4.2 Verloop](#742-verloop)
    - [7.4.3 Eigenschappen](#743-eigenschappen)
    - [7.4.4 Toegepast in](#744-toegepast-in)
  - [7.5 Subscription registration](#75-subscription-registration)
    - [7.5.1 Wanneer](#751-wanneer)
    - [7.5.2 Verloop](#752-verloop)
    - [7.5.3 Eigenschappen](#753-eigenschappen)
    - [7.5.4 Toegepast in](#754-toegepast-in)
- [8 Auth-standaard voor koppelvlakken](#8-auth-standaard-voor-koppelvlakken)
  - [8.1 Mechanisme: OAuth 2.0 Client Credentials](#81-mechanisme-oauth-20-client-credentials)
  - [8.2 Toepassing op webhook-aflevering](#82-toepassing-op-webhook-aflevering)
  - [8.3 Wat dit niet regelt](#83-wat-dit-niet-regelt)
- [9 Uitgangspunten voor koppelingen](#9-uitgangspunten-voor-koppelingen)
  - [9.1 U1. Bouwblokken liggen vast, de keuze van koppelingen is vrij](#91-u1-bouwblokken-liggen-vast-de-keuze-van-koppelingen-is-vrij)
  - [9.2 U2. Koppeling versus koppelvlak](#92-u2-koppeling-versus-koppelvlak)
  - [9.3 U3. Resource-eigenaarschap](#93-u3-resource-eigenaarschap)
  - [9.4 U4. Event notification](#94-u4-event-notification)
  - [9.5 U5. Bericht versus kanaal](#95-u5-bericht-versus-kanaal)
  - [9.6 U6. Semantiek uit de ankertabel](#96-u6-semantiek-uit-de-ankertabel)
  - [9.7 U7. Payload plat met verwijzingen, en de sleutelconventie](#97-u7-payload-plat-met-verwijzingen-en-de-sleutelconventie)
  - [9.8 U8. Machine-interpreteerbaar, met leesbare weergaven](#98-u8-machine-interpreteerbaar-met-leesbare-weergaven)
  - [9.9 U9. Scenario's en persona's](#99-u9-scenarios-en-personas)
  - [9.10 U10. Scope- en documentdiscipline](#910-u10-scope--en-documentdiscipline)
  - [9.11 Gerelateerde documenten](#911-gerelateerde-documenten)
  - [9.12 U11. Toekomstvaste endpoints: volledige structuur en delta](#912-u11-toekomstvaste-endpoints-volledige-structuur-en-delta)

<!-- pagina-einde -->

## 2 Interactieketen student-instroom

Deze specificatie beschrijft wat er tussen systemen gebeurt vanaf de aanmelding van een student tot de start van de opleiding. Aan het eind is de student geroosterd, staat de leeromgeving klaar en kan het studentvolgsysteem de resultaten van de student lezen. Een leverancier leest hier welke koppelingen een product voor deze keten nodig heeft.

De keten bouwt op de keten [onderwijsaanbod](../onderwijsaanbod/README.md): daar wordt het aanbod aanmeldbaar, hier meldt een student zich erop aan. De keten heeft een eigen versie en komt los van de andere ketens uit. Wijzigingen tijdens het jaar vallen erbuiten: die staan in de keten [bijsturen](../bijsturen/README.md). Wat voor elke keten geldt, staat in de [uitgangspunten](#9-uitgangspunten-voor-koppelingen), de [auth-standaard](#8-auth-standaard-voor-koppelvlakken) en de [interactiepatronen](#7-interactiepatronen).

### 2.1 Stromen

Een stroom is informatie die van het ene systeem naar het andere gaat. Elke stroom draagt een vast nummer, zodat een instelling kan aanwijzen wat zij uitvraagt. Het nummer blijft staan als de naam verandert. Een stroom wordt gerealiseerd door een of meer koppelingen.

| Nr | Stroom | Van | Naar | Koppelingen |
|---|---|---|---|---|
| IS-SI-01 | De aanmelding de instelling in | Voorziening Centraal Aanmelden (CAMBO) | Studentinformatiesysteem (KRS) | [Aanmelding aanleveren](#53-aanmelding-aanleveren) |
| IS-SI-02 | De verbintenis naar het studentkeuzesysteem | Studentinformatiesysteem (KRS) | Studentkeuzesysteem | [Opleidingsprogrammaverbintenis ontsluiten](#54-opleidingsprogrammaverbintenis-ontsluiten) |
| IS-SI-03 | Plaatsingsgroepen naar planning | Studentinformatiesysteem (KRS) | Planningssysteem | [Plaatsingsgroepen ontsluiten](#55-plaatsingsgroepen-ontsluiten) |
| IS-SI-04 | Roosteren van de leergelegenheden | Planningssysteem | Roostersysteem | [Leergelegenheden roosteren](#56-leergelegenheden-roosteren) |
| IS-SI-05 | Het rooster naar het studentkeuzesysteem | Roostersysteem | Studentkeuzesysteem | [Geroosterde leergelegenheden ontsluiten](#57-geroosterde-leergelegenheden-ontsluiten) |
| IS-SI-06 | De verbintenis naar de leeromgeving | Studentinformatiesysteem (KRS) | Leermanagementsysteem | [Opleidingsprogrammaverbintenis ontsluiten](#54-opleidingsprogrammaverbintenis-ontsluiten) |
| IS-SI-07 | De resultaatstructuur naar het studentvolgsysteem | Onderwijscatalogus | Studentinformatiesysteem (SVS) | [Resultaatstructuur ophalen](#58-resultaatstructuur-ophalen), [Nominaal template inrichten](#59-nominaal-template-inrichten), en [Onderwijsspecificatie ophalen](#510-onderwijsspecificatie-ophalen) uit de keten onderwijsaanbod |

IS-SI-02 en IS-SI-06 lopen over dezelfde koppeling: de kernregistratie bedient het studentkeuzesysteem en de leeromgeving met dezelfde verbintenissen en dezelfde plaatsingsgroep. De kernregistratie levert daarbij alleen de bekostigde verbintenissen; elk component houdt zijn eigen verbintenissen. Op [Resultaatstructuur ophalen](#58-resultaatstructuur-ophalen) en [Nominaal template inrichten](#59-nominaal-template-inrichten) na zijn de koppelingen van deze keten een voorstel: hun endpoints zijn nog niet vastgesteld, en daarom dragen ze nog geen versie.

### 2.2 Volgorde

![De stromen in de keten student-instroom: welke informatie van welk systeem naar welk ander gaat, met het nummer en de naam uit de tabel Stromen](../../Algemeen/src/diagrammen/referentie/stromen-in-de-keten-student-instroom.png)

De aanmelding komt binnen bij de kernregistratie, die er een inschrijving van maakt en de verbintenis en de plaatsingsgroepen deelt. Planning laat de leergelegenheden roosteren, en het rooster met de verbintenissen op de geroosterde gelegenheden gaat naar het studentkeuzesysteem. Los daarvan haalt het studentvolgsysteem de resultaatstructuur bij de catalogus. Kernregistratie en studentvolgsysteem staan op de plaat samen als het studentinformatiesysteem.

### 2.3 Koppelvlakdiensten

Deze diensten zijn in deze keten voor het eerst nodig. Ze staan daarom hier, ook als een latere keten ze opnieuw gebruikt.

| Aanbieder | Afnemer | Waarover |
|---|---|---|
| [verbintenistoestand](#63-verbintenistoestand-aanbieder) | [verbintenistoestand](#64-verbintenistoestand-afnemer) | De toestand van de onderwijsverbintenis per niveau |
| [geroosterd-onderwijsaanbod](#65-geroosterd-onderwijsaanbod-aanbieder) | [geroosterd-onderwijsaanbod](#66-geroosterd-onderwijsaanbod-afnemer) | Aanbod in het laatste stadium, per periode |
| [resultaatstructuur](#67-resultaatstructuur-aanbieder) | [resultaatstructuur](#68-resultaatstructuur-afnemer) | Toetsonderdelen, weging en aggregatie |
| [aanmelding-inname](#69-aanmelding-inname-aanbieder) | [aanmelding-inname](#610-aanmelding-inname-afnemer) | Een elders gedane aanmelding aannemen en haar toestand opvraagbaar houden |
| [plaatsingsgroep](#611-plaatsingsgroep-aanbieder) | [plaatsingsgroep](#612-plaatsingsgroep-afnemer) | De plaatsingsgroepen met de studenten erin |
| [roosteropdracht-inname](#613-roosteropdracht-inname-aanbieder) | [roosteropdracht-inname](#614-roosteropdracht-inname-afnemer) | Een roosteropdracht aannemen en haar toestand opvraagbaar houden |

Uit de keten onderwijsaanbod gebruikt deze keten [onderwijsspecificatiestructuur](#615-onderwijsspecificatiestructuur-aanbieder). Net als elke keten gebruikt zij [afleverabonnement](#617-afleverabonnement-aanbieder) en [verwerkingsuitkomst](#619-verwerkingsuitkomst-aanbieder), met de koppelingen [Afleverabonnement registreren](#511-afleverabonnement-registreren) en [Reconciliatie](#512-reconciliatie).

### 2.4 Applicatiecomponenten

Aan deze keten doen zes componenten van de instelling mee: het [studentinformatiesysteem](#42-studentinformatiesysteem-sis), het [studentkeuzesysteem](#43-studentkeuzesysteem-sks), het [planningssysteem](#44-planningssysteem-p), het [roostersysteem](#45-roostersysteem-r), het [leermanagementsysteem](#46-leermanagementsysteem-lms) en de [onderwijscatalogus](#47-onderwijscatalogus-oc). Daarnaast levert de Voorziening Centraal Aanmelden (CAMBO) de aanmelding aan; zij heeft nog geen componentpagina. Elke componentpagina toont het hele koppelvlak van dat systeem, over alle ketens heen.


<!-- pagina-einde -->

## 3 Requirementsboom

De gelaagde breakdown van de OKx-requirements: van de opdracht (Leren zonder Drempels) via epics en features naar stories, met onderaan de aansluiting op de koppelvlakspecificaties. De boom is de getoonde koppeling tussen business en techniek; elke rij draagt een bron. De bovenste lagen zijn geschreven voor product owner en kernteam, de onderste voor de technische werkgroep en leveranciers; per laag staat het erbij. De boom is opgesteld in de meta-werkomgeving en per [ADR 0025](../../Referentiemateriaal/adr/0025-requirementsboom-als-koppeling-business-techniek.md) naar deze repository overgeheveld; de bronverwijzingen naar meta zijn gepind op het commit van de overheveling.

### 3.1 Visualisatie requirementsboom

De plaat toont de opdracht (Leren zonder Drempels), de OKx-projectdoelen en de epics; onder elke epic hangen features en daaronder stories, als twee gestippelde verzamelknopen. De uitwerking per rij staat in de tabellen, uitgelegd in de leeswijzer hieronder. De plaat heeft geen klikbare knopen, dus de leeswijzer is de klikroute.

![Van opdracht naar story: Leren zonder Drempels, de projectdoelen en de epics, met features en stories daaronder](../../Algemeen/src/diagrammen/requirementsboom/van-opdracht-naar-story.png)

### 3.2 Requirementsleeswijzer

Elke rij draagt een id om naar te verwijzen (doel-0001, epic-0001, feature-0001, story-0001: plat per soort, voluit met vier cijfers) en een kolom Bron: de context en bronvermelding van die rij. Alle verwijzingen leven in de tabellen zelf, niet in deze leesroute. Systeemafkortingen: OC (onderwijscatalogus), SKS (studentkeuzesysteem), P&R (planning en roostering), SIS (studentinformatiesysteem), LMS (leermanagementsysteem), SVS (studievoortgangsysteem). Bronafkortingen: ADR (architectuurbesluit), U (uitgangspunt), OKx-AP (architectuurprincipe).

#### 3.2.1 Opdracht en doelen ([opdracht.md](#36-de-opdracht-leren-zonder-drempels))

- **Wat**: de doelen die vanuit de Npuls-programmacontext (Leren zonder Drempels) aan het project OKx zijn gesteld. Vooral voor product owner en kernteam.
- **Rij**: doel-id, omschrijving, bron; de tabel "Van doel naar epic" is de stap omlaag.

#### 3.2.2 Epics ([epics.md](#37-epics))

- **Wat**: vertalen de doelen naar thema's, bekwaamheden van de keten. Vooral voor product owner en kernteam.
- **Rij**: "Draagt bij aan" = de ouder (het doel) · Features = de stap omlaag · Bron.

#### 3.2.3 Features ([features.md](#38-features))

- **Wat**: één concreet stuk van een thema dat de keten moet kunnen, zoals kiesbaarheid bepalen of specificaties versioneren zonder verwijzingen te breken; per epic een eigen sectie. Vooral voor kernteam en technische werkgroep.
- **Rij**: Epic-cel = de ouder · Stories = de stap omlaag ("geen" = nog niet uitgewerkt) · Bron.

#### 3.2.4 Stories ([stories.md](#39-stories))

- **Wat**: één toetsbare wens van één actor, in één zin ("Als ... wil ik ... zodat ..."). Vooral voor de technische werkgroep en leveranciers.
- **Rij**: Feature-cel = de ouder · Bron · Ingevuld door = de brug naar de techniek: de berichtstroom die de story realiseert ("geen" = nog geen stroom).

### 3.3 Aansluiting op de techniek

![Aansluiting op de techniek: een story wordt ingevuld door een berichtstroom in een koppeling, die koppelvlakdiensten en endpoints inzet](../../Algemeen/src/diagrammen/requirementsboom/aansluiting-op-de-techniek.png)

Een [koppeling](#5-koppelingen) beschrijft welke berichtstromen erover lopen. De kolom Ingevuld door van een story wijst de stroom aan die haar realiseert; die stroom noemt de story terug. Een stroom zet [koppelvlakdiensten](#6-koppelvlakdiensten) in, en elke dienst legt zijn verplichtingen en endpoints vast. Wie een featureset wil ondersteunen, implementeert de koppelingen waarvan de stromen de stories invullen, elk op een versie en in een rol.

### 3.4 Bijdragen

- Vorm en spelregels staan in de [skill okx-requirements-boom](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/.agents/skills/okx-requirements-boom/SKILL.md) (gepind). Kern: één document per laag, elke rij één ouder, één bron en een id, overzicht boven volledigheid.
- Elke wijziging haalt de navigatiecontrole: `python3 scripts/validate-requirementsboom-navigatie.py` plus `python3 -m unittest discover -s tests`; beide draaien ook in de CI op elke pull request.
- Een idee of bevinding wordt een issue onder een milestone van deze repository; planningsstatus leeft in milestones en issues, niet in deze tabellen.
- Herkomst en verificatie van elke rij: de [extractieverantwoording](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/agent-artifacts/research/20260806_0837_requirementsboom-extractie.md) met de parkeerlijst; oudere documenten gebruiken id-vormen van vóór de hernummering, de [hernummeringstabel](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/agent-artifacts/research/20260816_1820_hernummering-requirementsboom.md) vertaalt oud naar nieuw.
- Eis-id's en uitvoerbare scenario's staan bewust niet in de boom; die achtergrondmechaniek volgt gefaseerd, zie de [synthese van het onderzoek](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/agent-artifacts/research/20260804_1700_oplossingsrichtingen-business-techniek.md).
- Werkwijze voor branches, issues en review: [CONTRIBUTING](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/CONTRIBUTING.md) (gepind).

### 3.5 Scope

Deze map bevat de requirementsboom: de vier laagdocumenten en deze leeswijzer. De boom verwijst naar bestaande documenten en herhaalt ze niet. Al het overige valt buiten scope.


<!-- pagina-einde -->

### 3.6 De opdracht: Leren zonder Drempels

Laag 1 van de [requirementsboom](#3-requirementsboom): waarom OKx bestaat en aan welke doelen elke epic bijdraagt.

#### 3.6.1 Context

OKx is onderdeel van het Npuls-groeifondsprogramma, pijler [Leren zonder Drempels](https://npuls.nl/pijlers/leren-zonder-drempels/). De kern van die pijler: lerenden ontwikkelen zich op een manier die bij hen past en krijgen meer regie over hun eigen leer- en ontwikkelroute, zonder (administratieve) drempels. Mbo (middelbaar beroepsonderwijs), hbo (hoger beroepsonderwijs) en wo (wetenschappelijk onderwijs) werken daarvoor aan een gezamenlijke onderwijsruimte met geharmoniseerde afspraken.

De pijler kent vijf programmaonderdelen. OKx draagt er een en raakt er twee:

| Programmaonderdeel | Wat het regelt | Rol van OKx |
|---|---|---|
| Identiteit | Eenmalige digitale identiteit (eduID) voor alle instellingen | voorwaarde: identiteitsuitgifte (identity provisioning) is nodig voor ketenwerking |
| Ontsluiten onderwijsaanbod | Gebundelde informatie over onderwijsmogelijkheden | **dit is OKx**, naast OKE (Onderwijslogistiek Keten Examen) en SURFeduhub |
| Aanmelden en inschrijven | Gestandaardiseerde aanmelding voor volledige en deelopleidingen | raakvlak: keuze en verbintenis |
| Credentials | Digitale portefeuille (eduwallet) en microcredentials | raakvlak: resultaat op leeruitkomsten |
| Verrekeningen | Financiële afrekening tussen instellingen | raakvlak: instellingsoverstijgende scenario's |

#### 3.6.2 Projectdoelen

De drie doelen waar elke [epic](#37-epics) aan bijdraagt.

| Doel | Omschrijving | Bron |
|---|---|---|
| <a id="doel-0001"></a>doel-0001 | OKx levert een gezamenlijke taal en standaarden voor gegevensuitwisseling die een scala aan flexibilisering mogelijk maken. | [Leerroute-uitwerking §1.2](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/leerroute-uitwerking/doc/leerroute-uitwerking-lr1.md#12-wat-wil-okx-bereiken) |
| <a id="doel-0002"></a>doel-0002 | OKx realiseert functionele en technische gegevensuitwisseling voor mbo, hbo en wo die studentmobiliteit ondersteunt. | [Leerroute-uitwerking §1.2](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/leerroute-uitwerking/doc/leerroute-uitwerking-lr1.md#12-wat-wil-okx-bereiken) |
| <a id="doel-0003"></a>doel-0003 | OKx ondersteunt keuze, personalisering en ketenoverstijgende routes van de student binnen wettelijke en kwaliteitskaders, met de leeruitkomst als sleutel. | [ADR 0003](../../Referentiemateriaal/adr/0003-student-kiest-leeruitkomsten-domeinprincipes.md) |

#### 3.6.3 Van doel naar epic

| Doel | Epics die eraan bijdragen |
|---|---|
| [doel-0001](#doel-0001) | [epic-0001 Gezamenlijke taal en standaard](#epic-0001) |
| [doel-0002](#doel-0002) | [epic-0002 Onderwijsaanbod specificeren en ontsluiten](#epic-0002); [epic-0003 Aanbod plannen en roosteren](#epic-0003); [epic-0004 Betrouwbare en vervangbare koppelingen](#epic-0004); [epic-0005 Standaard beproeven en adopteren](#epic-0005) |
| [doel-0003](#doel-0003) | [epic-0006 Student kiest onderwijsspecificaties](#epic-0006); [epic-0007 Keuze en verbintenis vastleggen](#epic-0007); [epic-0008 Voortgang en resultaat op leeruitkomsten](#epic-0008) |

De epics zelf, met doel en bron: [epics.md](#37-epics).


<!-- pagina-einde -->

### 3.7 Epics

Laag 2 van de [requirementsboom](#3-requirementsboom): de bekwaamheden van de keten, elk gekoppeld aan een [projectdoel](#36-de-opdracht-leren-zonder-drempels).

Zes epics zijn tot stories uitgewerkt, in wisselende diepte; de epics voor gezamenlijke taal en voor beproeven en adopteren dragen alleen features. De kandidaten voor verdere uitwerking staan op de [parkeerlijst](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/agent-artifacts/research/20260806_0837_requirementsboom-extractie.md#parkeerlijst).

| Id | Epic | Doel | Draagt bij aan | Bron | Features |
|---|---|---|---|---|---|
| <a id="epic-0001"></a>epic-0001 | Gezamenlijke taal en standaard | Ketenpartijen spreken dezelfde taal: één begrippenkader en uniforme leeruitkomstdefinities, aangesloten op landelijke referentiemodellen. | [doel-0001](#doel-0001) | [Begrippenkader](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/leerroute-uitwerking/doc/begrippenkader.md) | [features](#381-gezamenlijke-taal-en-standaard) |
| <a id="epic-0002"></a>epic-0002 | Onderwijsaanbod specificeren en ontsluiten | Elke ketenpartij werkt met dezelfde actuele onderwijsspecificaties en hetzelfde aanbod uit de onderwijscatalogus. | [doel-0002](#doel-0002) | [Scenario 1.1](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/scenario-1.1-regulier-happyflow.md) | [features](#382-onderwijsaanbod-specificeren-en-ontsluiten) |
| <a id="epic-0003"></a>epic-0003 | Aanbod plannen en roosteren | Studenten krijgen tijdig haalbaar, gefaseerd en geroosterd aanbod, met heldere terugkoppeling op hun keuzes. | [doel-0002](#doel-0002) | [Scenario 1.1](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/scenario-1.1-regulier-happyflow.md) | [features](#383-aanbod-plannen-en-roosteren) |
| <a id="epic-0004"></a>epic-0004 | Betrouwbare en vervangbare koppelingen | Instellingen vervangen componenten zonder ketenimpact, dankzij betrouwbare, veilige en versioneerbare koppelingen. | [doel-0002](#doel-0002) | [Architectuurprincipes, OKx-AP04](../../Referentiemateriaal/principes/principes.md) | [features](#384-betrouwbare-en-vervangbare-koppelingen) |
| <a id="epic-0005"></a>epic-0005 | Standaard beproeven en adopteren | Pilotscholen, instellingen en leveranciers implementeren en adopteren de standaard, beproefd in pilots. | [doel-0002](#doel-0002) | [Meetingverslag 17 april](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/meetings/20260417_okx_kernteam_inhoud_uitwerken_studentkeuze_roostering_planning_pocs/summary.md#stakeholdermanagement-en-adoptiestrategie) | [features](#385-standaard-beproeven-en-adopteren) |
| <a id="epic-0006"></a>epic-0006 | Student kiest onderwijsspecificaties | De student kiest zijn onderwijsspecificaties vrij en instellingsonafhankelijk, met zekerheid dat die keuze geldig is. | [doel-0003](#doel-0003) | [ADR 0012](../../Referentiemateriaal/adr/0012-leerroute-en-leertraject.md) | [features](#386-student-kiest-onderwijsspecificaties) |
| <a id="epic-0007"></a>epic-0007 | Keuze en verbintenis vastleggen | Keuze, intekening en verbintenis staan herleidbaar vast en zijn consistent bekend bij alle betrokken systemen. | [doel-0003](#doel-0003) | [Persona Jochem, instellingsjourney](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/leerroute-uitwerking/doc/persona_jochem.md#instellingsjourney) | [features](#387-keuze-en-verbintenis-vastleggen) |
| <a id="epic-0008"></a>epic-0008 | Voortgang en resultaat op leeruitkomsten | Voortgang en resultaten op leeruitkomsten zijn instellingsoverstijgend herleidbaar voor student en instelling. | [doel-0003](#doel-0003) | [Uitgangspunt U6](#9-uitgangspunten-voor-koppelingen) | [features](#388-voortgang-en-resultaat-op-leeruitkomsten) |


<!-- pagina-einde -->

### 3.8 Features

Laag 3 van de [requirementsboom](#3-requirementsboom): afgebakend gedrag per [epic](#37-epics). De ouder staat per rij in de kolom Epic en als groepering in de sectiekop; de kolom Stories linkt per feature naar zijn uitgewerkte [stories](#39-stories), of draagt "geen" zolang die uitwerking ontbreekt.

#### 3.8.1 [Gezamenlijke taal en standaard](#epic-0001)

| Id | Feature | Omschrijving | Bron | Epic | Stories |
|---|---|---|---|---|---|
| <a id="feature-0001"></a>feature-0001 | Formele begrippenlijst als artefact | Alle informatiemodellen en data gebruiken eenduidige termen, herleidbaar tot één vastgestelde begrippenlijst. | [Sparsessie 5 augustus](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/agent-artifacts/research/20260806_0837_requirementsboom-extractie.md#meetingbronnen-die-alleen-extern-zijn-vastgelegd) | [epic-0001](#epic-0001) | geen |
| <a id="feature-0002"></a>feature-0002 | Uitlijning met ROSA en KOI | Instellingen en landelijke systemen herkennen dezelfde begrippen, zonder eigen vertaalslag naar ROSA (Referentie Onderwijs Sector Architectuur) of KOI (Kernmodel Onderwijsinformatie). | [Meetingverslag 30 april](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/meetings/20260430_nde_nvd_klus53_allignment_OKx_referentiekader/summary.md#executive-summary) | [epic-0001](#epic-0001) | geen |
| <a id="feature-0003"></a>feature-0003 | N:M-cardinaliteit en prerequisite-relaties | Systemen leggen relaties tussen leeruitkomsten, onderdelen en voorwaarden (prerequisites) eenduidig vast, ook waar één leeruitkomst meerdere onderdelen raakt. | [Informatie-en-gegevensmodellen, regels bij de schema's](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/regels.md) | [epic-0001](#epic-0001) | geen |
| <a id="feature-0004"></a>feature-0004 | Eenduidige regelevaluatie (conformance) | Elk systeem berekent voor dezelfde keuzeregel dezelfde uitkomst, een voorwaarde voor conformance-toetsing. | [Keuze-requirements R6](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/student-keuze/keuze-requirements.md#6-requirements) | [epic-0001](#epic-0001) | geen |
| <a id="feature-0005"></a>feature-0005 | Koppeling versus koppelvlak als vaste terminologie | Alle betrokkenen gebruiken de termen koppeling en koppelvlak eenduidig en zonder onderlinge verwarring. | [Uitgangspunt U2](#9-uitgangspunten-voor-koppelingen) | [epic-0001](#epic-0001) | geen |
| <a id="feature-0006"></a>feature-0006 | Engelse veldnamen met Nederlandse mapping | Systemen gebruiken Engelstalige veldnamen die eenduidig terugvoeren op de eerdere Nederlandse veldnamen. | [Mapping veldnamen](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/mapping.md) | [epic-0001](#epic-0001) | geen |

#### 3.8.2 [Onderwijsaanbod specificeren en ontsluiten](#epic-0002)

| Id | Feature | Omschrijving | Bron | Epic | Stories |
|---|---|---|---|---|---|
| <a id="feature-0007"></a>feature-0007 | Catalogus vullen vanuit curriculumontwerp | Alle ketenpartijen binnen de instelling vertrouwen op één actuele, formeel vastgestelde bron voor haar onderwijsspecificaties. | [ADR 0002](../../Referentiemateriaal/adr/0002-prioriteitsketen-catalogus-drielagen-fundament.md) | [epic-0002](#epic-0002) | geen |
| <a id="feature-0008"></a>feature-0008 | Hiërarchische, refereerbare onderwijsspecificatiestructuur | Elk onderdeel van de onderwijsspecificatie is eenduidig herleidbaar en herbruikbaar, ook over leerwegen en doelgroepvarianten heen. | [Meetingverslag 10 juli, besluiten](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/meetings/20260710_okx_kernteam_inhoud_specificatie_uitwerken_OC_P/summary.md#besluiten) en [technische details](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/meetings/20260710_okx_kernteam_inhoud_specificatie_uitwerken_OC_P/summary.md#technische--implementatiedetails) | [epic-0002](#epic-0002) | [story-0001](#story-0001) |
| <a id="feature-0009"></a>feature-0009 | Stabiele identiteit en versionering van specificaties | Verwijzingen van afnemers naar een specificatie blijven geldig, ook na inhoudelijke wijzigingen. | [Regels bij de schema's](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/regels.md) | [epic-0002](#epic-0002) | [story-0002](#story-0002); [story-0030](#story-0030); [story-0032](#story-0032) |
| <a id="feature-0010"></a>feature-0010 | Leeromgeving inrichten op de specificatie | De leeromgeving is altijd inhoudelijk consistent met de specificatie, met ruimte voor eigen invulling op lesniveau. | [Koppeling Leeromgeving inrichten](../onderwijsaanbod/Koppelingen/leeromgeving-inrichten.md) | [epic-0002](#epic-0002) | [story-0003](#story-0003); [story-0029](#story-0029); [story-0031](#story-0031) |

#### 3.8.3 [Aanbod plannen en roosteren](#epic-0003)

| Id | Feature | Omschrijving | Bron | Epic | Stories |
|---|---|---|---|---|---|
| <a id="feature-0011"></a>feature-0011 | Drie stadia van onderwijsaanbod | Systemen onderscheiden betrouwbaar in welke fase het aanbod verkeert, van specificatie tot concreet rooster. | [Begrippenkader, stadia van onderwijsaanbod](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/leerroute-uitwerking/doc/begrippenkader.md#stadia-van-onderwijsaanbod-specificatie-planbaar-geroosterd) | [epic-0003](#epic-0003) | [story-0004](#story-0004); [story-0005](#story-0005) |
| <a id="feature-0012"></a>feature-0012 | Planbaarheid als rijpheidskenmerk | Planners plannen zonder giswerk op elke horizon: meerjaren-, jaar- en periodeplanning kennen elk hun vooraf vastgelegde gegevensset in de specificatie. | [Kaderscenario leerroute 1](../../Referentiemateriaal/kaderscenario%27s/leerroute-1-regulier.md) | [epic-0003](#epic-0003) | geen |
| <a id="feature-0013"></a>feature-0013 | Geldig, gefaseerd aanbod afleiden | Het geplande aanbod is altijd geldig en sluit in de tijd logisch aan op de vereiste leeruitkomsten. | [Keuze-requirements R9 en R11](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/student-keuze/keuze-requirements.md#6-requirements) | [epic-0003](#epic-0003) | [story-0006](#story-0006); [story-0007](#story-0007); [story-0008](#story-0008); [story-0026](#story-0026); [story-0028](#story-0028) |
| <a id="feature-0014"></a>feature-0014 | Eigenaarschap van het aanbodobject | Planninggegevens en specificatie-inhoud blijven gescheiden; het aanbodobject bevat geen dubbele of verouderde specificatiegegevens. | [Meetingverslag 10 juli](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/meetings/20260710_okx_kernteam_inhoud_specificatie_uitwerken_OC_P/summary.md#besluiten) | [epic-0003](#epic-0003) | geen |
| <a id="feature-0015"></a>feature-0015 | Haalbaarheid van keuze en ontwerp toetsen | De student weet vóór bevestiging of zijn definitieve keuze haalbaar is, via acceptatie, afwijzing of een alternatief. | [ADR 0015](../../Referentiemateriaal/adr/0015-request-for-offering-haalbaarheidstoets-tussen-sks-en-planning.md) | [epic-0003](#epic-0003) | [story-0009](#story-0009) |

#### 3.8.4 [Betrouwbare en vervangbare koppelingen](#epic-0004)

| Id | Feature | Omschrijving | Bron | Epic | Stories |
|---|---|---|---|---|---|
| <a id="feature-0016"></a>feature-0016 | Betrouwbaar berichtenverkeer | Consumenten missen nooit een mutatie en verwerken elk bericht eenmalig en in de juiste volgorde. | [Uitgangspunten U4 en U5](#9-uitgangspunten-voor-koppelingen) | [epic-0004](#epic-0004) | [story-0010](#story-0010); [story-0011](#story-0011) |
| <a id="feature-0017"></a>feature-0017 | Authenticatie via OAuth 2.0 Client Credentials | Alleen geautoriseerde consumenten krijgen toegang tot endpoints, via één gedeeld mechanisme voor alle koppelvlakken. | [Auth-standaard](#8-auth-standaard-voor-koppelvlakken) | [epic-0004](#epic-0004) | geen |
| <a id="feature-0018"></a>feature-0018 | Maximaal twee actieve major versies | Afnemers hebben altijd voldoende tijd om over te stappen naar een nieuwe major versie. | [Meetingverslag 14 juli](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/meetings/20260714_SI_afstemming_PR_specificatie_uitwerking_P_en_R/summary.md#progress) | [epic-0004](#epic-0004) | geen |
| <a id="feature-0019"></a>feature-0019 | Intra-instelling eerst, federatie gefaseerd | Instellingen gebruiken koppelingen eerst betrouwbaar binnen de eigen instelling, vóór cross-instelling uitbreiding nodig is. | [Uitgangspunt U10](#9-uitgangspunten-voor-koppelingen) | [epic-0004](#epic-0004) | geen |

#### 3.8.5 [Standaard beproeven en adopteren](#epic-0005)

| Id | Feature | Omschrijving | Bron | Epic | Stories |
|---|---|---|---|---|---|
| <a id="feature-0020"></a>feature-0020 | Standaard beproeven met pilotscholen | De standaard is bij pilotinstellingen in de praktijk beproefd voordat bredere adoptie start. | [Meetingverslag 17 april, POC-scholen](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/meetings/20260417_okx_kernteam_inhoud_uitwerken_studentkeuze_roostering_planning_pocs/summary.md#voortgang-en-selectie-van-de-poc-scholen) | [epic-0005](#epic-0005) | geen |
| <a id="feature-0021"></a>feature-0021 | Kennisopbouw bij instellingen | Instellingen beschikken over de kennis om de standaard en de onderliggende referentiearchitectuur toe te passen. | [Meetingverslag 17 april, MORA en kennisoverdracht](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/meetings/20260417_okx_kernteam_inhoud_uitwerken_studentkeuze_roostering_planning_pocs/summary.md#uitdagingen-rondom-de-mora-en-kennisoverdracht) | [epic-0005](#epic-0005) | geen |
| <a id="feature-0022"></a>feature-0022 | Leveranciersafspraken borgen via richtlijnen | Afspraken met leveranciers zijn geborgd zodat implementaties de standaard blijven volgen. | [Meetingverslag 17 april, EduV en borging](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/meetings/20260417_okx_kernteam_inhoud_uitwerken_studentkeuze_roostering_planning_pocs/summary.md#status-van-eduv-en-potentiële-borging-integratiestandaarden) | [epic-0005](#epic-0005) | geen |
| <a id="feature-0023"></a>feature-0023 | Feedbackloop met leveranciers en scholen | Specificaties zijn aangescherpt op basis van praktijkervaring van leveranciers en scholen. | [Meetingverslag 17 april, adoptiestrategie](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/meetings/20260417_okx_kernteam_inhoud_uitwerken_studentkeuze_roostering_planning_pocs/summary.md#stakeholdermanagement-en-adoptiestrategie) | [epic-0005](#epic-0005) | geen |

#### 3.8.6 [Student kiest onderwijsspecificaties](#epic-0006)

| Id | Feature | Omschrijving | Bron | Epic | Stories |
|---|---|---|---|---|---|
| <a id="feature-0024"></a>feature-0024 | Kiesbaarheid bepalen | Voor elke student staat op elk niveau vast welke onderwijsspecificaties hij mag kiezen (eligibility). | [Keuze-requirements R1](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/student-keuze/keuze-requirements.md#6-requirements) | [epic-0006](#epic-0006) | [story-0012](#story-0012); [story-0013](#story-0013); [story-0014](#story-0014) |
| <a id="feature-0025"></a>feature-0025 | Keuzecriteria als queryparameters op de aanbodquery | Systemen doorzoeken het onderwijsaanbod met precieze, herbruikbare criteria die rechtstreeks uit de leervraag volgen. | [ADR 0007](../../Referentiemateriaal/adr/0007-student-keuze-criteria-als-query-parameters-onderwijs-aanbod.md) | [epic-0006](#epic-0006) | geen |
| <a id="feature-0026"></a>feature-0026 | Regelsets los van items, met min/max-keuzeregels | Beheerders wijzigen regelsets los van catalogusitems; keuzeregels leggen per benoemd bereik vast hoeveel er minimaal en maximaal gekozen wordt. | [Keuze-requirements R2 en R5](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/student-keuze/keuze-requirements.md#6-requirements) | [epic-0006](#epic-0006) | [story-0015](#story-0015); [story-0016](#story-0016); [story-0017](#story-0017); [story-0018](#story-0018) |
| <a id="feature-0027"></a>feature-0027 | Leeruitkomst-id's als verbindende sleutels in keuzeregels | Systemen wisselen keuzegegevens uit zonder de inhoud van leeruitkomsten te hoeven delen. | [ADR 0026](../../Referentiemateriaal/adr/0026-leeruitkomst-als-verbindende-sleutel.md) en [Keuze-requirements R14 en R15](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/student-keuze/keuze-requirements.md#6-requirements) | [epic-0006](#epic-0006) | geen |
| <a id="feature-0028"></a>feature-0028 | Regelsets versioneren voor verantwoording | Achteraf staat vast welke regelversie gold bij een keuze, nodig voor de diplomaverantwoording. | [Keuze-requirements R17](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/student-keuze/keuze-requirements.md#6-requirements) | [epic-0006](#epic-0006) | geen |
| <a id="feature-0029"></a>feature-0029 | Bottom-up en top-down samenstellen | Een opleiding is van bovenaf en van onderop samen te stellen, met dezelfde onderliggende onderdelen als uitkomst. | [Keuze-requirements R13](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/student-keuze/keuze-requirements.md#6-requirements) | [epic-0006](#epic-0006) | [story-0019](#story-0019) |

#### 3.8.7 [Keuze en verbintenis vastleggen](#epic-0007)

| Id | Feature | Omschrijving | Bron | Epic | Stories |
|---|---|---|---|---|---|
| <a id="feature-0030"></a>feature-0030 | Verbintenis als toestandsmachine per niveau | Systemen en actoren stellen op elk niveau, van programma tot toets, de actuele status van de verbintenis vast. | [Begrippenkader, stadia van onderwijsverbintenis](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/leerroute-uitwerking/doc/begrippenkader.md#stadia-van-onderwijsverbintenis-aangemeld-ingeschreven-deelnemend-afgerond) | [epic-0007](#epic-0007) | [story-0025](#story-0025); [story-0027](#story-0027) |
| <a id="feature-0031"></a>feature-0031 | Keuze gescheiden van inschrijving en resultaat | Studentkeuze staat als eigen verantwoordelijkheid los van de formele inschrijving en van resultaat en voortgang. | [ADR 0014](../../Referentiemateriaal/adr/0014-splitsing-inschrijving-rodkrs-en-studentkeuze-sks.md) en [ADR 0009](../../Referentiemateriaal/adr/0009-sks-svs-rollenverdeling-keuze-vs-resultaat-voortgang.md) | [epic-0007](#epic-0007) | geen |
| <a id="feature-0032"></a>feature-0032 | Examenplanwijzigingen alleen na impactanalyse | Een wijziging in het examenplan raakt lopende verbintenissen nooit ongecontroleerd. | [Koppeling Examenplanwijziging toetsen](../nog-geen-keten/Koppelingen/examenplanwijziging-toetsen.md#acceptatietoets-bij-wijziging-examenplan) | [epic-0007](#epic-0007) | [story-0020](#story-0020) |

#### 3.8.8 [Voortgang en resultaat op leeruitkomsten](#epic-0008)

| Id | Feature | Omschrijving | Bron | Epic | Stories |
|---|---|---|---|---|---|
| <a id="feature-0033"></a>feature-0033 | Resultaatstructuur inrichten en resultaten registreren | Elk onderwijsresultaat koppelt gewogen en herleidbaar aan de behaalde leeruitkomsten van de student. | [ADR 0022](../../Referentiemateriaal/adr/0022-resultaatbegrippen-conform-rosa-koi.md) | [epic-0008](#epic-0008) | [story-0021](#story-0021); [story-0022](#story-0022); [story-0023](#story-0023) |
| <a id="feature-0034"></a>feature-0034 | Voorwaarden vooraf uitgedrukt in behaalde leeruitkomsten | Een voorwaarde vooraf (prerequisite) is uitgedrukt in behaalde leeruitkomsten, niet in doorlopen specificaties; via welke route de student de leeruitkomst behaalde doet er niet toe. | [Keuze-requirements R7](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/student-keuze/keuze-requirements.md#6-requirements) | [epic-0008](#epic-0008) | geen |
| <a id="feature-0035"></a>feature-0035 | Aanvullend resultaat-koppelvlak voor bewijsvoering | Afnemers beschikken naast de verbintenisstatus over rijkere bewijsvoering van resultaten op leeruitkomstniveau. | [Begrippenkader, stadia van onderwijsverbintenis](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/leerroute-uitwerking/doc/begrippenkader.md#stadia-van-onderwijsverbintenis-aangemeld-ingeschreven-deelnemend-afgerond) | [epic-0008](#epic-0008) | geen |
| <a id="feature-0036"></a>feature-0036 | Toetsing zodra het leeruitkomst-niveau is behaald | De student kan toetsen zodra het vereiste niveau van de leeruitkomsten is behaald, ook zonder elke leergelegenheid te hebben bijgewoond. | [Scenario 3.1](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/scenario-3.1-versnellen-by-design.md) | [epic-0008](#epic-0008) | [story-0024](#story-0024) |


<!-- pagina-einde -->

### 3.9 Stories

Laag 4 van de [requirementsboom](#3-requirementsboom): toetsbare wensen van één actor, per uitgewerkte [epic](#37-epics). Een story traceert via zijn feature terug naar de epic; de kolom Ingevuld door linkt naar de berichtstroom in een [koppeling](#5-koppelingen) die de story realiseert. Die stroom noemt de koppelvlakdiensten en het interactiepatroon waarmee dat gebeurt.

#### 3.9.1 [Onderwijsaanbod specificeren en ontsluiten](#epic-0002)

| Id | Story | Feature | Bron | Ingevuld door |
|---|---|---|---|---|
| <a id="story-0001"></a>story-0001 | Als onderwijsontwerper wil ik dat de keten bij publicatie valideert dat de studielast (studiebelastingsuren en studiepunten, SBU/EC) van onderliggende delen optelt naar het bovenliggende niveau, zodat een aggregatiefout tot terugdraaien (rollback) leidt. | [feature-0008 Hiërarchische, refereerbare onderwijsspecificatiestructuur](#feature-0008) | [ADR 0037](../../Referentiemateriaal/adr/0037-aggregatie-invariant-studielast.md) | geen |
| <a id="story-0002"></a>story-0002 | Als planner wil ik dat bij een specificatie-update de vorige versie actief blijft voor lopend aanbod en de nieuwe alleen op nieuw aanbod geldt, zodat lopende planningen niet breken. | [feature-0009 Stabiele identiteit en versionering van specificaties](#feature-0009) | [Koppeling Late wijziging toetsen](../bijsturen/Koppelingen/late-wijziging-toetsen.md) | [Acceptatietoets bij late wijziging](../bijsturen/Koppelingen/late-wijziging-toetsen.md#acceptatietoets-bij-late-wijziging) |
| <a id="story-0003"></a>story-0003 | Als onderwijsontwikkelaar wil ik dat het leermanagementsysteem de gelegde leermiddelkoppeling als eigen resource terugmeldt, zodat de catalogus die kan ophalen en tonen bij het aanbod. | [feature-0010 Leeromgeving inrichten op de specificatie](#feature-0010) | [Koppeling Leeromgeving inrichten](../onderwijsaanbod/Koppelingen/leeromgeving-inrichten.md) | [Leeromgeving inrichten en leermiddelkoppeling melden](../onderwijsaanbod/Koppelingen/leeromgeving-inrichten.md#leeromgeving-inrichten-en-leermiddelkoppeling-melden) |
| <a id="story-0029"></a>story-0029 | Als onderwijsontwikkelaar wil ik dat het leermanagementsysteem na de beschikbaar-melding de specificatiestructuur ophaalt, de leeromgeving inricht en de uitkomst van de inrichting met referentie terugmeldt, zodat de catalogus weet of de leeromgeving klaarstaat. | [feature-0010 Leeromgeving inrichten op de specificatie](#feature-0010) | [Koppeling Leeromgeving inrichten](../onderwijsaanbod/Koppelingen/leeromgeving-inrichten.md) | [Leeromgeving inrichten en leermiddelkoppeling melden](../onderwijsaanbod/Koppelingen/leeromgeving-inrichten.md#leeromgeving-inrichten-en-leermiddelkoppeling-melden) |
| <a id="story-0030"></a>story-0030 | Als planner wil ik bij een specificatiewijziging alleen het verschil met de vorige versie kunnen ophalen, zodat ik de planning kan bijwerken zonder de volledige structuur opnieuw te verwerken. | [feature-0009 Stabiele identiteit en versionering van specificaties](#feature-0009) | [Koppeling Onderwijsspecificatie ophalen](#510-onderwijsspecificatie-ophalen) | [Specificatiewijziging melden](#5103-specificatiewijziging-melden) |
| <a id="story-0031"></a>story-0031 | Als onderwijsontwikkelaar wil ik dat het leermanagementsysteem zijn inrichting bijwerkt op het verschil met de vorige specificatieversie, zodat een wijziging niet de volledige structuur opnieuw hoeft te doorlopen. | [feature-0010 Leeromgeving inrichten op de specificatie](#feature-0010) | [Koppeling Leeromgeving bijwerken](../onderwijsaanbod/Koppelingen/leeromgeving-bijwerken.md) | [Inrichting bijwerken na wijziging](../onderwijsaanbod/Koppelingen/leeromgeving-bijwerken.md#inrichting-bijwerken-na-wijziging) |
| <a id="story-0032"></a>story-0032 | Als beheerder van de onderwijscatalogus wil ik een statuswijziging kunnen melden die niet aan een nieuwe versie hangt, zoals van gepubliceerd naar gedeactiveerd, zodat afnemers hun afgeleide status bijwerken zonder herplanronde. | [feature-0009 Stabiele identiteit en versionering van specificaties](#feature-0009) | [Koppeling Specificatiestatus volgen](../onderwijsaanbod/Koppelingen/specificatiestatus-volgen.md) | [Specificatiestatus gewijzigd melden](../onderwijsaanbod/Koppelingen/specificatiestatus-volgen.md#specificatiestatus-gewijzigd-melden) |

#### 3.9.2 [Aanbod plannen en roosteren](#epic-0003)

| Id | Story | Feature | Bron | Ingevuld door |
|---|---|---|---|---|
| <a id="story-0004"></a>story-0004 | Als roosteraar wil ik geroosterd aanbod per periode publiceren en beschikbaar stellen aan student en docent, zodat latere perioden planbaar blijven. | [feature-0011 Drie stadia van onderwijsaanbod](#feature-0011) | [Scenario 1.1](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/scenario-1.1-regulier-happyflow.md) | geen |
| <a id="story-0005"></a>story-0005 | Als student wil ik voor de start van het onderwijs toegang tot het leermanagementsysteem en mijn periode-rooster krijgen, zodat ik op de eerste lesdag kan beginnen. | [feature-0011 Drie stadia van onderwijsaanbod](#feature-0011) | [Scenario 1.1](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/scenario-1.1-regulier-happyflow.md) | geen |
| <a id="story-0006"></a>story-0006 | Als planner wil ik dat de catalogus een planbaar geworden specificatie met een dun event (id en versie) meldt en ik de structuur of delta kan ophalen, zodat ik er opleidingsaanbod van kan maken. | [feature-0013 Geldig, gefaseerd aanbod afleiden](#feature-0013) | [Koppeling Onderwijsspecificatie ophalen](#510-onderwijsspecificatie-ophalen) | [Specificatie beschikbaar melden](#5102-specificatie-beschikbaar-melden) |
| <a id="story-0007"></a>story-0007 | Als onderwijsontwikkelaar wil ik dat planning de uitkomst van het planproces met referentie naar het opleidingsaanbod terugmeldt, zodat de catalogus weet of de specificatie planbaar bleek. | [feature-0013 Geldig, gefaseerd aanbod afleiden](#feature-0013) | [Koppeling Opleidingsaanbod aanmaken](../onderwijsaanbod/Koppelingen/opleidingsaanbod-aanmaken.md) | [Planuitkomst melden](../onderwijsaanbod/Koppelingen/opleidingsaanbod-aanmaken.md#planuitkomst-melden) en [Planning niet gelukt melden](../onderwijsaanbod/Koppelingen/opleidingsaanbod-aanmaken.md#planning-niet-gelukt-melden) |
| <a id="story-0008"></a>story-0008 | Als planner wil ik per combinatie keuzedeel, locatie en periode bepalen hoeveel groepen ik beschikbaar stel, zodat keuzes stabiel tussen systemen uitwisselbaar zijn. | [feature-0013 Geldig, gefaseerd aanbod afleiden](#feature-0013) | [Keuze-requirements R4](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/student-keuze/keuze-requirements.md#6-requirements) | geen |
| <a id="story-0026"></a>story-0026 | Als planner wil ik leergelegenheden uit een latere periode vervroegd kunnen roosteren en hun capaciteit kunnen uitbreiden voor een versnellende student, zodat versnelling zonder herontwerp van de route kan. | [feature-0013 Geldig, gefaseerd aanbod afleiden](#feature-0013) | [Scenario 1.3](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/scenario-1.3-regulier-versnelling-by-accident.md) | geen |
| <a id="story-0028"></a>story-0028 | Als student wil ik gemiste leergelegenheden in een latere periode kunnen inhalen, zodat ik met beperkte uitloop mijn diploma haal. | [feature-0013 Geldig, gefaseerd aanbod afleiden](#feature-0013) | [Scenario 1.2](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/scenario-1.2-regulier-vertraging-by-accident.md) | geen |
| <a id="story-0009"></a>story-0009 | Als onderwijsontwerper wil ik dat het planningssysteem mijn concept-programma met een snelle toets (quick scan) op realiseerbaarheid beoordeelt, zodat ik het ontwerp vóór publicatie kan aanpassen. | [feature-0015 Haalbaarheid van keuze en ontwerp toetsen](#feature-0015) | [Archief leerroute-uitwerking §19, F3](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/leerroute-uitwerking/doc/archief-conceptmodellen.md#19-faalmatrix--overzicht-ketenfaalmodi) | geen |

#### 3.9.3 [Betrouwbare en vervangbare koppelingen](#epic-0004)

| Id | Story | Feature | Bron | Ingevuld door |
|---|---|---|---|---|
| <a id="story-0010"></a>story-0010 | Als beheerder van een afnemend systeem wil ik een afleveradres met event-typen kunnen registreren voordat events afgeleverd worden, zodat de aflevering vastligt. | [feature-0016 Betrouwbaar berichtenverkeer](#feature-0016) | [Koppeling Afleverabonnement registreren](#511-afleverabonnement-registreren) | [Abonnement registreren](#5112-abonnement-registreren) |
| <a id="story-0011"></a>story-0011 | Als beheerder van een afnemend systeem wil ik na een gemist of onverwerkbaar event de gepubliceerde specificaties en aanbod-instanties opnieuw kunnen opvragen, zodat uitval geen informatie kost. | [feature-0016 Betrouwbaar berichtenverkeer](#feature-0016) | [Koppeling Reconciliatie](#512-reconciliatie) | [Reconciliatie na gemist event](#5122-reconciliatie-na-gemist-event) |

#### 3.9.4 [Student kiest onderwijsspecificaties](#epic-0006)

| Id | Story | Feature | Bron | Ingevuld door |
|---|---|---|---|---|
| <a id="story-0012"></a>story-0012 | Als student wil ik dezelfde opleiding by design in een lager tempo kunnen volgen, bijvoorbeeld vier in plaats van drie jaar, zodat ik studeren met werk en gezin kan combineren. | [feature-0024 Kiesbaarheid bepalen](#feature-0024) | [Scenario 2.1](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/scenario-2.1-temporiseren-by-design.md) | geen |
| <a id="story-0013"></a>story-0013 | Als student wil ik eerst de door mijn instelling voorgesorteerde keuzedelen zien, zodat ik gericht kan kiezen binnen mijn leerroute en keuzedeelruimte. | [feature-0024 Kiesbaarheid bepalen](#feature-0024) | [Persona Jochem, kiezen keuzedelen (instellingsjourney)](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/leerroute-uitwerking/doc/persona_jochem.md#instellingsjourney-kiezen-keuzedelen) | geen |
| <a id="story-0014"></a>story-0014 | Als student wil ik alleen keuzedelen als kiesbaar zien wanneer ze op mijn locatie en in mijn periode beschikbaar zijn, zodat ik geen onhaalbare keuze maak. | [feature-0024 Kiesbaarheid bepalen](#feature-0024) | [Keuze-requirements R3](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/student-keuze/keuze-requirements.md#6-requirements) | geen |
| <a id="story-0015"></a>story-0015 | Als planner wil ik dezelfde voorwaarde-regel gebruiken die het keuzemoment stuurde, zodat keuze en rooster niet uiteenlopen. | [feature-0026 Regelsets los van items, met min/max-keuzeregels](#feature-0026) | [Keuze-requirements R8](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/student-keuze/keuze-requirements.md#6-requirements) | geen |
| <a id="story-0016"></a>story-0016 | Als instelling wil ik naast algemene en beroepsspecifieke keuzedelen eigen kiesbaarheidsklassen kunnen toevoegen, zodat de indeling niet vastligt. | [feature-0026 Regelsets los van items, met min/max-keuzeregels](#feature-0026) | [Keuze-requirements R10](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/student-keuze/keuze-requirements.md#6-requirements) | geen |
| <a id="story-0017"></a>story-0017 | Als beheerder wil ik een keuzedeelprogramma via een regelset over opleidingen heen kunnen hergebruiken, zodat ik hetzelfde keuzedeel niet per opleiding opnieuw definieer. | [feature-0026 Regelsets los van items, met min/max-keuzeregels](#feature-0026) | [Informatie-en-gegevensmodellen, regels bij de schema's](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/regels.md) | geen |
| <a id="story-0018"></a>story-0018 | Als instelling wil ik dezelfde regelvorm op elk specificatieniveau en op leeruitkomsten van elke orde kunnen toepassen, zodat keuzedelen nu en losse leeronderdelen straks dezelfde regels volgen. | [feature-0026 Regelsets los van items, met min/max-keuzeregels](#feature-0026) | [Keuze-requirements R16](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/student-keuze/keuze-requirements.md#6-requirements) | geen |
| <a id="story-0019"></a>story-0019 | Als student wil ik mijn opleiding van onderop uit losse leeronderdelen kunnen samenstellen, zodat ik dezelfde leeruitkomsten bereik als via de nominale route van bovenaf. | [feature-0029 Bottom-up en top-down samenstellen](#feature-0029) | [Keuze-requirements R13](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/student-keuze/keuze-requirements.md#6-requirements) | geen |

#### 3.9.5 [Keuze en verbintenis vastleggen](#epic-0007)

| Id | Story | Feature | Bron | Ingevuld door |
|---|---|---|---|---|
| <a id="story-0025"></a>story-0025 | Als student wil ik dat mijn verbintenis bij uitval wordt onderbroken en daarna hervat, zodat mijn opleiding na de uitval gewoon doorloopt. | [feature-0030 Verbintenis als toestandsmachine per niveau](#feature-0030) | [Scenario 1.2](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/scenario-1.2-regulier-vertraging-by-accident.md) | geen |
| <a id="story-0027"></a>story-0027 | Als instelling wil ik per werkproces de actuele verbintenisstatus kunnen vaststellen, zodat zichtbaar is dat een student in totaal op tempo is maar per werkproces uit ritme. | [feature-0030 Verbintenis als toestandsmachine per niveau](#feature-0030) | [Scenario 1.4](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/scenario-1.4-regulier-hybride-by-accident.md) | geen |
| <a id="story-0020"></a>story-0020 | Als examencommissie wil ik dat een examenplanwijziging op een resultaatstructuur waarop verbintenissen lopen eerst een acceptatietoets doorloopt, zodat lopende verbintenissen beschermd blijven. | [feature-0032 Examenplanwijzigingen alleen na impactanalyse](#feature-0032) | [Koppeling Examenplanwijziging toetsen](../nog-geen-keten/Koppelingen/examenplanwijziging-toetsen.md) | [Acceptatietoets bij wijziging examenplan](../nog-geen-keten/Koppelingen/examenplanwijziging-toetsen.md#acceptatietoets-bij-wijziging-examenplan) |

#### 3.9.6 [Voortgang en resultaat op leeruitkomsten](#epic-0008)

| Id | Story | Feature | Bron | Ingevuld door |
|---|---|---|---|---|
| <a id="story-0021"></a>story-0021 | Als docent wil ik tijdens de uitvoering per les de verbintenistoestand (Association.state) van studenten muteren en resultaten vastleggen, zodat voortgang en resultaat herleidbaar zijn. | [feature-0033 Resultaatstructuur inrichten en resultaten registreren](#feature-0033) | [Scenario 1.1](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/leerroute-uitwerking/doc/scenario-uitwerkingen/scenario-1.1-regulier-happyflow.md) | geen |
| <a id="story-0022"></a>story-0022 | Als onderwijsontwikkelaar wil ik dat het studentinformatiesysteem na de beschikbaar-melding de specificatiestructuur en de resultaatstructuur ophaalt en het nominale template inricht, zodat het onderwijs administratief klaarstaat. | [feature-0033 Resultaatstructuur inrichten en resultaten registreren](#feature-0033) | [Koppeling Nominaal template inrichten](#59-nominaal-template-inrichten) | [Nominaal template en resultaatstructuur inrichten](#592-nominaal-template-en-resultaatstructuur-inrichten) |
| <a id="story-0023"></a>story-0023 | Als onderwijsontwikkelaar wil ik dat het studentinformatiesysteem de uitkomst van de inrichting met referentie terugmeldt, zodat de catalogus weet of het onderwijs klaarstaat. | [feature-0033 Resultaatstructuur inrichten en resultaten registreren](#feature-0033) | [Koppeling Nominaal template inrichten](#59-nominaal-template-inrichten) | [Nominaal template en resultaatstructuur inrichten](#592-nominaal-template-en-resultaatstructuur-inrichten) |
| <a id="story-0024"></a>story-0024 | Als student wil ik vrijstellingen kunnen aanvragen op basis van eerder behaalde resultaten of aangetoonde competenties, zodat ik mijn opleiding versneld kan afronden. | [feature-0036 Toetsing zodra het leeruitkomst-niveau is behaald](#feature-0036) | [Persona Linda, examineren](https://github.com/Npuls-OKx/meta/blob/bd6fc9499b283fe974fd32c87bbb9307e75e7d1b/architecture/docs/specificatie/leerroute-uitwerking/doc/persona_linda.md#examineren) | geen |


<!-- pagina-einde -->

## 4 Applicatiecomponenten

Het koppelvlak van een component is de optelsom van alle koppelingen die het raken ([instap-README](../README.md), [ADR 0021](../../Referentiemateriaal/adr/0021-koppeling-versus-koppelvlak-terminologie.md)). Deze map maakt die optelsom concreet: één document per systeem, met de [koppelvlakdiensten](../../Algemeen/Koppelvlakdiensten) die het implementeert en de [koppelingen](#5-koppelingen) waarin het optreedt. Het contract van een dienst — verplichtingen, endpoints, payloads — staat bij die dienst. Elk systeem uit de keten heeft een eigen document, ook wanneer dit pakket er nog geen dienst bij belegt: dan beschrijft het document wat het systeem voorstelt en waar het in de keten staat.


### 4.1 Ecosysteem

![Informatiestromen-hoofdplaat v1.7.2](../../Algemeen/src/informatiestromen_hoofdplaat_v1_7_2.png)

De hoofdplaat toont het volledige ecosysteem: alle informatiestromen tussen de applicatiecomponenten in de keten. Versie 1.7.2 is leidend; de legenda draagt nog de aanduiding "concept", dus de plaat is richtinggevend.



<!-- pagina-einde -->

### 4.2 Studentinformatiesysteem (SIS)

Het studentinformatiesysteem is hier de combinatie van het **kernregistratiesysteem (KRS)**, dat de inschrijving en de verbintenis vastlegt, en het **studentvolgsysteem (SVS)**, dat de individuele structuur, de voortgang en de resultaten bijhoudt. Het bezit de verbintenissen, de individuele structuren, de voortgang en de resultaten ([U3](#93-u3-resource-eigenaarschap)). Uit de catalogus haalt het twee dingen op, de onderwijsspecificatiestructuur en de resultaatstructuur, en richt daarmee het nominale template in plus de mapping van welke toetsonderdeelresultaten welke leeruitkomsten afdichten.

#### 4.2.1 Koppelvlak

![Koppelvlak van het studentinformatiesysteem op de hoofdplaat v1.7.2](../../Algemeen/src/koppelvlak_sis_krs_svs_view_ihp_v1_7_2.png)

De view toont het koppelvlak van het studentinformatiesysteem op de informatiestromen-hoofdplaat v1.7.2. Het kernregistratiesysteem (KRS) en het studentvolgsysteem (SVS) maken er deel van uit. Het studentvolgsysteem meldt afgeronde onderdelen aan het [studentkeuzesysteem](#431-koppelvlak).

![Koppelvlakdiensten en endpoints van het koppelvlak](../../Algemeen/src/diagrammen/referentie/koppelvlak-van-het-studentinformatiesysteem.png)

Dezelfde optelsom van binnen: elke koppelvlakdienst die het studentinformatiesysteem implementeert, met daaronder de endpoints waarmee het die levert. Een dienst die zelf niets aanbiedt draagt in plaats daarvan een blok dat benoemt wat hij dan doet. De plaat wordt gegenereerd uit [`src/likec4-model/componenten.c4`](../../Algemeen/src/likec4-model/componenten.c4); die bron gaat met de release mee, zodat de inhoud machinaal te lezen is en niet alleen als plaat.

#### 4.2.2 Koppelvlakdiensten

Dit component implementeert de volgende [koppelvlakdiensten](#6-koppelvlakdiensten):

- [aanmelding-inname-aanbieder](#69-aanmelding-inname-aanbieder)
- [afleverabonnement-aanbieder](#617-afleverabonnement-aanbieder)
- [afleverabonnement-afnemer](#618-afleverabonnement-afnemer)
- [onderwijsspecificatiestructuur-afnemer](#616-onderwijsspecificatiestructuur-afnemer)
- [plaatsingsgroep-aanbieder](#611-plaatsingsgroep-aanbieder)
- [resultaatstructuur-afnemer](#68-resultaatstructuur-afnemer)
- [verbintenistoestand-aanbieder](#63-verbintenistoestand-aanbieder)
- [verwerkingsuitkomst-aanbieder](#619-verwerkingsuitkomst-aanbieder)

#### 4.2.3 Koppelingen

| Koppeling | Rol |
|---|---|
| [Onderwijsspecificatie ophalen](#510-onderwijsspecificatie-ophalen) | Afnemer (SVS) |
| [Resultaatstructuur ophalen](#58-resultaatstructuur-ophalen) | Afnemer (SVS) |
| [Aanmelding aanleveren](#53-aanmelding-aanleveren) | Aanbieder (KRS) |
| [Plaatsingsgroepen ontsluiten](#55-plaatsingsgroepen-ontsluiten) | Aanbieder (KRS) |
| [Opleidingsprogrammaverbintenis ontsluiten](#54-opleidingsprogrammaverbintenis-ontsluiten) | Aanbieder (KRS) |
| [Nominaal template inrichten](#59-nominaal-template-inrichten) | Aanbieder (SVS) |


<!-- pagina-einde -->

### 4.3 Studentkeuzesysteem (SKS)

Het studentkeuzesysteem is de component waar de student zijn keuzes maakt. Het is bewust als **zelfstandige** referentiecomponent belegd en niet verspreid over portaal, catalogus of leeromgeving, zodat de keuze-interactie expliciet wordt in plaats van verborgen ([ADR 0005](../../Referentiemateriaal/adr/0005-student-keuze-systeem-zelfstandige-referentiecomponent.md)). Het draagt de keuze-interacties van de student; het studentvolgsysteem blijft bij resultaat en voortgang, en de inschrijving blijft bij het kernregistratiesysteem ([ADR 0009](../../Referentiemateriaal/adr/0009-sks-svs-rollenverdeling-keuze-vs-resultaat-voortgang.md), [ADR 0014](../../Referentiemateriaal/adr/0014-splitsing-inschrijving-rodkrs-en-studentkeuze-sks.md)).

#### 4.3.1 Koppelvlak

![Koppelvlak van het studentkeuzesysteem op de hoofdplaat v1.7.2](../../Algemeen/src/koppelvlak_sks_view_ihp_v1_7_2.png)

De view toont het koppelvlak van het studentkeuzesysteem: de optelsom van zijn koppelingen op de informatiestromen-hoofdplaat v1.7.2.

Het studentvolgsysteem meldt het studentkeuzesysteem welk opleidingsprogramma of welke onderwijseenheid de student heeft gevolgd en afgerond. Het studentkeuzesysteem laat een afgerond onderdeel daarna weg uit de keuzes. Deze stroom gaat alleen over afgeronde onderdelen; een vrijstelling hoort er niet bij.

#### 4.3.2 Koppelvlakdiensten

Dit component implementeert de volgende [koppelvlakdiensten](#6-koppelvlakdiensten):

- [afleverabonnement-aanbieder](#617-afleverabonnement-aanbieder)
- [afleverabonnement-afnemer](#618-afleverabonnement-afnemer)
- [geroosterd-onderwijsaanbod-afnemer](#66-geroosterd-onderwijsaanbod-afnemer)
- [onderwijsspecificatiestructuur-afnemer](#616-onderwijsspecificatiestructuur-afnemer)
- [plaatsingsgroep-afnemer](#612-plaatsingsgroep-afnemer)
- [verbintenistoestand-afnemer](#64-verbintenistoestand-afnemer)

#### 4.3.3 Koppelingen

| Koppeling | Rol |
|---|---|
| [Onderwijsspecificatie ophalen](#510-onderwijsspecificatie-ophalen) | Afnemer |
| [Opleidingsprogrammaverbintenis ontsluiten](#54-opleidingsprogrammaverbintenis-ontsluiten) | Afnemer |
| [Geroosterde leergelegenheden ontsluiten](#57-geroosterde-leergelegenheden-ontsluiten) | Afnemer |


<!-- pagina-einde -->

### 4.4 Planningssysteem (P)

Het planningssysteem maakt van een gepubliceerde onderwijsspecificatie planbaar `opleidingsaanbod`: het bepaalt wanneer, hoe vaak en in welke vorm het onderwijs wordt aangeboden, en meldt de referentie naar dat aanbod terug aan de catalogus. Het bezit het onderwijsaanbod ([U3](#93-u3-resource-eigenaarschap)). Het rooster zelf ligt bij het [roostersysteem](#45-roostersysteem-r).

#### 4.4.1 Koppelvlak

![Planning en roostering op de hoofdplaat v1.7.2](../../Algemeen/src/koppelvlak_p_en_r_view_ihp_v1_7_2.png)

De view toont planning en roostering samen, zoals de informatiestromen-hoofdplaat v1.7.2 ze tekent. Elk van de twee heeft wel een eigen koppelvlak: de optelsom van de koppelingen die het raken ([U2](#92-u2-koppeling-versus-koppelvlak)).

![Koppelvlakdiensten en endpoints van het koppelvlak](../../Algemeen/src/diagrammen/referentie/koppelvlak-van-het-planningssysteem.png)

Dezelfde optelsom van binnen: elke koppelvlakdienst die het planningssysteem implementeert, met daaronder de endpoints waarmee het die levert. Een dienst die zelf niets aanbiedt draagt in plaats daarvan een blok dat benoemt wat hij dan doet. De plaat wordt gegenereerd uit [`src/likec4-model/componenten.c4`](../../Algemeen/src/likec4-model/componenten.c4); die bron gaat met de release mee, zodat de inhoud machinaal te lezen is en niet alleen als plaat.

#### 4.4.2 Koppelvlakdiensten

Dit component implementeert de volgende [koppelvlakdiensten](#6-koppelvlakdiensten):

- [afleverabonnement-aanbieder](#617-afleverabonnement-aanbieder)
- [afleverabonnement-afnemer](#618-afleverabonnement-afnemer)
- [onderwijsspecificatiestructuur-afnemer](#616-onderwijsspecificatiestructuur-afnemer)
- [plaatsingsgroep-afnemer](#612-plaatsingsgroep-afnemer)
- [roosteropdracht-inname-afnemer](#614-roosteropdracht-inname-afnemer)
- [verwerkingsuitkomst-aanbieder](#619-verwerkingsuitkomst-aanbieder)
- [verwerkingsuitkomst-afnemer](#620-verwerkingsuitkomst-afnemer)

#### 4.4.3 Koppelingen

| Koppeling | Rol |
|---|---|
| [Onderwijsspecificatie ophalen](#510-onderwijsspecificatie-ophalen) | Afnemer |
| [Plaatsingsgroepen ontsluiten](#55-plaatsingsgroepen-ontsluiten) | Afnemer |
| [Leergelegenheden roosteren](#56-leergelegenheden-roosteren) | Afnemer |


<!-- pagina-einde -->

### 4.5 Roostersysteem (R)

Het roostersysteem plaatst het geplande onderwijs in tijd en ruimte: het maakt van het `opleidingsaanbod` een rooster met momenten, docenten en zalen. Het bezit het rooster, waar het planningssysteem het aanbod bezit en de catalogus de specificaties ([U3](#93-u3-resource-eigenaarschap)).

#### 4.5.1 Koppelvlak

![Planning en roostering op de hoofdplaat v1.7.2](../../Algemeen/src/koppelvlak_p_en_r_view_ihp_v1_7_2.png)

De view toont planning en roostering samen, zoals de informatiestromen-hoofdplaat v1.7.2 ze tekent. Elk van de twee heeft wel een eigen koppelvlak: de optelsom van de koppelingen die het raken ([U2](#92-u2-koppeling-versus-koppelvlak)).

#### 4.5.2 Koppelvlakdiensten

Dit component implementeert de volgende [koppelvlakdiensten](#6-koppelvlakdiensten):

- [afleverabonnement-aanbieder](#617-afleverabonnement-aanbieder)
- [afleverabonnement-afnemer](#618-afleverabonnement-afnemer)
- [geroosterd-onderwijsaanbod-aanbieder](#65-geroosterd-onderwijsaanbod-aanbieder)
- [roosteropdracht-inname-aanbieder](#613-roosteropdracht-inname-aanbieder)
- [verbintenistoestand-aanbieder](#63-verbintenistoestand-aanbieder)
- [verwerkingsuitkomst-aanbieder](#619-verwerkingsuitkomst-aanbieder)

#### 4.5.3 Koppelingen

| Koppeling | Rol |
|---|---|
| [Leergelegenheden roosteren](#56-leergelegenheden-roosteren) | Aanbieder |
| [Geroosterde leergelegenheden ontsluiten](#57-geroosterde-leergelegenheden-ontsluiten) | Aanbieder |


<!-- pagina-einde -->

### 4.6 Leermanagementsysteem (LMS)

Het leermanagementsysteem is de online leeromgeving waarin de student het onderwijs volgt. Het neemt de onderwijsspecificatiestructuur van de catalogus over, inclusief de inhoudsvelden van de leeruitkomsten die het aan de student toont, en richt daarmee de leeromgeving in. Het bezit de leermiddelkoppeling, de koppeling tussen leermiddelgroepen en specificatie ([U3](#93-u3-resource-eigenaarschap)), en meldt die terug aan de catalogus. Kiesbaarheid is niet zijn domein: in [Onderwijsspecificatie ophalen](#510-onderwijsspecificatie-ophalen) laat het de regelsets liggen ([gebruiksprofielen](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/gebruiksprofielen.md)).

#### 4.6.1 Koppelvlak

![Koppelvlak van het leermanagementsysteem op de hoofdplaat v1.7.2](../../Algemeen/src/koppelvlak_lms_view_ihp_v1_7_2.png)

De view toont het koppelvlak van het leermanagementsysteem: de optelsom van zijn koppelingen op de informatiestromen-hoofdplaat v1.7.2.

![Koppelvlakdiensten en endpoints van het koppelvlak](../../Algemeen/src/diagrammen/referentie/koppelvlak-van-het-leermanagementsysteem.png)

Dezelfde optelsom van binnen: elke koppelvlakdienst die het leermanagementsysteem implementeert, met daaronder de endpoints waarmee het die levert. Een dienst die zelf niets aanbiedt draagt in plaats daarvan een blok dat benoemt wat hij dan doet. De plaat wordt gegenereerd uit [`src/likec4-model/componenten.c4`](../../Algemeen/src/likec4-model/componenten.c4); die bron gaat met de release mee, zodat de inhoud machinaal te lezen is en niet alleen als plaat.

#### 4.6.2 Koppelvlakdiensten

Dit component implementeert de volgende [koppelvlakdiensten](#6-koppelvlakdiensten):

- [afleverabonnement-aanbieder](#617-afleverabonnement-aanbieder)
- [afleverabonnement-afnemer](#618-afleverabonnement-afnemer)
- [onderwijsspecificatiestructuur-afnemer](#616-onderwijsspecificatiestructuur-afnemer)
- [plaatsingsgroep-afnemer](#612-plaatsingsgroep-afnemer)
- [verbintenistoestand-afnemer](#64-verbintenistoestand-afnemer)
- [verwerkingsuitkomst-aanbieder](#619-verwerkingsuitkomst-aanbieder)

#### 4.6.3 Koppelingen

| Koppeling | Rol |
|---|---|
| [Onderwijsspecificatie ophalen](#510-onderwijsspecificatie-ophalen) | Afnemer |
| [Opleidingsprogrammaverbintenis ontsluiten](#54-opleidingsprogrammaverbintenis-ontsluiten) | Afnemer |


<!-- pagina-einde -->

### 4.7 Onderwijscatalogus (OC)

De onderwijscatalogus is het distributiepunt voor onderwijsspecificaties: zij neemt ze aan van de curriculum-ontwerptool, legt ze vast en publiceert ze naar de systemen die het onderwijs klaarzetten voor de start van de student. Zij bezit de onderwijsspecificaties ([U3](#93-u3-resource-eigenaarschap)), en is daarmee de aanbieder van de koppelingen die specificaties ontsluiten: zij meldt een wijziging en levert de resource ([U4](#94-u4-event-notification)).

#### 4.7.1 Koppelvlak

![Koppelvlak van de onderwijscatalogus op de hoofdplaat v1.7.2](../../Algemeen/src/koppelvlak_oc_view_ihp_v1_7_2.png)

De view toont het koppelvlak van de onderwijscatalogus: de optelsom van haar koppelingen op de informatiestromen-hoofdplaat v1.7.2.

![Koppelvlakdiensten en endpoints van het koppelvlak](../../Algemeen/src/diagrammen/referentie/koppelvlak-van-de-onderwijscatalogus.png)

Dezelfde optelsom van binnen: elke koppelvlakdienst die de catalogus implementeert, met daaronder de endpoints waarmee zij die levert. Een dienst die zelf niets aanbiedt draagt in plaats daarvan een blok dat benoemt wat hij dan doet. De plaat wordt gegenereerd uit [`src/likec4-model/componenten.c4`](../../Algemeen/src/likec4-model/componenten.c4); die bron gaat met de release mee, zodat de inhoud machinaal te lezen is en niet alleen als plaat.

#### 4.7.2 Koppelvlakdiensten

Dit component implementeert de volgende [koppelvlakdiensten](#6-koppelvlakdiensten):

- [afleverabonnement-aanbieder](#617-afleverabonnement-aanbieder)
- [afleverabonnement-afnemer](#618-afleverabonnement-afnemer)
- [onderwijsspecificatiestructuur-aanbieder](#615-onderwijsspecificatiestructuur-aanbieder)
- [onderwijsspecificatiestructuur-afnemer](#616-onderwijsspecificatiestructuur-afnemer)
- [resultaatstructuur-aanbieder](#67-resultaatstructuur-aanbieder)
- [verwerkingsuitkomst-aanbieder](#619-verwerkingsuitkomst-aanbieder)
- [verwerkingsuitkomst-afnemer](#620-verwerkingsuitkomst-afnemer)

#### 4.7.3 Koppelingen

| Koppeling | Rol |
|---|---|
| [Onderwijsspecificatie ophalen](#510-onderwijsspecificatie-ophalen) | Aanbieder |
| [Resultaatstructuur ophalen](#58-resultaatstructuur-ophalen) | Aanbieder |
| [Nominaal template inrichten](#59-nominaal-template-inrichten) | Afnemer |


<!-- pagina-einde -->

## 5 Koppelingen

Een koppeling is één of meer endpoint-interacties met één doel, tussen een aanbieder en een afnemer. Zij is afgeleid van een applicatiedienst uit de domeinarchitectuur: het gedrag dat de [informatiestromen-hoofdplaat](../../Algemeen/src/informatiestromen_hoofdplaat_v1_7_2.png) in een component tekent, zoals *Periode planning* in het planningssysteem. Elke koppeling komt één op één overeen met een OEAPI-profiel, met dezelfde naam en dezelfde versie ([U2](#92-u2-koppeling-versus-koppelvlak), [release management §4.2](../../Algemeen/release-management/release-management.md#42-een-koppeling-draagt-haar-eigen-versie)).

Een koppeling legt berichtstromen vast. Elke berichtstroom noemt het [interactiepatroon](#7-interactiepatronen) en de [koppelvlakdiensten](#6-koppelvlakdiensten) die hij inzet, per kant: welke diensten de aanbieder implementeert en welke de afnemer. Een koppelvlakdienst levert via endpoints. Een applicatiedienst en een koppelvlakdienst zijn daarmee verschillende dingen: de eerste is gedrag van een component zoals de domeinarchitectuur het benoemt, de tweede het contract waarmee een component een deel van dat gedrag over een koppeling aanbiedt of afneemt.

### 5.1 Ontwerpregels

**Eén aanbieder.** Alle endpoints van een koppeling staan in het OpenAPI-document van één component: de paden die het serveert en de meldingen die het verstuurt. De afnemer roept die paden aan en ontvangt de meldingen op het adres dat hij heeft geregistreerd. Daardoor is een koppeling precies één OpenAPI-document en één OEAPI-profiel. Vraagt een uitwisseling aan beide kanten endpoints, dan zijn het twee koppelingen. De prijs is dat melden en terugmelden in twee koppelingen staan die naar elkaar verwijzen, zoals [Onderwijsspecificatie ophalen](#510-onderwijsspecificatie-ophalen) en [Opleidingsaanbod aanmaken](../onderwijsaanbod/Koppelingen/opleidingsaanbod-aanmaken.md).

**Vereist in plaats van herhaald.** Een koppeling noemt onder *Vereist* de koppelingen waarop zij steunt; wie haar implementeert, implementeert die ook. Elke koppeling met meldingen steunt op [Afleverabonnement registreren](#511-afleverabonnement-registreren) en [Reconciliatie](#512-reconciliatie). Een OEAPI-profiel kan niet naar een ander profiel verwijzen en moet op zichzelf staan; het profiel van een koppeling neemt daarom de endpoints op van wat zij vereist.

**Velden vereisen, niet verbieden.** Verschillende koppelingen zetten dezelfde koppelvlakdienst in, en daarmee hetzelfde endpoint. Een koppeling mag velden van dat endpoint verplicht stellen, maar niet verbieden: twee profielen met tegengestelde eisen aan hetzelfde endpoint kan één implementatie niet allebei halen. Verschil per afnemer loopt via een parameter van het endpoint.

**Richting benoemd.** Een koppeling noemt onder *Richting* of de gegevens één kant op gaan of twee kanten op, en waarom. Twee richtingen betekent dat beide partijen gegevens aanleveren over dezelfde koppeling, zoals een verzoek met een uitkomst terug. Een opvraag die alleen zegt wat de afnemer wil hebben, maakt een koppeling niet tweerichtings. Een terugmelding op gegevens die via een andere koppeling binnenkwamen, is zelf een koppeling in de omgekeerde richting.

**Beveiliging.** Voor elk endpoint van elke koppeling geldt de [auth-standaard](#8-auth-standaard-voor-koppelvlakken).

### 5.2 Overzicht

Elke koppeling realiseert een of meer stromen van een interactieketen. Zij staat in de map van de keten die haar als eerste gebruikt; een latere keten verwijst ernaar. Hier staan alleen de koppelingen die elke keten nodig heeft. Welke stroom welke koppeling gebruikt, staat in de README van de keten.

| Interactieketen | Afgeleid van | Koppeling | Aanbieder | Afnemer |
|---|---|---|---|---|
| [Onderwijsaanbod](../onderwijsaanbod/README.md) | *Onderwijsspecificatie uitwerking* | [Onderwijsspecificatie ophalen](#510-onderwijsspecificatie-ophalen) | Onderwijscatalogus | Planningssysteem, Studentinformatiesysteem (SVS), Leermanagementsysteem, Studentkeuzesysteem |
| [Student-instroom](#2-interactieketen-student-instroom) | *Onderwijsspecificatie uitwerking* | [Resultaatstructuur ophalen](#58-resultaatstructuur-ophalen) | Onderwijscatalogus | Studentinformatiesysteem (SVS) |
| [Student-instroom](#2-interactieketen-student-instroom) | *Inschrijving op opleidingsprogramma* | [Aanmelding aanleveren](#53-aanmelding-aanleveren) | Studentinformatiesysteem (KRS) | CAMBO |
| [Student-instroom](#2-interactieketen-student-instroom) | *Inschrijving op opleidingsprogramma* | [Plaatsingsgroepen ontsluiten](#55-plaatsingsgroepen-ontsluiten) | Studentinformatiesysteem (KRS) | Planningssysteem |
| [Student-instroom](#2-interactieketen-student-instroom) | *Inschrijving op opleidingsprogramma* | [Opleidingsprogrammaverbintenis ontsluiten](#54-opleidingsprogrammaverbintenis-ontsluiten) | Studentinformatiesysteem (KRS) | Studentkeuzesysteem, Leermanagementsysteem |
| [Student-instroom](#2-interactieketen-student-instroom) | Geen (roostersysteem) | [Leergelegenheden roosteren](#56-leergelegenheden-roosteren) | Roostersysteem | Planningssysteem |
| [Student-instroom](#2-interactieketen-student-instroom) | Geen (roostersysteem) | [Geroosterde leergelegenheden ontsluiten](#57-geroosterde-leergelegenheden-ontsluiten) | Roostersysteem | Studentkeuzesysteem |
| [Student-instroom](#2-interactieketen-student-instroom) | Geen (studentvolgsysteem) | [Nominaal template inrichten](#59-nominaal-template-inrichten) | Studentinformatiesysteem (SVS) | Onderwijscatalogus |
| Gedeeld | Geen (ondersteunend) | [Afleverabonnement registreren](#511-afleverabonnement-registreren) | Wie meldt | Wie ontvangt |
| Gedeeld | Geen (ondersteunend) | [Reconciliatie](#512-reconciliatie) | Wie meldde | Wie miste |


<!-- pagina-einde -->

### 5.3 Aanmelding aanleveren

Een aanmelding die bij de Voorziening Centraal Aanmelden is gedaan, komt de instelling binnen in het kernregistratiesysteem, en de voorziening krijgt terug wat de instelling ermee deed.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Studentinformatiesysteem](#42-studentinformatiesysteem-sis) (KRS) |
| Afnemer | Voorziening Centraal Aanmelden (CAMBO) |
| Richting | Twee richtingen: de voorziening levert de aanmelding aan, het kernregistratiesysteem meldt de uitkomst terug. |
| Afgeleid van | *Inschrijving op opleidingsprogramma*, applicatiedienst van het kernregistratiesysteem |
| Versie | — |
| Vereist | [Afleverabonnement registreren](#511-afleverabonnement-registreren), [Reconciliatie](#512-reconciliatie) |
| OEAPI-profiel | `okx-aanmelding-aanleveren` |

![Aanmelding aanleveren op de hoofdplaat, met de aanbieder, de afnemer en de applicatiedienst waarvan zij is afgeleid](../../Algemeen/src/diagrammen/hoofdplaat/aanmelding-aanleveren.png)

#### 5.3.1 Aanmelding aanbieden

Doel: een aanmelding vastleggen bij de instelling, met een eigen identiteit, en de voorziening laten weten wat ermee gebeurde. Trigger: een aspirant-student meldt zich bij de voorziening aan op een opleidingsprogramma-aanbod. Initiator: Voorziening Centraal Aanmelden.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Asynchronous Request-Reply](#73-asynchronous-request-reply) | [aanmelding-inname-aanbieder](#69-aanmelding-inname-aanbieder), [verwerkingsuitkomst-aanbieder](#619-verwerkingsuitkomst-aanbieder) | [aanmelding-inname-afnemer](#610-aanmelding-inname-afnemer), [verwerkingsuitkomst-afnemer](#620-verwerkingsuitkomst-afnemer) |

Endpoints:

- [`POST /aanmeldingen`](#69-aanmelding-inname-aanbieder)
- [webhook `aanmelding-verwerkt`](#620-verwerkingsuitkomst-afnemer), met de toestand van de aanmelding en de verbintenissen die zijn ontstaan, of de reden van afwijzing
- [`GET /aanmeldingen/{id}` (optioneel)](#69-aanmelding-inname-aanbieder)

Het oordeel volgt asynchroon, zodat de voorziening niet hoeft te wachten op een intake die dagen kan duren. De aanmelding wordt binnen het kernregistratiesysteem een inschrijving; dat is een toestandswijziging in dat component en geen koppeling. Hoe een student zich bij de voorziening meldt en wat de intake doet, valt buiten deze koppeling.

De endpoints zijn nog niet vastgesteld. Daarom draagt de koppeling nog geen versie.

![Aanmelding aanbieden: volgorde van de interacties](../../Algemeen/src/diagrammen/koppelingen/aanmelding-aanbieden.png)


<!-- pagina-einde -->

### 5.4 Opleidingsprogrammaverbintenis ontsluiten

Het studentkeuzesysteem en het leermanagementsysteem kennen de student, zijn bekostigde verbintenissen en de plaatsingsgroep waarin hij is geplaatst.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Studentinformatiesysteem](#42-studentinformatiesysteem-sis) (KRS) |
| Afnemer | [Studentkeuzesysteem](#43-studentkeuzesysteem-sks), [Leermanagementsysteem](#46-leermanagementsysteem-lms) |
| Richting | Eén richting, van studentinformatiesysteem (KRS) naar de afnemers: het kernregistratiesysteem is de bron van de bekostigde verbintenissen en van de plaatsing; de afnemers werken er alleen hun eigen beeld mee bij. |
| Afgeleid van | *Inschrijving op opleidingsprogramma*, applicatiedienst van het kernregistratiesysteem |
| Versie | — |
| Vereist | [Afleverabonnement registreren](#511-afleverabonnement-registreren), [Reconciliatie](#512-reconciliatie) |
| OEAPI-profiel | `okx-opleidingsprogrammaverbintenis-ontsluiten` |

![Opleidingsprogrammaverbintenis ontsluiten op de hoofdplaat, met de aanbieder, de afnemers en de applicatiedienst waarvan zij is afgeleid](../../Algemeen/src/diagrammen/hoofdplaat/opleidingsprogrammaverbintenis-ontsluiten.png)

Het kernregistratiesysteem levert alleen de bekostigde verbintenissen: op de opleiding, op het opleidingsprogramma, en op de onderwijseenheid voor een ingeschreven keuzedeel. Elk ander component houdt zijn eigen verbintenissen. Het studentkeuzesysteem legt een student pas een keuze voor als zijn verbintenis op `ingeschreven` staat. Het leermanagementsysteem richt met deze verbintenissen de deelnemers van zijn onderdelen in; de persoonsgegevens zelf komen uit het identiteitsbeheer en gaan niet over deze koppeling.

#### 5.4.1 Verbintenistoestand melden

Doel: de afnemers kennen de verbintenissen per aanbod en werken hun beeld bij wanneer een toestand wijzigt. Trigger: een bekostigde verbintenis ontstaat of wisselt van toestand. Initiator: Studentinformatiesysteem (KRS).

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](#71-event-notification) | [verbintenistoestand-aanbieder](#63-verbintenistoestand-aanbieder) | [verbintenistoestand-afnemer](#64-verbintenistoestand-afnemer) |

Endpoints:

- [webhook `verbintenistoestand-gewijzigd`](#64-verbintenistoestand-afnemer)
- [`GET /verbintenissen`](#63-verbintenistoestand-aanbieder)

De afnemer haalt de verbintenissen eerst op, zodat hij een beeld heeft voordat er een overgang te melden valt. Daarna haalt hij op elke melding op wat er sinds dat moment verschoof.

![Verbintenistoestand melden: volgorde van de interacties](../../Algemeen/src/diagrammen/koppelingen/verbintenistoestand-melden.png)

#### 5.4.2 Plaatsingsgroep bij de verbintenis melden

Doel: de afnemers kennen de plaatsingsgroep van de student, en zien een verschuiving in de indeling. Trigger: de indeling in een plaatsingsgroep wijzigt. Initiator: Studentinformatiesysteem (KRS).

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](#71-event-notification) | [plaatsingsgroep-aanbieder](#611-plaatsingsgroep-aanbieder) | [plaatsingsgroep-afnemer](#612-plaatsingsgroep-afnemer) |

Endpoints:

- [webhook `plaatsingsgroep-gewijzigd`](#612-plaatsingsgroep-afnemer)
- [`GET /plaatsingsgroepen`](#611-plaatsingsgroep-aanbieder)

Dezelfde dienst, met hetzelfde pad en dezelfde melding, bedient het planningssysteem in [Plaatsingsgroepen ontsluiten](#55-plaatsingsgroepen-ontsluiten).

De endpoints zijn nog niet vastgesteld. Daarom draagt de koppeling nog geen versie.

![Plaatsingsgroep bij de verbintenis melden: volgorde van de interacties](../../Algemeen/src/diagrammen/koppelingen/plaatsingsgroep-bij-de-verbintenis-melden.png)


<!-- pagina-einde -->

### 5.5 Plaatsingsgroepen ontsluiten

Het planningssysteem kent de plaatsingsgroepen met hun studenten, zodat het plant op de werkelijke aantallen.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Studentinformatiesysteem](#42-studentinformatiesysteem-sis) (KRS) |
| Afnemer | [Planningssysteem](#44-planningssysteem-p) |
| Richting | Eén richting, van studentinformatiesysteem (KRS) naar planningssysteem: het kernregistratiesysteem is de bron van de plaatsing; het planningssysteem neemt haar alleen over. |
| Afgeleid van | *Inschrijving op opleidingsprogramma*, applicatiedienst van het kernregistratiesysteem |
| Versie | — |
| Vereist | [Afleverabonnement registreren](#511-afleverabonnement-registreren), [Reconciliatie](#512-reconciliatie) |
| OEAPI-profiel | `okx-plaatsingsgroepen-ontsluiten` |

![Plaatsingsgroepen ontsluiten op de hoofdplaat, met de aanbieder, de afnemer en de applicatiedienst waarvan zij is afgeleid](../../Algemeen/src/diagrammen/hoofdplaat/plaatsingsgroepen-ontsluiten.png)

#### 5.5.1 Plaatsingsgroepen melden

Doel: het planningssysteem kent de aantallen voordat het leergelegenheden belegt, en ziet een verschuiving op tijd zonder te blijven opvragen. Trigger: inschrijvingen leiden tot een nieuwe of gewijzigde plaatsingsgroep. Initiator: Studentinformatiesysteem (KRS).

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](#71-event-notification) | [plaatsingsgroep-aanbieder](#611-plaatsingsgroep-aanbieder) | [plaatsingsgroep-afnemer](#612-plaatsingsgroep-afnemer) |

Endpoints:

- [webhook `plaatsingsgroep-gewijzigd`](#612-plaatsingsgroep-afnemer)
- [`GET /plaatsingsgroepen`](#611-plaatsingsgroep-aanbieder)

De groep is de eenheid, niet de student. Deze koppeling draagt de plaatsing: wie er in welke groep zit. De capaciteit en de groepen bij een leergelegenheid komen van de planningszijde zelf.

De endpoints zijn nog niet vastgesteld. Daarom draagt de koppeling nog geen versie.

![Plaatsingsgroepen melden: volgorde van de interacties](../../Algemeen/src/diagrammen/koppelingen/plaatsingsgroepen-melden.png)


<!-- pagina-einde -->

### 5.6 Leergelegenheden roosteren

Het roostersysteem plaatst de geplande leergelegenheden in tijd en ruimte en meldt het rooster terug aan het planningssysteem.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Roostersysteem](#45-roostersysteem-r) |
| Afnemer | [Planningssysteem](#44-planningssysteem-p) |
| Richting | Twee richtingen: het planningssysteem levert de te roosteren leergelegenheden aan, het roostersysteem meldt het rooster terug. |
| Afgeleid van | Geen: het roostersysteem heeft op de hoofdplaat nog geen applicatiedienst |
| Versie | — |
| Vereist | [Afleverabonnement registreren](#511-afleverabonnement-registreren), [Reconciliatie](#512-reconciliatie) |
| OEAPI-profiel | `okx-leergelegenheden-roosteren` |

![Leergelegenheden roosteren op de hoofdplaat, met de aanbieder en de afnemer](../../Algemeen/src/diagrammen/hoofdplaat/leergelegenheden-roosteren.png)

#### 5.6.1 Roosteren aanvragen

Doel: geplande leergelegenheden een plek in tijd en ruimte geven, met lesgelegenheid, lokaal en docent als uitkomst. Trigger: het planningssysteem stelt de leergelegenheden voor een periode vast. Initiator: Planningssysteem.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Asynchronous Request-Reply](#73-asynchronous-request-reply) | [roosteropdracht-inname-aanbieder](#613-roosteropdracht-inname-aanbieder), [verwerkingsuitkomst-aanbieder](#619-verwerkingsuitkomst-aanbieder) | [roosteropdracht-inname-afnemer](#614-roosteropdracht-inname-afnemer), [verwerkingsuitkomst-afnemer](#620-verwerkingsuitkomst-afnemer) |

Endpoints:

- [`POST /roosteropdrachten`](#613-roosteropdracht-inname-aanbieder)
- [webhook `roosteropdracht-verwerkt`](#620-verwerkingsuitkomst-afnemer), met [scheduling-result.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/scheduling-result.json) als lading
- [`GET /roosteropdrachten/{id}` (optioneel)](#613-roosteropdracht-inname-aanbieder)

Het planningssysteem geeft door wat geroosterd moet worden; het roostersysteem bepaalt wanneer en waar. De opdracht draagt de groepen die de leergelegenheden afnemen, elk met haar soort: plaatsingsgroep, planningsgroep of lesgroep. Roosteren is mensenwerk dat dagen kan duren, dus volgt de uitkomst asynchroon. De leergelegenheden komen uit het geplande aanbod van de keten [onderwijsaanbod](../onderwijsaanbod/README.md), de plaatsingsgroepen uit [Plaatsingsgroepen ontsluiten](#55-plaatsingsgroepen-ontsluiten). Wat de student van het rooster ziet, gaat met [Geroosterde leergelegenheden ontsluiten](#57-geroosterde-leergelegenheden-ontsluiten) naar het studentkeuzesysteem.

De endpoints zijn nog niet vastgesteld. Daarom draagt de koppeling nog geen versie.

![Roosteren aanvragen: volgorde van de interacties](../../Algemeen/src/diagrammen/koppelingen/roosteren-aanvragen.png)


<!-- pagina-einde -->

### 5.7 Geroosterde leergelegenheden ontsluiten

Het studentkeuzesysteem kent het vastgestelde rooster met lokaal en docent, en de verbintenissen van de studenten op de geroosterde gelegenheden, zodat het de student kan laten zien waar hij wanneer wordt verwacht.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Roostersysteem](#45-roostersysteem-r) |
| Afnemer | [Studentkeuzesysteem](#43-studentkeuzesysteem-sks) |
| Richting | Eén richting, van roostersysteem naar studentkeuzesysteem: het roostersysteem is de bron van het rooster en van de verbintenissen daarop; het studentkeuzesysteem neemt ze alleen over. |
| Afgeleid van | Geen: het roostersysteem heeft op de hoofdplaat nog geen applicatiedienst |
| Versie | — |
| Vereist | [Afleverabonnement registreren](#511-afleverabonnement-registreren), [Reconciliatie](#512-reconciliatie) |
| OEAPI-profiel | `okx-geroosterde-leergelegenheden-ontsluiten` |

![Geroosterde leergelegenheden ontsluiten op de hoofdplaat, met de aanbieder en de afnemer](../../Algemeen/src/diagrammen/hoofdplaat/geroosterde-leergelegenheden-ontsluiten.png)

De verbintenis op een gelegenheid ontstaat pas als die gelegenheid een plaats en een tijd heeft. Zij landt in het studentkeuzesysteem en niet in het kernregistratiesysteem: elk component houdt zijn eigen verbintenissen, en het kernregistratiesysteem alleen de bekostigde.

#### 5.7.1 Geroosterde leergelegenheden melden

Doel: het studentkeuzesysteem haalt het rooster van een periode op zodra het vaststaat. Trigger: het rooster voor een periode is vastgesteld of wijzigt. Initiator: Roostersysteem.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](#71-event-notification) | [geroosterd-onderwijsaanbod-aanbieder](#65-geroosterd-onderwijsaanbod-aanbieder) | [geroosterd-onderwijsaanbod-afnemer](#66-geroosterd-onderwijsaanbod-afnemer) |

Endpoints:

- [webhook `rooster-vastgesteld`](#66-geroosterd-onderwijsaanbod-afnemer)
- [`GET /geroosterd-aanbod` en `GET /geroosterd-aanbod/{id}`](#65-geroosterd-onderwijsaanbod-aanbieder)

De melding draagt een verwijzing en geen structuur, zodat een rooster dat een hele periode beslaat over het opvraagkanaal gaat.

![Geroosterde leergelegenheden melden: volgorde van de interacties](../../Algemeen/src/diagrammen/koppelingen/geroosterde-leergelegenheden-melden.png)

#### 5.7.2 Geroosterde verbintenissen melden

Doel: het studentkeuzesysteem kent de verbintenissen van de studenten op de geroosterde gelegenheden. Trigger: de verbintenissen op de gelegenheden van een periode staan klaar. Initiator: Roostersysteem.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](#71-event-notification) | [verbintenistoestand-aanbieder](#63-verbintenistoestand-aanbieder) | [verbintenistoestand-afnemer](#64-verbintenistoestand-afnemer) |

Endpoints:

- [webhook `verbintenis-geroosterd`](#64-verbintenistoestand-afnemer)
- [`GET /verbintenissen`](#63-verbintenistoestand-aanbieder), bij het roostersysteem

De endpoints zijn nog niet vastgesteld. Daarom draagt de koppeling nog geen versie.

![Geroosterde verbintenissen melden: volgorde van de interacties](../../Algemeen/src/diagrammen/koppelingen/geroosterde-verbintenissen-melden.png)


<!-- pagina-einde -->

### 5.8 Resultaatstructuur ophalen

Het studentinformatiesysteem haalt de resultaatstructuur van een gepubliceerde examenplanspecificatie op, en volgt een wijziging daarvan, nadat de onderwijscatalogus die heeft gemeld.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Onderwijscatalogus](#47-onderwijscatalogus-oc) |
| Afnemer | [Studentinformatiesysteem](#42-studentinformatiesysteem-sis) (SVS) |
| Richting | Eén richting, van onderwijscatalogus naar studentinformatiesysteem (SVS): de onderwijscatalogus is de bron van de resultaatstructuur; het studentinformatiesysteem neemt haar alleen over. |
| Afgeleid van | *Onderwijsspecificatie uitwerking*, applicatiedienst van de onderwijscatalogus |
| Versie | `0.1` |
| Vereist | [Afleverabonnement registreren](#511-afleverabonnement-registreren), [Reconciliatie](#512-reconciliatie) |
| OEAPI-profiel | `okx-resultaatstructuur-ophalen` |

![Resultaatstructuur ophalen op de hoofdplaat, met de aanbieder, de afnemer en de applicatiedienst waarvan zij is afgeleid](../../Algemeen/src/diagrammen/hoofdplaat/resultaatstructuur-ophalen.png)

#### 5.8.1 Resultaatstructuur beschikbaar melden

Doel: het studentinformatiesysteem haalt de resultaatstructuur op zodra de examenplanspecificatie is gepubliceerd. Trigger: examenplanspecificatie krijgt status `gepubliceerd`. Initiator: Onderwijscatalogus.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](#71-event-notification) | [resultaatstructuur-aanbieder](#67-resultaatstructuur-aanbieder) | [resultaatstructuur-afnemer](#68-resultaatstructuur-afnemer) |

Endpoints:

- [webhook `resultaatstructuur-beschikbaar`](#68-resultaatstructuur-afnemer)
- [`GET /examenplanspecificaties/{id}`](#67-resultaatstructuur-aanbieder)

![Resultaatstructuur beschikbaar melden: volgorde van de interacties](../../Algemeen/src/diagrammen/koppelingen/resultaatstructuur-beschikbaar-melden.png)

#### 5.8.2 Examenplanwijziging melden

Doel: het studentinformatiesysteem hoort van een wijziging in een examenplanspecificatie waarop het al heeft ingericht. Trigger: examenplanspecificatie wijzigt. Initiator: Onderwijscatalogus.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](#71-event-notification) | — | [resultaatstructuur-afnemer](#68-resultaatstructuur-afnemer) |

Endpoints:

- [webhook `examenplanspecificatie-gewijzigd`](#68-resultaatstructuur-afnemer)

![Examenplanwijziging melden: volgorde van de interacties](../../Algemeen/src/diagrammen/koppelingen/examenplanwijziging-melden.png)


<!-- pagina-einde -->

### 5.9 Nominaal template inrichten

Het studentinformatiesysteem richt met een gepubliceerde specificatie en resultaatstructuur het nominale template in, en meldt de uitkomst terug aan de onderwijscatalogus.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Studentinformatiesysteem](#42-studentinformatiesysteem-sis) (SVS) |
| Afnemer | [Onderwijscatalogus](#47-onderwijscatalogus-oc) |
| Richting | Eén richting, van studentinformatiesysteem (SVS) naar onderwijscatalogus: alleen de uitkomst van de inrichting gaat over deze koppeling. De specificatie en de resultaatstructuur waarop zij volgt, komen binnen via [Onderwijsspecificatie ophalen](#510-onderwijsspecificatie-ophalen) en [Resultaatstructuur ophalen](#58-resultaatstructuur-ophalen). |
| Afgeleid van | Geen: het studentvolgsysteem heeft op de hoofdplaat nog geen applicatiedienst |
| Versie | `0.1` |
| Vereist | [Onderwijsspecificatie ophalen](#510-onderwijsspecificatie-ophalen), [Resultaatstructuur ophalen](#58-resultaatstructuur-ophalen), [Afleverabonnement registreren](#511-afleverabonnement-registreren), [Reconciliatie](#512-reconciliatie) |
| OEAPI-profiel | `okx-nominaal-template-inrichten` |

![Nominaal template inrichten op de hoofdplaat, met de aanbieder en de afnemer](../../Algemeen/src/diagrammen/hoofdplaat/nominaal-template-inrichten.png)

#### 5.9.1 Stories

| Story | Ingevuld door |
|---|---|
| [story-0022](#story-0022) | [Nominaal template en resultaatstructuur inrichten](#592-nominaal-template-en-resultaatstructuur-inrichten) |
| [story-0023](#story-0023) | [Nominaal template en resultaatstructuur inrichten](#592-nominaal-template-en-resultaatstructuur-inrichten) |

#### 5.9.2 Nominaal template en resultaatstructuur inrichten

Doel: een gepubliceerde specificatie en examenplanspecificatie omzetten in een ingericht nominaal template en resultaatstructuur bij het studentinformatiesysteem. Trigger: de meldingen [Specificatie beschikbaar](#5102-specificatie-beschikbaar-melden) en [Resultaatstructuur beschikbaar](#581-resultaatstructuur-beschikbaar-melden), en het ophalen van beide. Initiator: Studentinformatiesysteem.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Asynchronous Request-Reply](#73-asynchronous-request-reply) | [verwerkingsuitkomst-aanbieder](#619-verwerkingsuitkomst-aanbieder) | [verwerkingsuitkomst-afnemer](#620-verwerkingsuitkomst-afnemer) |

Endpoints:

- [webhook `verwerkingsuitkomst`](#620-verwerkingsuitkomst-afnemer)

![Nominaal template en resultaatstructuur inrichten: volgorde van de interacties](../../Algemeen/src/diagrammen/koppelingen/nominaal-template-en-resultaatstructuur-inrichten.png)


<!-- pagina-einde -->

### 5.10 Onderwijsspecificatie ophalen

Een afnemer haalt de vastgestelde structuur van een gepubliceerde onderwijsspecificatie op, volledig of als delta, nadat de onderwijscatalogus heeft gemeld dat zij beschikbaar of gewijzigd is.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | [Onderwijscatalogus](#47-onderwijscatalogus-oc) |
| Afnemer | [Planningssysteem](#44-planningssysteem-p), [Studentinformatiesysteem](#42-studentinformatiesysteem-sis) (SVS), [Leermanagementsysteem](#46-leermanagementsysteem-lms), [Studentkeuzesysteem](#43-studentkeuzesysteem-sks) |
| Richting | Eén richting, van onderwijscatalogus naar de afnemers: de onderwijscatalogus is de bron van de vastgestelde specificatie. Wat een afnemer ermee deed, meldt hij via een eigen koppeling, zoals [Opleidingsaanbod aanmaken](../onderwijsaanbod/Koppelingen/opleidingsaanbod-aanmaken.md). |
| Afgeleid van | *Onderwijsspecificatie uitwerking*, applicatiedienst van de onderwijscatalogus |
| Versie | `0.1` |
| Vereist | [Afleverabonnement registreren](#511-afleverabonnement-registreren), [Reconciliatie](#512-reconciliatie) |
| OEAPI-profiel | `okx-onderwijsspecificatie-ophalen` |

![Onderwijsspecificatie ophalen op de hoofdplaat, met de aanbieder, de afnemers en de applicatiedienst waarvan zij is afgeleid](../../Algemeen/src/diagrammen/hoofdplaat/onderwijsspecificatie-ophalen.png)

#### 5.10.1 Stories

| Story | Ingevuld door |
|---|---|
| [story-0006](#story-0006) | [Specificatie beschikbaar melden](#5102-specificatie-beschikbaar-melden) |
| [story-0030](#story-0030) | [Specificatiewijziging melden](#5103-specificatiewijziging-melden) |

#### 5.10.2 Specificatie beschikbaar melden

Doel: een afnemer haalt een gepubliceerde specificatie op zodra die beschikbaar is. Trigger: onderwijsspecificatie krijgt status `gepubliceerd`. Initiator: Onderwijscatalogus.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](#71-event-notification) | [onderwijsspecificatiestructuur-aanbieder](#615-onderwijsspecificatiestructuur-aanbieder) | [onderwijsspecificatiestructuur-afnemer](#616-onderwijsspecificatiestructuur-afnemer) |

Endpoints:

- [webhook `specificatie-beschikbaar`](#616-onderwijsspecificatiestructuur-afnemer)
- [`GET /onderwijsspecificaties/{id}`](#615-onderwijsspecificatiestructuur-aanbieder)

![Specificatie beschikbaar melden: volgorde van de interacties](../../Algemeen/src/diagrammen/koppelingen/specificatie-beschikbaar-melden.png)

#### 5.10.3 Specificatiewijziging melden

Doel: een afnemer volgt een nieuwe versie van een specificatie die hij al gebruikt, met de delta of de volledige structuur als zijn keuze. Trigger: nieuwe versie van een gepubliceerde specificatie. Initiator: Onderwijscatalogus.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Event Notification](#71-event-notification) | [onderwijsspecificatiestructuur-aanbieder](#615-onderwijsspecificatiestructuur-aanbieder) | [onderwijsspecificatiestructuur-afnemer](#616-onderwijsspecificatiestructuur-afnemer) |

Endpoints:

- [webhook `specificatie-gewijzigd`](#616-onderwijsspecificatiestructuur-afnemer)
- [`GET /onderwijsspecificaties/{id}/delta` of `GET /onderwijsspecificaties/{id}`](#615-onderwijsspecificatiestructuur-aanbieder)

![Specificatiewijziging melden: volgorde van de interacties](../../Algemeen/src/diagrammen/koppelingen/specificatiewijziging-melden.png)


<!-- pagina-einde -->

### 5.11 Afleverabonnement registreren

Een afnemer legt bij de aanbieder van een koppeling vast op welk adres hij welke meldingen wil ontvangen, voordat die worden afgeleverd.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | Het component dat de meldingen verstuurt |
| Afnemer | Het component dat de meldingen ontvangt |
| Richting | Eén richting, van afnemer naar aanbieder: de afnemer levert zijn callback-adres en de gewenste meldingen aan; het antwoord bevestigt alleen die registratie. |
| Afgeleid van | Geen: elke koppeling met meldingen steunt erop |
| Versie | `0.1` |
| Vereist | — |
| OEAPI-profiel | `okx-afleverabonnement-registreren` |

#### 5.11.1 Stories

| Story | Ingevuld door |
|---|---|
| [story-0010](#story-0010) | [Abonnement registreren](#5112-abonnement-registreren) |

#### 5.11.2 Abonnement registreren

Doel: een afnemer een callback-URL laten vastleggen voor de meldingen die hij van de aanbieder ontvangt, als voorwaarde voor de event-gedreven stromen. Trigger: inrichting van een koppeling, of wijziging van de callback-URL. Initiator: de afnemer.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Subscription registration](#75-subscription-registration) | [afleverabonnement-aanbieder](#617-afleverabonnement-aanbieder) | [afleverabonnement-afnemer](#618-afleverabonnement-afnemer) |

Endpoints:

- [`POST /abonnementen`](#617-afleverabonnement-aanbieder)

![Abonnement registreren: volgorde van de interacties](../../Algemeen/src/diagrammen/koppelingen/abonnement-registreren.png)


<!-- pagina-einde -->

### 5.12 Reconciliatie

Een afnemer herstelt informatie die hem door een gemiste of onverwerkbare melding is ontgaan, met een gewone opvraag bij de aanbieder van die melding.

| Kenmerk | Waarde |
|---|---|
| Aanbieder | Het component dat de gemiste melding verstuurde |
| Afnemer | Het component dat de melding miste |
| Richting | Eén richting, van aanbieder naar afnemer: de afnemer vraagt op wat hij miste; de opvraag zelf draagt geen gegevens. |
| Afgeleid van | Geen: elke koppeling met meldingen steunt erop |
| Versie | `0.1` |
| Vereist | — |
| OEAPI-profiel | `okx-reconciliatie` |

#### 5.12.1 Stories

| Story | Ingevuld door |
|---|---|
| [story-0011](#story-0011) | [Reconciliatie na gemist event](#5122-reconciliatie-na-gemist-event) |

#### 5.12.2 Reconciliatie na gemist event

Doel: de gemiste informatie via een gewone opvraag herstellen na een event dat in de Dead Letter Channel is beland, zonder op een herhaalde aflevering te wachten. Trigger: een event is niet aangekomen. Initiator: de afnemer.

| Interactiepatronen | Aanbieder implementeert | Afnemer implementeert |
|---|---|---|
| [Request-Reply](#74-request-reply) | [onderwijsspecificatiestructuur-aanbieder](#615-onderwijsspecificatiestructuur-aanbieder), [planbaar-onderwijsaanbod-aanbieder](../onderwijsaanbod/Koppelvlakdiensten/planbaar-onderwijsaanbod-aanbieder.md) | — |

Endpoints:

- [`GET /onderwijsspecificaties` (op de onderwijscatalogus)](#615-onderwijsspecificatiestructuur-aanbieder)
- [`GET /onderwijsaanbod` (op het planningssysteem)](../onderwijsaanbod/Koppelvlakdiensten/planbaar-onderwijsaanbod-aanbieder.md)

De opvraag hoort bij de koppelvlakdienst van de resource waarover de melding ging. Voor de onderwijscatalogus en het planningssysteem ligt zij vast; voor de andere aanbieders nog niet.

![Reconciliatie na gemist event: volgorde van de interacties](../../Algemeen/src/diagrammen/koppelingen/reconciliatie-na-gemist-event.png)


<!-- pagina-einde -->

## 6 Koppelvlakdiensten

Een koppelvlakdienst is het contract waarmee een component een deel van zijn gedrag over een koppeling aanbiedt of afneemt. Diensten zijn de bouwstenen waaruit een [koppeling](#5-koppelingen) wordt samengesteld. De dienst zegt wát er moet kunnen, niet welk systeem het doet: elk component kan hem implementeren, en een component implementeert er meestal meer dan één. Op elke dienstpagina is de handelende partij daarom het component dat de dienst implementeert, en niemand anders; waar die dienst voor dient blijkt uit de koppeling die hem inzet, onder **Gebruikt in**.

Een aanbieder zorgt dat hij een gegeven of een functionaliteit levert; een afnemer zorgt dat hij die kan afnemen. Dat zijn **twee losse diensten**, niet twee kanten van één, en op een pagina staan daarom alleen verplichtingen van één van beide richtingen. Een component dat onderwijsspecificaties publiceert implementeert `onderwijsspecificatiestructuur-aanbieder`; een component dat ze wil gebruiken implementeert `onderwijsspecificatiestructuur-afnemer`. Beide zijn zelfstandig te implementeren; een versie draagt alleen de koppeling die ze inzet ([release management §4.2](../../Algemeen/release-management/release-management.md#42-een-koppeling-draagt-haar-eigen-versie)).

**Wie gegevens aanneemt, heeft een endpoint.** Krijgt een component gegevens toegestuurd, dan heeft het een endpoint nodig: de verzender moet ze ergens heen sturen. Een dienst zonder eigen endpoint neemt dus niets aan; het component haalt op of verstuurt alleen. Haalt het op, dan staat op de dienstpagina dat ophalen vereist is.

Met welk patroon een dienst wordt gebruikt is een keuze van de berichtstroom die hem inzet, niet een eigenschap van de dienst.

Een dienst staat in de map van de interactieketen die hem als eerste nodig heeft; een latere keten verwijst ernaar. Hier staan alleen de diensten die elke keten gebruikt.

| Interactieketen | Aanbieder | Afnemer | Waarover |
|---|---|---|---|
| [Onderwijsaanbod](../onderwijsaanbod/README.md) | [onderwijsspecificatiestructuur](#615-onderwijsspecificatiestructuur-aanbieder) | [onderwijsspecificatiestructuur](#616-onderwijsspecificatiestructuur-afnemer) | De vastgestelde specificatiestructuur met haar versies |
| [Student-instroom](#2-interactieketen-student-instroom) | [geroosterd-onderwijsaanbod](#65-geroosterd-onderwijsaanbod-aanbieder) | [geroosterd-onderwijsaanbod](#66-geroosterd-onderwijsaanbod-afnemer) | Aanbod in het laatste stadium, per periode |
| [Student-instroom](#2-interactieketen-student-instroom) | [verbintenistoestand](#63-verbintenistoestand-aanbieder) | [verbintenistoestand](#64-verbintenistoestand-afnemer) | De toestand van de onderwijsverbintenis per niveau |
| [Student-instroom](#2-interactieketen-student-instroom) | [resultaatstructuur](#67-resultaatstructuur-aanbieder) | [resultaatstructuur](#68-resultaatstructuur-afnemer) | Toetsonderdelen, weging en aggregatie |
| [Student-instroom](#2-interactieketen-student-instroom) | [aanmelding-inname](#69-aanmelding-inname-aanbieder) | [aanmelding-inname](#610-aanmelding-inname-afnemer) | Een elders gedane aanmelding aannemen en haar toestand opvraagbaar houden |
| [Student-instroom](#2-interactieketen-student-instroom) | [plaatsingsgroep](#611-plaatsingsgroep-aanbieder) | [plaatsingsgroep](#612-plaatsingsgroep-afnemer) | De plaatsingsgroepen met de studenten erin |
| [Student-instroom](#2-interactieketen-student-instroom) | [roosteropdracht-inname](#613-roosteropdracht-inname-aanbieder) | [roosteropdracht-inname](#614-roosteropdracht-inname-afnemer) | Een roosteropdracht aannemen en haar toestand opvraagbaar houden |
| Gedeeld | [verwerkingsuitkomst](#619-verwerkingsuitkomst-aanbieder) | [verwerkingsuitkomst](#620-verwerkingsuitkomst-afnemer) | Wat een verwerking heeft opgeleverd, met referentie naar het aangemaakte |
| Gedeeld | [afleverabonnement](#617-afleverabonnement-aanbieder) | [afleverabonnement](#618-afleverabonnement-afnemer) | Vastleggen waar en waarvoor een partij meldingen wil ontvangen |

### 6.1 Hoe een operatie beschreven staat

Een operatie is een pad met een methode erop, of een melding: `GET /onderwijsspecificaties/{id}` is er een, `specificatie-beschikbaar` een andere. Een dienstpagina beschrijft onder **Operaties** per operatie de parameters, de lading en wat elke statuscode betekent. Het contract staat bij de dienst die het endpoint bouwt; de tegenhanger verwijst ernaar.

Wie het endpoint bouwt verschilt per patroon. Bij een melding is dat omgekeerd aan wat de naam doet verwachten.

| Patroon | Wie levert het gegeven | Wie bouwt het endpoint | Wie roept aan |
|---|---|---|---|
| Ophalen | de aanbieder | de aanbieder | de afnemer |
| Aanleveren | de afnemer | de aanbieder | de afnemer |
| Melden | de aanbieder | de afnemer, op zijn afleveradres | de aanbieder |

Wat voor elke operatie geldt, staat hier en niet op elke pagina opnieuw.

- **Een opvraag is alleen-lezen.** Een `GET` heeft geen neveneffect, en herhalen levert hetzelfde resultaat. Een parameter verandert het endpoint niet: het pad blijft gelijk en de parameters staan in de query string.
- **Een melding is een `POST` naar het afleveradres van de afnemer.** Dat adres is de `callbackUrl` die de afnemer heeft vastgelegd met [Afleverabonnement registreren](#511-afleverabonnement-registreren).
- **`200 OK` op een melding bevestigt de ontvangst, niet het oordeel.** Het antwoord draagt geen lading. Wat de ontvanger van de inhoud vindt, meldt hij waar de koppeling daarin voorziet met [verwerkingsuitkomst](#619-verwerkingsuitkomst-aanbieder).
- **Blijft de bevestiging uit, dan herhaalt de verzender.** Hij doet dat met oplopende tussenpozen (exponential backoff) en zet de melding daarna apart (dead letter queue). De afnemer haalt wat hij miste alsnog op met [Reconciliatie](#512-reconciliatie).
- **Een herhaalde melding heeft geen extra effect.** Draagt het schema van de melding een `eventId`, dan herkent de ontvanger de herhaling daaraan. Draagt het dat niet, dan herkent hij haar aan de inhoud: dezelfde verwijzing met dezelfde versie of dezelfde overgang.
- **Een fout op een opvraag draagt nog geen lading.** `400` zegt dat een parameter niet klopt, `404` dat het gevraagde niet bestaat; de aanroeper corrigeert en bepaalt zelf of hij het opnieuw probeert. Een foutmodel voor deze antwoorden volgt. Waar een operatie wel een foutlading draagt, staat dat bij de operatie.

### 6.2 Wat op elke dienst drukt

Deze eisen gelden voor elke dienst in de tabel:

- Betrouwbare aflevering, idempotente verwerking, dead letter-afhandeling en volgorde waar die semantisch telt ([ADR 0018](../../Referentiemateriaal/adr/0018-enterprise-messaging-patronen-voor-betrouwbare-koppelvlakken.md)).
- Authenticatie via OAuth 2.0 Client Credentials, met een eigen token-endpoint per aanbieder ([auth-standaard](#8-auth-standaard-voor-koppelvlakken)).
- Hoogstens twee gelijktijdig actieve majors per koppeling, zodat een afnemer tijd heeft om over te stappen.
- Het bericht ligt vast, het kanaal niet ([U5](#95-u5-bericht-versus-kanaal)).


<!-- pagina-einde -->

### 6.3 Verbintenistoestand-aanbieder

Het implementerende component houdt de toestand van de onderwijsverbintenis bij, per niveau van opleiding tot lesgelegenheid, stelt de verbintenissen beschikbaar en maakt bekend wanneer een toestand wijzigt. Aan de andere kant staat een component dat [verbintenistoestand-afnemer](#64-verbintenistoestand-afnemer) implementeert.

#### 6.3.1 Verplichtingen

Een component dat deze dienst implementeert:

- houdt de toestand per niveau bij, zodat een student in totaal op tempo kan zijn en per werkproces uit ritme.
- stelt de verbintenissen beschikbaar met een filter op wijzigingsmoment, zodat een afnemer kan vaststellen wat hij mist.
- maakt een toestandsovergang bekend; de afnemer haalt daarna de geldende stand op ([U4](#94-u4-event-notification)).
- levert alleen de verbintenissen die het zelf houdt. Elk component houdt zijn eigen verbintenissen: het kernregistratiesysteem alleen de bekostigde, op de opleiding, het opleidingsprogramma en het ingeschreven keuzedeel; het roostersysteem die op de geroosterde gelegenheden.
- ondersteunt onderbreken en hervatten als geldige overgangen.
- houdt keuze, inschrijving en resultaat gescheiden: deze dienst draagt de verbintenis, niet de keuze en niet het resultaat.

##### 6.3.1.1 Endpoints

De endpoints die het component implementeert om deze dienst te leveren. Twee componenten implementeren deze dienst, elk met hetzelfde pad en een eigen lading.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/verbintenissen`, bij het studentinformatiesysteem (KRS) | GET | `aanbodId`, verplicht; `niveau`, `toestand` en `gewijzigdSinds`, optioneel | — | [offering-association.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/offering-association.json) | 200, 400, 404 |
| `/verbintenissen`, bij het roostersysteem | GET | `programmaAanbodId`, verplicht; `periode`, `plaatsingsgroepId`, `studentId` en `gewijzigdSinds`, optioneel | — | Lijst van [scheduled-enrolment.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/scheduled-enrolment.json) | 200, 400 |

Het bekendmaken vraagt geen endpoint van de aanbieder: de melding landt op het endpoint van de afnemer. Het studentinformatiesysteem meldt `verbintenistoestand-gewijzigd`, het roostersysteem `verbintenis-geroosterd`.

De endpoints zijn nog niet vastgesteld.

#### 6.3.2 Operaties

Wat voor elke operatie geldt, staat in [Hoe een operatie beschreven staat](#61-hoe-een-operatie-beschreven-staat).

##### 6.3.2.1 `GET /verbintenissen`, bij het studentinformatiesysteem (KRS)

| | |
|---|---|
| Parameters | `aanbodId`, verplicht, het opleidingsprogramma-aanbod. `niveau`, optioneel, een waarde uit `associationType`. `toestand`, optioneel. `gewijzigdSinds`, optioneel, een tijdstempel (RFC 3339) |
| `200 OK` | `application/json`: de studenten met hun verbintenis per niveau, volgens [offering-association.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/offering-association.json) |
| `400 Bad Request` | een parameterwaarde die de aanbieder niet kent |
| `404 Not Found` | een onbekend `aanbodId` |
| Voorbeeld | `GET /verbintenissen?aanbodId=8c494250-b67a-4666-a762-6f9ec1e70aff&niveau=opleidingsprogramma-aanbod-verbintenis&toestand=ingeschreven` |

Het niveau staat in een veld en niet in een schema per niveau: de velden zijn over de niveaus gelijk. Het kernregistratiesysteem levert alleen de bekostigde verbintenissen: op de opleiding, op het opleidingsprogramma, en op de onderwijseenheid voor een ingeschreven keuzedeel. Het schema draagt ook de verbintenissen op de leergelegenheid en de lesgelegenheid, voor de componenten die ze houden. De toestand loopt van de aanmelding naar de inschrijving; wat de uitvoering na `ingeschreven` van de toestand maakt, ligt nog niet vast. Uitgeschreven staat de lading in het [voorbeeld verbintenissen](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-verbintenissen).

##### 6.3.2.2 `verbintenistoestand-gewijzigd`, door het studentinformatiesysteem (KRS)

Deze melding verstuurt het component naar het afleveradres van de afnemer.

| | |
|---|---|
| Lading | [offering-association-changed.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/offering-association-changed.json): de verwijzing naar de verbintenis, met haar oude en haar nieuwe toestand |
| `200 OK` | bevestigt de ontvangst |
| Herhaling | de afnemer herkent haar aan het `eventId` |
| Opvolging | de afnemer haalt met `GET /verbintenissen` en `gewijzigdSinds` op wat er sinds het moment van de overgang verschoof |

De melding draagt de overgang en niet de hele verbintenis, zodat de geldende toestand bij de bron blijft. Zij heet bij elke afnemer hetzelfde, zodat een afnemer zich met dezelfde naam abonneert welk component hij ook is. Uitgeschreven staat zij in het [voorbeeld verbintenistoestand-gewijzigd](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-verbintenistoestand-gewijzigd).

##### 6.3.2.3 `GET /verbintenissen`, bij het roostersysteem

| | |
|---|---|
| Parameters | `programmaAanbodId`, verplicht. `periode`, `plaatsingsgroepId`, `studentId` en `gewijzigdSinds`, alle optioneel |
| `200 OK` | `application/json`: een lijst met per verbintenis een element volgens [scheduled-enrolment.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/scheduled-enrolment.json) |
| `400 Bad Request` | een parameterwaarde die de aanbieder niet kent |
| Omvang | elke student draagt een verbintenis per gelegenheid, dus de lijst wordt lang; de omhulling en het ophalen in delen liggen nog niet vast |

Het veld `level` zegt op welk niveau de verbintenis hangt. De lading draagt geen persoonsgegevens: het roostersysteem kent de student als sleutel. Uitgeschreven staat zij in het [voorbeeld geroosterde verbintenis](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-geroosterde-verbintenis). Of de toestand `geroosterd` een eigen toestand is of volgt uit het bestaan van een verbintenis op een lesgelegenheid, ligt nog niet vast.

##### 6.3.2.4 `verbintenis-geroosterd`, door het roostersysteem

Deze melding verstuurt het component naar het afleveradres van de afnemer.

| | |
|---|---|
| Lading | [schedule-notification.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/schedule-notification.json), met `eventType` op `verbintenis-geroosterd`: een verwijzing, geen overgang |
| `200 OK` | bevestigt de ontvangst |
| Herhaling | de afnemer herkent haar aan het `eventId` |
| Opvolging | de afnemer haalt de verbintenissen op met `GET /verbintenissen` bij het roostersysteem |

Deze melding draagt een verwijzing, waar die van het studentinformatiesysteem een overgang met oude en nieuwe toestand draagt. Welke van de twee vormen de dienst voorschrijft, ligt nog niet vast.

#### 6.3.3 Gebruikt in

- [Opleidingsprogrammaverbintenis ontsluiten](#54-opleidingsprogrammaverbintenis-ontsluiten)
- [Geroosterde leergelegenheden ontsluiten](#57-geroosterde-leergelegenheden-ontsluiten)


<!-- pagina-einde -->

### 6.4 Verbintenistoestand-afnemer

Het implementerende component volgt de toestand van de verbintenissen die voor hem van belang zijn, en werkt zijn eigen afgeleide beeld daarop bij. Aan de andere kant staat een component dat [verbintenistoestand-aanbieder](#63-verbintenistoestand-aanbieder) implementeert.

#### 6.4.1 Verplichtingen

Een component dat deze dienst implementeert:

- haalt de verbintenissen op voordat het er iets mee doet, zodat het een beeld heeft voordat er een overgang te melden valt.
- neemt de melding van een toestandsovergang aan en haalt daarna de geldende stand op.
- verwerkt dezelfde melding tweemaal zonder effect.
- stelt na een gemiste melding alsnog vast wat ontbreekt, met `gewijzigdSinds`, en haalt dat op.

##### 6.4.1.1 Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `verbintenistoestand-gewijzigd` | POST | — | [offering-association-changed.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/offering-association-changed.json) | — | 200 |
| `verbintenis-geroosterd` | POST | — | [schedule-notification.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/schedule-notification.json) | — | 200 |

Het component neemt de melding aan van de aanbieder waarop het zich abonneert: `verbintenistoestand-gewijzigd` van het studentinformatiesysteem (KRS), `verbintenis-geroosterd` van het roostersysteem. Daarnaast haalt het op bij [verbintenistoestand-aanbieder](#63-verbintenistoestand-aanbieder), met `GET /verbintenissen`. **Ophalen is vereist**: een melding draagt alleen de aanleiding. De meldingen staan beschreven bij [verbintenistoestand-aanbieder](#632-operaties).

#### 6.4.2 Gebruikt in

- [Opleidingsprogrammaverbintenis ontsluiten](#54-opleidingsprogrammaverbintenis-ontsluiten)
- [Geroosterde leergelegenheden ontsluiten](#57-geroosterde-leergelegenheden-ontsluiten)


<!-- pagina-einde -->

### 6.5 Geroosterd-onderwijsaanbod-aanbieder

Het implementerende component publiceert geroosterd onderwijsaanbod per periode: het derde en laatste stadium van aanbod, met de lesgelegenheden, hun tijdstip, het lokaal en de docent. Aan de andere kant staat een component dat [geroosterd-onderwijsaanbod-afnemer](#66-geroosterd-onderwijsaanbod-afnemer) implementeert.

#### 6.5.1 Verplichtingen

Een component dat deze dienst implementeert:

- serveert het geroosterde aanbod per periode, en per leergelegenheid op id.
- maakt bekend dat het rooster voor een periode vaststaat, met een verwijzing en niet met de inhoud.
- houdt de referentie naar aanbod en specificatie intact, zodat de keten van rooster tot specificatie herleidbaar blijft.
- levert het aanbod en niet wie erop zit: de verbintenissen op de gelegenheden gaan met [verbintenistoestand-aanbieder](#63-verbintenistoestand-aanbieder).

##### 6.5.1.1 Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/geroosterd-aanbod` | GET | `programmaAanbodId`, verplicht; `periode`, optioneel, standaard de eerstvolgende; `gewijzigdSinds`, optioneel | — | [timetable.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/timetable.json) | 200, 400 |
| `/geroosterd-aanbod/{id}` | GET | — | — | een leergelegenheid met haar lesgelegenheden, in de vorm van [timetable.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/timetable.json) | 200, 404 |

Het bekendmaken vraagt geen endpoint van de aanbieder: de melding `rooster-vastgesteld` landt op het endpoint van de afnemer.

De endpoints zijn nog niet vastgesteld.

#### 6.5.2 Operaties

Wat voor elke operatie geldt, staat in [Hoe een operatie beschreven staat](#61-hoe-een-operatie-beschreven-staat).

##### 6.5.2.1 `GET /geroosterd-aanbod`

| | |
|---|---|
| Parameters | `programmaAanbodId`, verplicht. `periode`, optioneel, standaard de eerstvolgende. `gewijzigdSinds`, optioneel, een tijdstempel (RFC 3339) |
| `200 OK` | `application/json`: het rooster van die periode, volgens [timetable.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/timetable.json) |
| `400 Bad Request` | een parameterwaarde die de aanbieder niet kent |
| Omvang | één periode van één opleidingsprogramma-aanbod per antwoord; het ophalen in delen ligt nog niet vast |
| Voorbeeld | `GET /geroosterd-aanbod?programmaAanbodId=8c494250-b67a-4666-a762-6f9ec1e70aff&periode=2026-09-01` |

De docent gaat mee als sleutel met zijn personeelsnummer; welke verdere persoonsgegevens over deze koppeling horen, ligt nog niet vast. Uitgeschreven staat de lading in het [voorbeeld rooster](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-rooster).

##### 6.5.2.2 `GET /geroosterd-aanbod/{id}`

| | |
|---|---|
| Parameters | geen |
| `200 OK` | `application/json`: een leergelegenheid met haar lesgelegenheden, in de vorm van de lading bij `GET /geroosterd-aanbod` |
| `404 Not Found` | een onbekend `id`, of de gelegenheid is nog niet geroosterd |

##### 6.5.2.3 `rooster-vastgesteld`

Deze melding verstuurt het component naar het afleveradres van de afnemer.

| | |
|---|---|
| Lading | [schedule-notification.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/schedule-notification.json), met `eventType` op `rooster-vastgesteld`: een verwijzing naar het rooster van een periode |
| `200 OK` | bevestigt de ontvangst |
| Herhaling | de afnemer herkent haar aan het `eventId` |
| Opvolging | de afnemer haalt het rooster op met `GET /geroosterd-aanbod` |

Uitgeschreven staat de melding in het [voorbeeld rooster-vastgesteld](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-rooster-vastgesteld).

#### 6.5.3 Gebruikt in

- [Geroosterde leergelegenheden ontsluiten](#57-geroosterde-leergelegenheden-ontsluiten)


<!-- pagina-einde -->

### 6.6 Geroosterd-onderwijsaanbod-afnemer

Het implementerende component volgt het geroosterde aanbod en haalt het op om het aan student of docent te tonen, of om er zijn eigen planning op af te stemmen. Aan de andere kant staat een component dat [geroosterd-onderwijsaanbod-aanbieder](#65-geroosterd-onderwijsaanbod-aanbieder) implementeert.

#### 6.6.1 Verplichtingen

Een component dat deze dienst implementeert:

- neemt de melding aan dat het rooster voor een periode vaststaat.
- haalt het rooster op via de verwijzing uit die melding.
- verwerkt dezelfde melding tweemaal zonder effect.
- stelt na een gemiste melding alsnog vast wat ontbreekt, met `gewijzigdSinds`, en haalt dat op.

##### 6.6.1.1 Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `rooster-vastgesteld` | POST | — | [schedule-notification.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/schedule-notification.json) | — | 200 |

Daarnaast haalt het component op bij [geroosterd-onderwijsaanbod-aanbieder](#65-geroosterd-onderwijsaanbod-aanbieder), met `GET /geroosterd-aanbod` en `GET /geroosterd-aanbod/{id}`. **Ophalen is vereist**: een melding draagt alleen een verwijzing. De melding staat beschreven bij [geroosterd-onderwijsaanbod-aanbieder](#6523-rooster-vastgesteld).

#### 6.6.2 Gebruikt in

- [Geroosterde leergelegenheden ontsluiten](#57-geroosterde-leergelegenheden-ontsluiten)


<!-- pagina-einde -->

### 6.7 Resultaatstructuur-aanbieder

Het implementerende component stelt de resultaatstructuur beschikbaar: welke toetsonderdelen er zijn, hoe zij wegen en hoe zij aggregeren naar het bovenliggende niveau. Aan de andere kant staat een component dat [resultaatstructuur-afnemer](#68-resultaatstructuur-afnemer) implementeert.

#### 6.7.1 Verplichtingen

Een component dat deze dienst implementeert:

- stelt de resultaatstructuur beschikbaar op id, met versie.
- maakt bekend dat de structuur beschikbaar is en dat zij is gewijzigd.
- draagt bij een wijziging de wijzigingsklasse mee, zodat de afnemer kan bepalen of hij hem kan doorvoeren.
- houdt een eerdere versie beschikbaar, zodat een afnemer die op lopende verbintenissen kan blijven toepassen.

##### 6.7.1.1 Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/examenplanspecificaties/{id}` | GET | `versie`, optioneel, standaard laatst gepubliceerd | — | [result-structure.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/result-structure.json): toetsonderdelen, weging en aggregatie, met de schaal per examenonderdeel uit de overlay [assessment-scale.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/assessment-scale.json) | 200, 400, 404 |

Het endpoint heet naar de resource, `examenplanspecificaties`, en levert de resultaatstructuur. Welke van de twee namen leidend is, is nog niet vastgelegd.

Implementeert de curriculum-ontwerptool deze dienst, dan draagt het endpoint ook de uitvoeringskenmerken van de toetsonderdelen, in de vorm van de overlay [education-design.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/education-design.json).

#### 6.7.2 Operaties

Wat voor elke operatie geldt, staat in [Hoe een operatie beschreven staat](#61-hoe-een-operatie-beschreven-staat).

##### 6.7.2.1 `GET /examenplanspecificaties/{id}`

| | |
|---|---|
| Parameters | `versie`, optioneel. Zonder de parameter levert de aanbieder de laatst gepubliceerde versie |
| `200 OK` | `application/json`: de resultaatstructuur volgens [result-structure.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/result-structure.json), met per examenonderdeel de schaal volgens [assessment-scale.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/assessment-scale.json) |
| `400 Bad Request` | een onbekende versie |
| `404 Not Found` | een onbekend `id` |
| Delta | nog niet belegd, terwijl [U11](#912-u11-toekomstvaste-endpoints-volledige-structuur-en-delta) haar wel vraagt |

De afnamevorm staat al in `assessmentForm`. De schaal komt erbij omdat een afnemer een cijfer anders niet tegen een grens kan wegen. De keuzeregels gaan niet mee: de afnemer krijgt het nominale template, de keuzeruimte hoort bij het kiezen. Uitgeschreven staat de lading in het [voorbeeld resultaatstructuur met beoordelingsschalen](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-resultaatstructuur-met-beoordelingsschalen).

##### 6.7.2.2 `resultaatstructuur-beschikbaar`

Deze melding verstuurt het component naar het afleveradres van de afnemer.

| | |
|---|---|
| Lading | de verwijzing naar de resultaatstructuur, met haar `id` en haar versie. Het schema ligt nog niet vast |
| `200 OK` | bevestigt de ontvangst |
| Herhaling | de afnemer herkent haar aan het `eventId` |
| Opvolging | de afnemer haalt de resultaatstructuur op met `GET /examenplanspecificaties/{id}` |

#### 6.7.3 Gebruikt in

- [Resultaatstructuur ophalen](#58-resultaatstructuur-ophalen)


<!-- pagina-einde -->

### 6.8 Resultaatstructuur-afnemer

Het implementerende component neemt de resultaatstructuur af, richt zijn beoordeling erop in, en beoordeelt een gemelde wijziging voordat het die doorvoert. Aan de andere kant staat een component dat [resultaatstructuur-aanbieder](#67-resultaatstructuur-aanbieder) implementeert.

#### 6.8.1 Verplichtingen

Een component dat deze dienst implementeert:

- neemt de melding aan dat de resultaatstructuur beschikbaar is, en haalt haar op om het nominale template in te richten.
- neemt een wijzigingsmelding aan en toetst die aan zijn acceptatieregels voordat hij hem doorvoert.
- houdt de oude versie geldig voor lopende verbintenissen wanneer de nieuwe alleen op nieuwe instroom wordt toegepast.

##### 6.8.1.1 Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `resultaatstructuur-beschikbaar` | POST | — | Specificatie-id en versie, examenplan-id en versie. Payloadschema nog niet uitgewerkt | — | 200 |
| `examenplanspecificatie-gewijzigd` | POST | — | [specification-changed.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/specification-changed.json), met wijzigingsklasse | — | 200 |

Daarnaast haalt het component de resultaatstructuur op bij [resultaatstructuur-aanbieder](#67-resultaatstructuur-aanbieder), met `GET /examenplanspecificaties/{id}`. **Ophalen is vereist**: een melding draagt alleen een verwijzing. De melding `resultaatstructuur-beschikbaar` staat beschreven bij [resultaatstructuur-aanbieder](#6722-resultaatstructuur-beschikbaar).

Wat het component met de opgehaalde structuur doet, zoals per student een individueel examenplan maken, valt buiten deze dienst.

#### 6.8.2 Gebruikt in

- [Resultaatstructuur ophalen](#58-resultaatstructuur-ophalen)


<!-- pagina-einde -->

### 6.9 Aanmelding-inname-aanbieder

Het implementerende component neemt een elders gedane aanmelding aan, kent haar een eigen identiteit toe en houdt haar toestand opvraagbaar. De aanmelding stroomt hier naar het implementerende component toe. Het aanleverende component implementeert [aanmelding-inname-afnemer](#610-aanmelding-inname-afnemer).

#### 6.9.1 Verplichtingen

Een component dat deze dienst implementeert:

- neemt een aangeleverde aanmelding aan en valideert haar vorm.
- kent de aangenomen aanmelding een eigen identiteit toe, naast de identificatie die de aanleverende partij zelf voert.
- neemt een aanmelding in haar geheel aan of wijst haar in haar geheel af.
- wijst een tweede aanmelding van dezelfde persoon op hetzelfde aanbod af.
- houdt de toestand van een aangenomen aanmelding opvraagbaar op haar id, zodat een gemiste uitkomst alsnog te halen is.
- meldt het oordeel over de inhoud asynchroon, met [verwerkingsuitkomst-aanbieder](#619-verwerkingsuitkomst-aanbieder), op de melding `aanmelding-verwerkt`.

##### 6.9.1.1 Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/aanmeldingen` | POST | — | [application.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/application.json): de persoon en het opleidingsprogramma-aanbod met zijn versie | [application.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/application.json) met het toegekende `id` | 202, 400, 409 |
| `/aanmeldingen/{id}` | GET | — | — | [application.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/application.json) met de huidige toestand | 200, 404 |

De endpoints zijn nog niet vastgesteld.

#### 6.9.2 Operaties

Wat voor elke operatie geldt, staat in [Hoe een operatie beschreven staat](#61-hoe-een-operatie-beschreven-staat).

##### 6.9.2.1 `POST /aanmeldingen`

| | |
|---|---|
| Lading | `application/json`: de aanmelding volgens [application.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/application.json), met de eigen identificatie van de aanleverende partij, het moment van aanmelden, de persoon en het opleidingsprogramma-aanbod met zijn versie. `id` en `state` ontbreken bij aanlevering |
| `202 Accepted` | de aanmelding met haar toegekende `id`. Het oordeel volgt als melding |
| `400 Bad Request` | de bevindingen: de vorm of een verwijzing vraagt herstel |
| `409 Conflict` | dezelfde persoon heeft al een aanmelding op hetzelfde aanbod |
| Atomiciteit | de aanmelding wordt in haar geheel aangenomen of afgewezen |

Uitgeschreven staat de lading in het [voorbeeld aanmelding](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-aanmelding). De aanmelding staat bij aanname in de toestand `aangemeld`. De verbintenissen op de opleiding en het opleidingsprogramma gaan niet over deze operatie mee: het implementerende component maakt ze, en ze komen terug op de uitkomst.

##### 6.9.2.2 `GET /aanmeldingen/{id}`

| | |
|---|---|
| Parameters | geen |
| `200 OK` | `application/json`: de aanmelding met haar huidige toestand |
| `404 Not Found` | een onbekend `id`, of de bewaartermijn is verstreken |

Hoe lang een aanmelding opvraagbaar blijft, ligt nog niet vast.

#### 6.9.3 Gebruikt in

- [Aanmelding aanleveren](#53-aanmelding-aanleveren)


<!-- pagina-einde -->

### 6.10 Aanmelding-inname-afnemer

Het implementerende component levert een aanmelding aan bij een component dat [aanmelding-inname-aanbieder](#69-aanmelding-inname-aanbieder) implementeert, en volgt wat ermee gebeurt.

#### 6.10.1 Verplichtingen

Een component dat deze dienst implementeert:

- levert de aanmelding aan met zijn eigen identificatie erbij, zodat het de uitkomst kan terugvoeren op wat het aanleverde.
- herstelt een aanmelding die bij de poort is afgewezen, en levert haar opnieuw aan.
- neemt het oordeel over de inhoud af met [verwerkingsuitkomst-afnemer](#620-verwerkingsuitkomst-afnemer), op de melding `aanmelding-verwerkt`, en vraagt de toestand op wanneer het een uitkomst mist.

##### 6.10.1.1 Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

Geen eigen endpoint: het component levert aan en vraagt op bij [aanmelding-inname-aanbieder](#69-aanmelding-inname-aanbieder), met `POST /aanmeldingen` en `GET /aanmeldingen/{id}`. De lading en de antwoorden staan daar.

#### 6.10.2 Gebruikt in

- [Aanmelding aanleveren](#53-aanmelding-aanleveren)


<!-- pagina-einde -->

### 6.11 Plaatsingsgroep-aanbieder

Het implementerende component ontsluit de plaatsingsgroepen met de studenten die erin zijn geplaatst, en maakt bekend wanneer die plaatsing wijzigt. Aan de andere kant staat een component dat [plaatsingsgroep-afnemer](#612-plaatsingsgroep-afnemer) implementeert.

#### 6.11.1 Verplichtingen

Een component dat deze dienst implementeert:

- stelt de plaatsingsgroepen van een aanbod beschikbaar met hun leden, met een filter op wijzigingsmoment zodat een afnemer kan vaststellen wat hij mist.
- maakt bekend dat de plaatsing in een groep is gewijzigd, met de aard van de wijziging en de nieuwe omvang, en niet met de hele groep.
- draagt de werkelijke plaatsing en niet de capaciteit: die komt van de planningszijde.

##### 6.11.1.1 Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/plaatsingsgroepen` | GET | `aanbodId`, verplicht; `gewijzigdSinds`, optioneel | — | [placement-group-collection.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/placement-group-collection.json), met per groep [placement-group.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/placement-group.json) | 200, 400, 404 |

Het bekendmaken vraagt geen endpoint van de aanbieder: de melding `plaatsingsgroep-gewijzigd` landt op het endpoint van de afnemer.

De endpoints zijn nog niet vastgesteld.

#### 6.11.2 Operaties

Wat voor elke operatie geldt, staat in [Hoe een operatie beschreven staat](#61-hoe-een-operatie-beschreven-staat).

##### 6.11.2.1 `GET /plaatsingsgroepen`

| | |
|---|---|
| Parameters | `aanbodId`, verplicht, het opleidingsprogramma-aanbod. `gewijzigdSinds`, optioneel, een tijdstempel (RFC 3339) |
| `200 OK` | `application/json`: de plaatsingsgroepen van het aanbod met hun leden, volgens [placement-group-collection.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/placement-group-collection.json) |
| `400 Bad Request` | een parameterwaarde die de aanbieder niet kent |
| `404 Not Found` | een onbekend `aanbodId` |
| Voorbeeld | `GET /plaatsingsgroepen?aanbodId=8c494250-b67a-4666-a762-6f9ec1e70aff` |

Uitgeschreven staat de lading in het [voorbeeld plaatsingsgroepen](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-plaatsingsgroepen). De groep ontstaat bij de intake, die buiten deze keten valt.

##### 6.11.2.2 `plaatsingsgroep-gewijzigd`

Deze melding verstuurt het component naar het afleveradres van de afnemer.

| | |
|---|---|
| Lading | [placement-group-changed.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/placement-group-changed.json): de groep, de aard van de wijziging en haar nieuwe omvang |
| `200 OK` | bevestigt de ontvangst |
| Herhaling | de afnemer herkent haar aan het `eventId` |
| Opvolging | de afnemer haalt de groep met `GET /plaatsingsgroepen` op wanneer hij de leden nodig heeft |

Uitgeschreven staat de melding in het [voorbeeld plaatsingsgroep-gewijzigd](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-plaatsingsgroep-gewijzigd).

#### 6.11.3 Gebruikt in

- [Plaatsingsgroepen ontsluiten](#55-plaatsingsgroepen-ontsluiten)
- [Opleidingsprogrammaverbintenis ontsluiten](#54-opleidingsprogrammaverbintenis-ontsluiten)


<!-- pagina-einde -->

### 6.12 Plaatsingsgroep-afnemer

Het implementerende component neemt de melding aan dat de plaatsing in een groep is gewijzigd, en haalt de plaatsingsgroepen op wanneer het de leden nodig heeft. Aan de andere kant staat een component dat [plaatsingsgroep-aanbieder](#611-plaatsingsgroep-aanbieder) implementeert.

#### 6.12.1 Verplichtingen

Een component dat deze dienst implementeert:

- neemt de melding aan dat een plaatsingsgroep is gewijzigd, en besluit op de omvang of het de leden ophaalt.
- verwerkt dezelfde melding tweemaal zonder effect.
- stelt na een gemiste melding alsnog vast wat ontbreekt, met `gewijzigdSinds`, en haalt dat op.

##### 6.12.1.1 Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `plaatsingsgroep-gewijzigd` | POST | — | [placement-group-changed.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/placement-group-changed.json) | — | 200 |

Daarnaast haalt het component op bij [plaatsingsgroep-aanbieder](#611-plaatsingsgroep-aanbieder), met `GET /plaatsingsgroepen`. **Ophalen is vereist**: een melding draagt alleen de aanleiding. De melding staat beschreven bij [plaatsingsgroep-aanbieder](#61122-plaatsingsgroep-gewijzigd).

#### 6.12.2 Gebruikt in

- [Plaatsingsgroepen ontsluiten](#55-plaatsingsgroepen-ontsluiten)
- [Opleidingsprogrammaverbintenis ontsluiten](#54-opleidingsprogrammaverbintenis-ontsluiten)


<!-- pagina-einde -->

### 6.13 Roosteropdracht-inname-aanbieder

Het implementerende component neemt een elders samengestelde roosteropdracht aan, kent haar een eigen identiteit toe en houdt haar toestand opvraagbaar. De opdracht stroomt hier naar het implementerende component toe. Het aanleverende component implementeert [roosteropdracht-inname-afnemer](#614-roosteropdracht-inname-afnemer).

#### 6.13.1 Verplichtingen

Een component dat deze dienst implementeert:

- neemt een aangeleverde roosteropdracht aan en valideert haar vorm.
- kent de aangenomen opdracht een eigen identiteit toe.
- neemt een opdracht in haar geheel aan of wijst haar in haar geheel af.
- wijst een opdracht af voor een leergelegenheid die in dezelfde periode al in een openstaande opdracht staat.
- houdt de toestand van een aangenomen opdracht opvraagbaar op haar id, met de uitkomst zodra zij geroosterd is.
- meldt de uitkomst asynchroon, met [verwerkingsuitkomst-aanbieder](#619-verwerkingsuitkomst-aanbieder), op de melding `roosteropdracht-verwerkt`: roosteren is mensenwerk dat dagen kan duren.

##### 6.13.1.1 Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/roosteropdrachten` | POST | — | [scheduling-request.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/scheduling-request.json): de te roosteren leergelegenheden met hun groepen en hun omvang | de opdracht met het toegekende `id` | 202, 400, 409 |
| `/roosteropdrachten/{id}` | GET | — | — | de opdracht met haar huidige toestand, en zodra zij geroosterd is de uitkomst volgens [scheduling-result.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/scheduling-result.json) | 200, 404 |

De endpoints zijn nog niet vastgesteld.

#### 6.13.2 Operaties

Wat voor elke operatie geldt, staat in [Hoe een operatie beschreven staat](#61-hoe-een-operatie-beschreven-staat).

##### 6.13.2.1 `POST /roosteropdrachten`

| | |
|---|---|
| Lading | `application/json`: de roosteropdracht volgens [scheduling-request.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/scheduling-request.json) |
| `202 Accepted` | de opdracht met haar toegekende `id`. De uitkomst volgt als melding |
| `400 Bad Request` | de bevindingen: de vorm of een verwijzing vraagt herstel |
| `409 Conflict` | dezelfde leergelegenheid staat al in een openstaande opdracht voor deze periode |
| Atomiciteit | de opdracht wordt in haar geheel aangenomen of afgewezen |

Uitgeschreven staat de lading in het [voorbeeld roosteropdracht](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-roosteropdracht). De groepen staan naast de leergelegenheden en niet erin genest, omdat dezelfde groep meer dan één leergelegenheid kan afnemen. Elke groep draagt haar soort in `groupType`: `plaatsingsgroep`, `planningsgroep` of `lesgroep`. Een groep mag nog leeg zijn: de opdracht bindt de groep aan de gelegenheid, de verbintenis per student ontstaat later.

##### 6.13.2.2 `GET /roosteropdrachten/{id}`

| | |
|---|---|
| Parameters | geen |
| `200 OK` | `application/json`: de opdracht met haar huidige toestand, en zodra zij geroosterd is de uitkomst volgens [scheduling-result.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/scheduling-result.json) |
| `404 Not Found` | een onbekend `id`, of de bewaartermijn is verstreken |

De uitkomst draagt per lesgelegenheid het tijdstip, het lokaal en de docent. Uitgeschreven staat zij in het [voorbeeld roosteruitkomst](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-roosteruitkomst). De verbintenissen van de studenten op die gelegenheden gaan niet over deze dienst mee.

#### 6.13.3 Gebruikt in

- [Leergelegenheden roosteren](#56-leergelegenheden-roosteren)


<!-- pagina-einde -->

### 6.14 Roosteropdracht-inname-afnemer

Het implementerende component levert een roosteropdracht aan bij een component dat [roosteropdracht-inname-aanbieder](#613-roosteropdracht-inname-aanbieder) implementeert, en volgt wat ermee gebeurt.

#### 6.14.1 Verplichtingen

Een component dat deze dienst implementeert:

- levert per periode de te roosteren leergelegenheden aan, met de groepen die ze afnemen en hun omvang.
- herstelt een opdracht die bij de poort is afgewezen, en levert haar opnieuw aan.
- neemt de uitkomst af met [verwerkingsuitkomst-afnemer](#620-verwerkingsuitkomst-afnemer), op de melding `roosteropdracht-verwerkt`, en vraagt de toestand op wanneer het een uitkomst mist.

##### 6.14.1.1 Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

Geen eigen endpoint: het component levert aan en vraagt op bij [roosteropdracht-inname-aanbieder](#613-roosteropdracht-inname-aanbieder), met `POST /roosteropdrachten` en `GET /roosteropdrachten/{id}`. De lading en de antwoorden staan daar.

#### 6.14.2 Gebruikt in

- [Leergelegenheden roosteren](#56-leergelegenheden-roosteren)


<!-- pagina-einde -->

### 6.15 Onderwijsspecificatiestructuur-aanbieder

Het implementerende component stelt de vastgestelde onderwijsspecificatiestructuur beschikbaar en maakt bekend wanneer die verandert. Elk component dat onderwijsspecificaties bezit kan deze dienst implementeren; aan de andere kant staat een component dat [onderwijsspecificatiestructuur-afnemer](#616-onderwijsspecificatiestructuur-afnemer) implementeert.

#### 6.15.1 Verplichtingen

Een component dat deze dienst implementeert:

- stelt de structuur beschikbaar op id, met de versie als parameter en de laatst gepubliceerde als standaard.
- stelt daarnaast de delta tussen twee versies beschikbaar, zodat de afnemer kan kiezen wat hij ophaalt ([U11](#912-u11-toekomstvaste-endpoints-volledige-structuur-en-delta)).
- stelt een lijst beschikbaar met filter op status en wijzigingsmoment, zodat een afnemer kan vaststellen wat hij mist.
- maakt bekend dat een specificatie beschikbaar is, dat hij is gewijzigd, en dat zijn status is gewijzigd zonder nieuwe versie.
- houdt een eerder afgegeven verwijzing geldig: de vorige versie blijft beschikbaar voor lopend gebruik, de nieuwe geldt voor nieuw gebruik.

##### 6.15.1.1 Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/onderwijsspecificaties/{id}` | GET | `versie`, optioneel, standaard laatst gepubliceerd | — | [education-specification.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/education-specification.json) | 200, 400, 404 |
| `/onderwijsspecificaties/{id}/delta` | GET | `van` en `naar`, beide verplicht | — | JSON Patch (RFC 6902), [education-specification-delta.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/education-specification-delta.json) | 200, 400, 404 |
| `/onderwijsspecificaties` | GET | `status`, optioneel, standaard `gepubliceerd`; `gewijzigdSinds`, optioneel | — | Lijst van [specification-reference.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/specification-reference.json) | 200, 400 |

Het bekendmaken van een wijziging vraagt geen endpoint van de aanbieder: waar die melding landt hangt af van hoe de koppeling is ingericht.

Implementeert de curriculum-ontwerptool deze dienst, dan draagt `GET /onderwijsspecificaties/{id}` ook de uitvoeringskenmerken van het ontwerp; zie [Het ontwerp bij de curriculum-ontwerptool](#61524-het-ontwerp-bij-de-curriculum-ontwerptool). Dat het ontwerp gereed is, maakt zij bekend met `ontwerp-gereed`.

#### 6.15.2 Operaties

Wat voor elke operatie geldt, staat in [Hoe een operatie beschreven staat](#61-hoe-een-operatie-beschreven-staat).

##### 6.15.2.1 `GET /onderwijsspecificaties/{id}`

| | |
|---|---|
| Parameters | `versie`, optioneel. Zonder de parameter levert de aanbieder de laatst gepubliceerde versie |
| `200 OK` | `application/json`: de volledige structuur volgens [education-specification.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/education-specification.json), met de onderwijsspecificaties, de regelsets en de leeruitkomsten |
| `400 Bad Request` | een versie die de aanbieder niet kent |
| `404 Not Found` | een onbekend `id` |

Elke afnemer krijgt dezelfde lading. Welke onderdelen hij daarvan gebruikt, staat per afnemer in de [gebruiksprofielen](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/gebruiksprofielen.md). Een uitgeschreven antwoord staat in het [voorbeeld onderwijsspecificatie](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-onderwijsspecificatie).

##### 6.15.2.2 `GET /onderwijsspecificaties/{id}/delta`

| | |
|---|---|
| Parameters | `van` en `naar`, beide een versie en beide verplicht |
| `200 OK` | `application/json-patch+json` (RFC 6902): de wijziging tussen de twee versies, volgens [education-specification-delta.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/education-specification-delta.json). De paden wijzen in de structuur die `GET /onderwijsspecificaties/{id}` levert |
| `400 Bad Request` | een versiepaar dat de aanbieder niet kan samenstellen |
| `404 Not Found` | een onbekend `id` |
| Voorbeeld | `GET /onderwijsspecificaties/{id}/delta?van=0.2.0&naar=0.3.0` |

##### 6.15.2.3 `GET /onderwijsspecificaties`

| | |
|---|---|
| Parameters | `status`, optioneel, standaard `gepubliceerd`. `gewijzigdSinds`, optioneel, een tijdstempel volgens RFC 3339 |
| `200 OK` | `application/json`: een array van [specification-reference.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/specification-reference.json), zonder omhullend object. Per specificatie het id en de laatste versie binnen de gevraagde status |
| `400 Bad Request` | een parameterwaarde die de aanbieder niet kent |
| Voorbeeld | `GET /onderwijsspecificaties?status=gepubliceerd&gewijzigdSinds=2026-09-01T00:00:00Z` |

De lijst dient het herstel na een gemiste melding; de gewone stroom blijft meldinggedreven. De afnemer haalt daarna per verwijzing de structuur op. De lijst kent geen paginering.

##### 6.15.2.4 Het ontwerp bij de curriculum-ontwerptool

Implementeert de curriculum-ontwerptool deze dienst, dan gelden dezelfde drie opvragingen op het ontwerp dat zij bezit, met twee verschillen. Zonder `versie` levert zij de laatst vastgestelde versie. En de lading draagt naast de structuur de uitvoeringskenmerken uit [education-design.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/education-design.json), met de ruimtetypen, de expertiseprofielen en de leermiddelgroepen als eigen arrays naast de onderwijsspecificaties. Een uitgeschreven antwoord staat in het [voorbeeld onderwijsontwerp](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-onderwijsontwerp).

De identiteit van een specificatie blijft gelijk wanneer het ontwerp erbij komt; de versie loopt op.

| Wat er gebeurt | Wat de versie doet | Wat de melding draagt |
|---|---|---|
| Het ontwerp komt bovenop de aangeleverde specificatie | een minor binnen dezelfde identiteit, bijvoorbeeld `0.1.0` naar `0.2.0` | `ontwerp-gereed` met wijzigingsklasse `niet-brekend` |
| Een onderwijsvorm of een toetsinstrument wijzigt | de volgende versie, bijvoorbeeld `0.2.0` naar `0.3.0` | `ontwerp-gereed` opnieuw; de delta geeft de wijziging tussen die twee versies |

De lading wordt in twee lagen gecontroleerd. Het dragende schema, [education-specification.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/education-specification.json) of [result-structure.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/result-structure.json), bewaakt de vorm. De overlay [education-design.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/education-design.json) bewaakt de waarden van de uitvoeringskenmerken: een toetsduur in `min` valideert tegen het dragende schema, en de overlay keurt haar af omdat de eenheid `minuten` of `uren` is.

#### 6.15.3 Gebruikt in

- [Onderwijsspecificatie ophalen](#510-onderwijsspecificatie-ophalen)
- [Reconciliatie](#512-reconciliatie)


<!-- pagina-einde -->

### 6.16 Onderwijsspecificatiestructuur-afnemer

Het implementerende component neemt de onderwijsspecificatiestructuur af en houdt die actueel. Eén contract, ongeacht waarvoor het de specificatie gebruikt. Aan de andere kant staat een component dat [onderwijsspecificatiestructuur-aanbieder](#615-onderwijsspecificatiestructuur-aanbieder) implementeert.

#### 6.16.1 Verplichtingen

Een component dat deze dienst implementeert:

- neemt de meldingen aan dat een specificatie beschikbaar is, is gewijzigd, of van status is veranderd.
- haalt de structuur of de delta op wanneer het hem uitkomt; de melding legt geen termijn op.
- verwerkt dezelfde melding tweemaal zonder effect.
- stelt na een gemiste of onverwerkbare melding alsnog vast wat ontbreekt, via de lijst, en haalt dat op.
- werkt op de versie die de melding noemt, en niet ongevraagd op een nieuwere.

##### 6.16.1.1 Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `specificatie-beschikbaar` | POST | — | [specification-reference.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/specification-reference.json) | — | 200 |
| `specificatie-gewijzigd` | POST | — | [specification-changed.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/specification-changed.json) | — | 200 |
| `specificatie-status-gewijzigd` | POST | — | [specification-status-changed.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/specification-status-changed.json) | — | 200 |
| `ontwerp-gereed` | POST | — | [specification-changed.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/specification-changed.json), met wijzigingsklasse | — | 200 |

Daarnaast haalt het component op bij [onderwijsspecificatiestructuur-aanbieder](#615-onderwijsspecificatiestructuur-aanbieder), met `GET /onderwijsspecificaties/{id}`, `GET /onderwijsspecificaties/{id}/delta` en `GET /onderwijsspecificaties`. **Ophalen is vereist**: een melding draagt alleen een verwijzing.

Alleen de onderwijscatalogus, die het ontwerp ophaalt bij de curriculum-ontwerptool, neemt `ontwerp-gereed` aan.

#### 6.16.2 Operaties

Wat voor elke melding geldt, staat in [Hoe een operatie beschreven staat](#61-hoe-een-operatie-beschreven-staat): de bevestiging met `200 OK`, het herhalen bij uitblijven en het herkennen van een herhaling.

| Melding | Wanneer de aanbieder haar doet | Wat zij draagt | Wat de afnemer daarna doet |
|---|---|---|---|
| `specificatie-beschikbaar` | een specificatie krijgt de status `gepubliceerd` | het id van de specificatie en haar versie | haalt de structuur op met `GET /onderwijsspecificaties/{id}` |
| `specificatie-gewijzigd` | er is een nieuwe versie van een gepubliceerde specificatie | het id, de oude en de nieuwe versie, en de wijzigingsklasse | haalt de delta tussen die twee versies op, of de volledige structuur |
| `specificatie-status-gewijzigd` | de status van een specificatie wijzigt zonder nieuwe versie | het id, de oude en de nieuwe status | stelt zijn eigen beeld bij; er is niets op te halen |
| `ontwerp-gereed` | het ontwerp van een specificatie is gereed in de curriculum-ontwerptool | het id, de oude en de nieuwe versie, en de wijzigingsklasse | haalt het ontwerp op bij de curriculum-ontwerptool |

Geen van deze meldingen draagt de structuur zelf, en geen ervan legt een termijn op. De schema's dragen geen `eventId`: een herhaling herkent de afnemer aan hetzelfde id met dezelfde versie, of dezelfde overgang.

De wijzigingsklasse zegt hoe zwaar een wijziging is: `fundamenteel`, `examenplan`, `onderdeel`, `niet-brekend` of `na-planning-of-roostering`. Wat een afnemer per klasse doet, staat in de [regels](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/regels.md).

#### 6.16.3 Gebruikt in

- [Onderwijsspecificatie ophalen](#510-onderwijsspecificatie-ophalen)


<!-- pagina-einde -->

### 6.17 Afleverabonnement-aanbieder

Het implementerende component stelt de mogelijkheid beschikbaar om vast te leggen waar en waarvoor een ander component meldingen wil ontvangen. Elk component dat meldingen doet kan deze dienst implementeren; aan de andere kant staat een component dat [afleverabonnement-afnemer](#618-afleverabonnement-afnemer) implementeert.

#### 6.17.1 Verplichtingen

Een component dat deze dienst implementeert:

- neemt een registratie aan met een afleveradres en de soorten meldingen waarvoor die geldt.
- maakt herregistratie idempotent op de combinatie van adres en soort: de vorige wordt overschreven, er ontstaat geen dubbele aflevering.
- bevestigt met een identiteit waarmee de registratie later te wijzigen of in te trekken is.

##### 6.17.1.1 Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `/abonnementen` | POST | — | [subscription.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/subscription.json): `callbackUrl` en de soorten meldingen | Abonnement-id | 201, 400 |

#### 6.17.2 Operaties

Wat voor elke operatie geldt, staat in [Hoe een operatie beschreven staat](#61-hoe-een-operatie-beschreven-staat).

##### 6.17.2.1 `POST /abonnementen`

| | |
|---|---|
| Lading | [subscription.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/subscription.json): de `callbackUrl` en de `events`, de soorten meldingen waarop het abonnement slaat |
| `201 Created` | het abonnement met zijn `id` |
| `400 Bad Request` | een onbekende soort melding, of een `callbackUrl` die de aanbieder niet kan gebruiken |
| Herhaling | een registratie met dezelfde `callbackUrl` en dezelfde soort overschrijft de vorige |

De soorten meldingen zijn een gesloten lijst, de enum `events` in het schema. Een abonnement richt het kanaal in en zegt niets over de inhoud van een melding. Loopt de aflevering over een bus of een broker, dan vervalt deze operatie ([U5](#95-u5-bericht-versus-kanaal)).

#### 6.17.3 Gebruikt in

- [Afleverabonnement registreren](#511-afleverabonnement-registreren)


<!-- pagina-einde -->

### 6.18 Afleverabonnement-afnemer

Het implementerende component legt zijn afleveradres vast bij het component waarvan het meldingen wil ontvangen. Dat andere component implementeert [afleverabonnement-aanbieder](#617-afleverabonnement-aanbieder).

#### 6.18.1 Verplichtingen

Een component dat deze dienst implementeert:

- legt afleveradres en soorten meldingen vast voordat er meldingen worden verwacht.
- verwerkt een herregistratie als vervanging van de vorige, niet als een extra.
- houdt de bevestigde identiteit vast, zodat de registratie te wijzigen of in te trekken is.

##### 6.18.1.1 Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

Geen eigen endpoint: het component verstuurt alleen, met `POST /abonnementen` bij [afleverabonnement-aanbieder](#617-afleverabonnement-aanbieder). De meldingen zelf neemt het aan op de endpoints van de afnemerdienst waarop het abonnement slaat, zoals `specificatie-beschikbaar` bij [onderwijsspecificatiestructuur-afnemer](#616-onderwijsspecificatiestructuur-afnemer); de `callbackUrl` wijst naar zo'n endpoint.

#### 6.18.2 Gebruikt in

- [Afleverabonnement registreren](#511-afleverabonnement-registreren)


<!-- pagina-einde -->

### 6.19 Verwerkingsuitkomst-aanbieder

Het implementerende component maakt bekend wat zijn verwerking van een aangeleverde structuur heeft opgeleverd, met een referentie naar wat daarbij is aangemaakt. Aan de andere kant staat een component dat [verwerkingsuitkomst-afnemer](#620-verwerkingsuitkomst-afnemer) implementeert.

#### 6.19.1 Verplichtingen

Een component dat deze dienst implementeert:

- meldt de uitkomst: ontvangen, gestart, gelukt, niet gelukt of afgekeurd, tenzij de koppeling eigen statussen vastlegt.
- onderscheidt niet-terminale van terminale uitkomsten, zodat de afnemer weet wanneer hij zijn eigen status mag bijstellen.
- draagt bij een geslaagde verwerking een referentie naar wat is aangemaakt, en niet de instantie zelf ([U3](#93-u3-resource-eigenaarschap)).
- draagt bij afkeuring of falen de reden, in een vorm die de afnemer kan verwerken.
- behandelt afkeuring als geldige uitkomst: niet kunnen of niet willen verwerken is een antwoord, geen fout.

##### 6.19.1.1 Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

Geen eigen endpoint: het component verstuurt de uitkomst alleen. De endpoints die haar aannemen staan bij [verwerkingsuitkomst-afnemer](#620-verwerkingsuitkomst-afnemer); welk endpoint een koppeling gebruikt, staat in de tabel hieronder.

#### 6.19.2 De uitkomsten

| Status | Sluit de verwerking af | Wat de aanbieder meldt | Wat de afnemer daarop doet |
|---|---|---|---|
| `ontvangen` | nee | wat is aangeleverd of opgehaald, is aangenomen | wacht de uitkomst af |
| `gestart` | nee | de verwerking loopt | wacht de uitkomst af |
| `gelukt` | ja | de verwerking is geslaagd, met de verwijzing naar wat is aangemaakt | gebruikt de verwijzing, en haalt het aangemaakte op wanneer hij de inhoud nodig heeft |
| `nietGelukt` | ja | de verwerking liep vast, met de reden of de verwijzing naar waar die te lezen is | leest de reden en biedt zo nodig opnieuw aan |
| `afgekeurd` | ja | wat is aangeboden, is afgekeurd, met de reden | herstelt en biedt opnieuw aan; wat hij aanbood blijft beschikbaar |

Welk endpoint de uitkomst aanneemt en welke verwijzing zij draagt, hangt af van de koppeling.

| Koppeling | Endpoint | Lading | Wat de uitkomst draagt |
|---|---|---|---|
| [Aanmelding aanleveren](#53-aanmelding-aanleveren) | `aanmelding-verwerkt` | nog niet vastgelegd | de toestand van de aanmelding; bij aanname de verbintenissen die zijn ontstaan, bij afwijzing de reden |
| [Leergelegenheden roosteren](#56-leergelegenheden-roosteren) | `roosteropdracht-verwerkt` | [scheduling-result.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/scheduling-result.json) | in plaats van de statussen hierboven `geroosterd`, `deelsGeroosterd` of `nietRealiseerbaar`, met de roosteruitkomst: per lesgelegenheid het tijdstip, het lokaal en de docent, en de knelpunten waar roosteren niet lukte. Uitgeschreven in het [voorbeeld roosteruitkomst](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/voorbeeldpayloads.md#voorbeeld-roosteruitkomst) |

Draagt het schema een `eventId`, dan herkent de afnemer een herhaalde melding daaraan ([Hoe een operatie beschreven staat](#61-hoe-een-operatie-beschreven-staat)).

#### 6.19.3 Gebruikt in

- [Nominaal template inrichten](#59-nominaal-template-inrichten)
- [Aanmelding aanleveren](#53-aanmelding-aanleveren)
- [Leergelegenheden roosteren](#56-leergelegenheden-roosteren)


<!-- pagina-einde -->

### 6.20 Verwerkingsuitkomst-afnemer

Het implementerende component neemt de uitkomst van een verwerking af en stelt zijn eigen beeld daarop bij. Aan de andere kant staat een component dat [verwerkingsuitkomst-aanbieder](#619-verwerkingsuitkomst-aanbieder) implementeert.

#### 6.20.1 Verplichtingen

Een component dat deze dienst implementeert:

- neemt elke uitkomst aan, ook een niet-terminale, en bevestigt de ontvangst.
- stelt de eigen afgeleide status alleen bij op een terminale uitkomst.
- behandelt afkeuring als geldige uitkomst en niet als fout van het kanaal.
- haalt het aangemaakte op via de meegeleverde referentie wanneer hij het wil inzien.

##### 6.20.1.1 Endpoints

De endpoints die het component implementeert om deze dienst te leveren.

| Endpoint | Methode | Parameters | Request | Response | Statuscodes |
|---|---|---|---|---|---|
| `verwerkingsuitkomst` | POST | — | [processing-status.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/processing-status.json) | — | 200 |
| `aanmelding-verwerkt` | POST | — | nog niet vastgelegd | — | 200 |
| `roosteropdracht-verwerkt` | POST | — | [scheduling-result.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/scheduling-result.json) | — | 200 |

Bij [Specificatie ter vaststelling aanbieden](../onderwijsaanbod/Koppelingen/specificatie-ter-vaststelling-aanbieden.md) draagt de uitkomst daarnaast het leverings-id en de bevindingen, in de vorm van [intake-outcome.json](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/schemas/intake-outcome.json). Een uitkomst met een specificatieverwijzing valideert ook tegen processing-status.json.

Een component implementeert alleen het endpoint van de koppelingen waarin het afnemer is. [Aanmelding aanleveren](#53-aanmelding-aanleveren) gebruikt `aanmelding-verwerkt` en [Leergelegenheden roosteren](#56-leergelegenheden-roosteren) `roosteropdracht-verwerkt`; de andere koppelingen gebruiken `verwerkingsuitkomst`.

Wat elke status betekent, welk endpoint een koppeling gebruikt en welke lading de uitkomst per koppeling draagt, staat bij [verwerkingsuitkomst-aanbieder](#6192-de-uitkomsten).

#### 6.20.2 Gebruikt in

- [Nominaal template inrichten](#59-nominaal-template-inrichten)
- [Aanmelding aanleveren](#53-aanmelding-aanleveren)
- [Leergelegenheden roosteren](#56-leergelegenheden-roosteren)


<!-- pagina-einde -->

## 7 Interactiepatronen

Een interactiepatroon beschrijft hoe twee partijen informatie uitwisselen, los van welke partijen dat zijn en welke informatie het betreft. De [koppelingen](#5-koppelingen) kiezen per berichtstroom een patroon en vullen het in met de systemen, de berichten en de payloads van die koppeling; het patroon zelf staat hier één keer, in rollen in plaats van systeemnamen.

Die rollen worden vervuld door [applicatiecomponenten](../../Algemeen/Applicatiecomponenten). Welke component welke rol heeft volgt uit resource-eigenaarschap ([U3](#93-u3-resource-eigenaarschap)): het component dat de resource bezit is de **bezitter**, het component dat hem afneemt de **consument**. Dat wisselt per resource, ook voor één component: de onderwijscatalogus is bezitter van de onderwijsspecificaties in [Onderwijsspecificatie ophalen](#510-onderwijsspecificatie-ophalen), en consument van het opleidingsaanbod dat planning bezit in [Opleidingsaanbod aanmaken](../onderwijsaanbod/Koppelingen/opleidingsaanbod-aanmaken.md).

Alle vijf komen uit bestaande catalogi en dragen de naam die daar geldt; per patroon staat de keuze om het te gebruiken en de beperking die OKx eroverheen legt. De eisen aan aflevering, idempotentie, foutafhandeling en volgorde gelden voor elk asynchroon bericht in dit pakket en staan in [ADR 0018](../../Referentiemateriaal/adr/0018-enterprise-messaging-patronen-voor-betrouwbare-koppelvlakken.md); hoe een bericht bij de ontvanger komt is een inrichtingskeuze ([U5](#95-u5-bericht-versus-kanaal)).

| Patroon | Waarvoor | Naam uit |
|---|---|---|
| [Event Notification](#71-event-notification) | De bezitter meldt dat er iets is, de consument haalt het op wanneer het hem uitkomt | Fowler |
| [Event-Carried State Transfer](#72-event-carried-state-transfer) | Het event draagt de wijziging zelf, de ontvanger hoeft niets op te halen | Fowler |
| [Asynchronous Request-Reply](#73-asynchronous-request-reply) | De verwerking duurt; de uitkomst komt terug als apart bericht | Azure Cloud Design Patterns, AIP-151 |
| [Request-Reply](#74-request-reply) | De afnemer vraagt zelf op, zonder voorafgaand event | Enterprise Integration Patterns |
| [Subscription registration](#75-subscription-registration) | Vastleggen waar events afgeleverd mogen worden | WebSub (W3C Recommendation); CloudEvents Subscriptions (0.1-wip) |

Twee onderscheidingen bepalen de keuze. Of het event genoeg draagt om zonder opvraag te handelen scheidt de eerste twee. Wie begint scheidt de derde van de vierde: bij Asynchronous Request-Reply komt de uitkomst ongevraagd terug op iets dat de ander startte, bij Request-Reply vraagt de afnemer zelf.


<!-- pagina-einde -->

### 7.1 Event Notification

De bezitter meldt met een dun bericht dát er iets is veranderd, met een verwijzing naar de resource; de consument haalt die op wanneer het hem uitkomt. De naam en de afbakening komen van [Martin Fowler](https://martinfowler.com/articles/201701-event-driven.html); dat het bericht een verwijzing draagt in plaats van de inhoud is [Claim Check](https://www.enterpriseintegrationpatterns.com/patterns/messaging/StoreInLibrary.html), in CloudEvents het attribuut `dataref`. Binnen OKx ligt de keuze voor dit patroon vast als [uitgangspunt U4](#94-u4-event-notification).

#### 7.1.1 Wanneer

De bezitter weet wanneer iets wijzigt, de consument niet. Hem laten pollen kost verkeer en loopt altijd achter op de wijziging. Hem de volledige inhoud toesturen levert het omgekeerde probleem op: de bezitter wordt afhankelijk van de verwerkingssnelheid van de consument, en verstuurt inhoud aan partijen die er maar een deel van gebruiken.

Event Notification haalt die twee uit elkaar. Het event draagt de aanleiding, de opvraag draagt de inhoud.

#### 7.1.2 Verloop

![Event Notification: volgorde van de interacties](../../Algemeen/src/diagrammen/interactiepatronen/event-notification.png)

| Bericht | Richting | Synchroniciteit | Draagt | Draagt niet |
|---|---|---|---|---|
| Event | bezitter naar consument | Asynchroon | Resource-id, versie, de aanleiding | De inhoud van de resource |
| Opvraag | consument naar bezitter | Synchroon | Id, gevraagde versie of versiebereik | — |
| Antwoord | bezitter naar consument | Synchroon | De resource of de delta | — |

#### 7.1.3 Eigenschappen

Het event legt geen termijn op en verplicht niet tot ophalen. Er is geen bevestiging dat de consument de resource heeft opgehaald, en de bezitter wacht daar niet op; wil hij weten wat de verwerking opleverde, dan is dat [Asynchronous Request-Reply](#73-asynchronous-request-reply).

De consument kiest de vorm van wat hij ophaalt: de volledige structuur of de delta tussen twee versies ([U11](#912-u11-toekomstvaste-endpoints-volledige-structuur-en-delta)).

Omdat de inhoud bij de bezitter blijft staan, is een gemist event herstelbaar: de consument haalt alsnog op met [Request-Reply](#74-request-reply). Dat is het verschil met [Event-Carried State Transfer](#72-event-carried-state-transfer), waar een verloren bericht verloren informatie is.

Het event is idempotent op event-id en de volgorde blijft behouden per resource-id, niet daarbuiten. De opvraag is alleen-lezen en zonder neveneffect.

#### 7.1.4 Toegepast in

| Koppeling | Wat gemeld wordt | Wat opgehaald wordt |
|---|---|---|
| [Onderwijsspecificatie ophalen](#510-onderwijsspecificatie-ophalen) | Specificatie beschikbaar; specificatie gewijzigd | Onderwijsspecificatiestructuur of delta |
| [Resultaatstructuur ophalen](#58-resultaatstructuur-ophalen) | Resultaatstructuur beschikbaar; examenplanspecificatie gewijzigd | Resultaatstructuur |


<!-- pagina-einde -->

### 7.2 Event-Carried State Transfer

Het event draagt de gewijzigde waarde zelf, zodat de ontvanger zijn afgeleide beeld bijwerkt zonder iets op te halen. De naam en het onderscheid met [Event Notification](#71-event-notification) komen van [Martin Fowler](https://martinfowler.com/articles/201701-event-driven.html).

#### 7.2.1 Wanneer

De wijziging is volledig in het event uit te drukken en er valt niets zinnigs op te halen. Dat is het geval bij een toestandsovergang die los staat van een nieuwe versie van de resource: de resource zelf is niet veranderd, alleen zijn status. Een opvraag zou dezelfde structuur teruggeven als de ontvanger al heeft.

#### 7.2.2 Verloop

![Event-Carried State Transfer: volgorde van de interacties](../../Algemeen/src/diagrammen/interactiepatronen/event-carried-state-transfer.png)

| Bericht | Richting | Synchroniciteit | Draagt | Draagt niet |
|---|---|---|---|---|
| Event | bezitter naar consument | Asynchroon | Object-id, oude waarde, nieuwe waarde | Een verwijzing die tot opvragen uitnodigt |

#### 7.2.3 Eigenschappen

**Een verloren bericht is verloren informatie.** Bij [Event Notification](#71-event-notification) staat de inhoud nog bij de bezitter en haalt de consument hem alsnog op; hier is het event de enige drager. Volgorde per object-id is daarom niet comfortabel maar noodzakelijk: twee overgangen in de verkeerde volgorde laten de ontvanger achter met een verkeerde status en zonder bron om op terug te vallen.

Het event draagt inhoud en niet alleen een verwijzing. Dataminimalisatie weegt hier dus zwaarder dan bij de andere patronen: het event draagt wat de ontvanger nodig heeft om zijn afgeleide status te bepalen, en niet meer.

Wat de ontvanger met de overgang doet is applicatiefunctionaliteit en valt buiten de koppeling.

#### 7.2.4 Toegepast in

*Geen in deze specificatie.*


<!-- pagina-einde -->

### 7.3 Asynchronous Request-Reply

De verwerking duurt langer dan een aanroep mag duren, dus de uitkomst komt terug als een apart bericht met een referentie naar wat de verwerker heeft aangemaakt. De naam komt uit de [Azure Cloud Design Patterns](https://learn.microsoft.com/en-us/azure/architecture/patterns/asynchronous-request-reply); wie de verwerking als opvraagbare resource modelleert volgt [AIP-151, Long-running operations](https://google.aip.dev/151).

#### 7.3.1 Wanneer

De consument kan niet in dezelfde aanroep antwoorden. Zijn verwerking duurt te lang, kan gedeeltelijk slagen, en kan stuklopen op gronden die alleen hij kent: een structuur die niet valide is, regels waarbinnen geen geldige uitkomst bestaat, of een uitkomst die lopende afspraken zou raken. De aanroep openhouden tot dat rond is bindt de bezitter aan de doorlooptijd van de consument.

#### 7.3.2 Verloop

![Asynchronous Request-Reply: volgorde van de interacties](../../Algemeen/src/diagrammen/interactiepatronen/asynchronous-request-reply.png)

| Bericht | Richting | Synchroniciteit | Draagt | Draagt niet |
|---|---|---|---|---|
| Statusmelding | consument naar bezitter | Asynchroon | Status, referentie naar het aangemaakte, bij falen de reden | De aangemaakte instantie zelf |
| Opvraag | bezitter naar consument | Synchroon | De referentie uit de statusmelding | — |

#### 7.3.3 Eigenschappen

**De consument wordt bezitter van wat hij aanmaakt** ([U3](#93-u3-resource-eigenaarschap)). Daarom draagt de statusmelding een referentie en niet de instantie: wie hem wil inzien haalt hem op bij de nieuwe bezitter. De terugweg is daarmee opnieuw [Event Notification](#71-event-notification), met de rollen omgedraaid.

Eén verwerking levert meer dan één statusmelding op. `Ontvangen` en `gestart` zijn niet-terminaal en zeggen alleen dat het bericht is aangekomen en het proces loopt; `gelukt`, `niet gelukt` en `afgekeurd` sluiten de verwerking af. Alleen op een terminale status stelt de bezitter zijn eigen afgeleide status bij.

**De uitkomst zit in de statuswaarde, niet in het patroon.** Of de verwerking slaagt, afketst op een validatiefout, of vraagt om een besluit dat buiten de koppeling valt: het is in alle gevallen dezelfde uitwisseling met een andere waarde in het statusveld. Dat een bericht niet aankomt is iets anders — dat is een aflevervraagstuk.

OKx duwt de status terug als event. Het alternatief uit AIP-151, de verwerking als opvraagbare resource waar de bezitter zelf naar kijkt, vraagt geen afleveradres bij de tegenpartij en dus geen [Subscription registration](#75-subscription-registration).

#### 7.3.4 Toegepast in

| Koppeling | Wat teruggemeld wordt | Referentie naar |
|---|---|---|
| [Nominaal template inrichten](#59-nominaal-template-inrichten) | Uitkomst van de inrichting | De inrichting |


<!-- pagina-einde -->

### 7.4 Request-Reply

De afnemer vraagt op en krijgt antwoord, op een moment dat hij zelf kiest en zonder voorafgaand event. De naam komt uit [Enterprise Integration Patterns](https://www.enterpriseintegrationpatterns.com/patterns/messaging/RequestReply.html).

#### 7.4.1 Wanneer

Er is geen aanleiding van de andere kant, of de aanleiding is er wel geweest maar niet aangekomen. Twee gevallen: de afnemer richt zich in en heeft de huidige stand nodig, of hij herstelt nadat een event in de dead letter channel is beland en haalt op wat hij gemist heeft.

#### 7.4.2 Verloop

![Request-Reply: volgorde van de interacties](../../Algemeen/src/diagrammen/interactiepatronen/request-reply.png)

| Bericht | Richting | Synchroniciteit | Draagt | Draagt niet |
|---|---|---|---|---|
| Opvraag | consument naar bezitter | Synchroon | Id en versie, of een filter op status en wijzigingsmoment | — |
| Antwoord | bezitter naar consument | Synchroon | De resource, of een lijst van id's met hun laatste versie | De inhoud van elk item in een lijstantwoord |

#### 7.4.3 Eigenschappen

De opvraag is alleen-lezen en zonder neveneffect: herhaald aanroepen geeft hetzelfde resultaat, en dubbele ontvangst is onschadelijk.

**De lijst- of queryvariant is de herstelroute, niet de reguliere route.** Hij bestaat om te herstellen na een verloren event; de reguliere stroom blijft event-gedreven. Wie hem als polling-mechanisme gebruikt draait het model om dat [Event Notification](#71-event-notification) vastlegt.

Een lijstantwoord draagt verwijzingen, geen inhoud: id's met hun laatste versie, waarna de afnemer ophaalt wat hij nodig heeft.

#### 7.4.4 Toegepast in

| Koppeling | Waarvoor |
|---|---|
| [Reconciliatie](#512-reconciliatie) | Gepubliceerde specificaties of aanbod-instanties opnieuw opvragen na een gemist event |
| [Resultaatstructuur ophalen](#58-resultaatstructuur-ophalen) | Resultaatstructuur ophalen bij inrichting |


<!-- pagina-einde -->

### 7.5 Subscription registration

Een partij legt bij de ander vast waar events afgeleverd mogen worden, en voor welke soorten. De enige vastgestelde standaard voor dit patroon is [WebSub](https://www.w3.org/TR/websub/), een W3C Recommendation. De [CloudEvents Subscriptions API](https://github.com/cloudevents/spec/blob/main/subscriptions/spec.md) beschrijft hetzelfde patroon uitgebreider, maar draagt versie 0.1-wip en is nooit vrijgegeven; die is een richting om te volgen, geen grond om op te bouwen. Een Nederlandse abonneerstandaard is er niet: het [NL GOV profiel voor CloudEvents](https://gitdocumentatie.logius.nl/publicatie/notificatieservices/CloudEvents-NL/) legt het formaat van een event vast en houdt abonneren buiten scope.

#### 7.5.1 Wanneer

Voorwaarde onder elk push-patroon. Zolang de bezitter geen afleveradres kent, kan hij niets melden en valt [Event Notification](#71-event-notification) terug op opvragen. Beide partijen registreren over en weer, elk voor de events die de ander van hem ontvangt.

#### 7.5.2 Verloop

![Subscription registration: volgorde van de interacties](../../Algemeen/src/diagrammen/interactiepatronen/subscription-registration.png)

| Bericht | Richting | Synchroniciteit | Draagt | Draagt niet |
|---|---|---|---|---|
| Registratie | abonnee naar bron | Synchroon | Afleveradres en de event-soorten | Inhoudelijke gegevens |
| Bevestiging | bron naar abonnee | Synchroon | Abonnement-id | — |

#### 7.5.3 Eigenschappen

Registratie is idempotent op de combinatie van afleveradres en event-soort: herregistratie overschrijft de vorige en levert geen dubbele aflevering op.

**Het abonnement hoort bij het kanaal, niet bij het bericht** ([U5](#95-u5-bericht-versus-kanaal)). Het bestaat omdat aflevering via webhooks loopt, en vervalt zodra die via een bus of broker gaat. De berichten zelf veranderen daar niet van.

WebSub voegt twee dingen toe die OKx nu niet vastlegt: een verificatiehandshake waarmee de bron controleert of het opgegeven adres de registratie werkelijk wil, en ondertekening van elk afgeleverd bericht zodat de ontvanger de herkomst kan vaststellen. Zonder die twee kan een derde een afleveradres laten registreren, en kan een ontvanger niet vaststellen dat een binnengekomen event van de bron komt.

#### 7.5.4 Toegepast in

| Koppeling | Waarvoor |
|---|---|
| [Afleverabonnement registreren](#511-afleverabonnement-registreren) | Afleveradres vastleggen voor de meldingen die een afnemer van een aanbieder ontvangt |


<!-- pagina-einde -->

## 8 Auth-standaard voor koppelvlakken

**Aanleiding.** Geen enkele koppeling in dit pakket legt vast hoe een consument zich bij een endpoint authenticeert. Zonder een gedeelde standaard verzint elke koppeling dat opnieuw, en twee leveranciers die beide "aan de koppeling voldoen" kunnen alsnog niet verbinden omdat de een OAuth2 verwacht en de ander een API-sleutel. Dit document legt één mechanisme vast voor alle koppelvlakken in dit pakket.

Dit is, net als de uitgangspunten, een repo-brede keuze, geen keuze per koppeling: elke koppeling verwijst hierheen in plaats van authenticatie opnieuw te beschrijven.

### 8.1 Mechanisme: OAuth 2.0 Client Credentials

Consument en leverancier wisselen vooraf, buiten de koppeling om, een `client_id` en `client_secret` uit (onboarding/registratie, bilateraal per koppeling). Een consument vraagt daarmee een access token op bij de token-endpoint van het systeem dat hij aanroept, via de **Client Credentials grant** ([RFC 6749 §4.4](https://www.rfc-editor.org/rfc/rfc6749#section-4.4)): geen gebruiker in de lus, puur systeem-naar-systeem.

Elk systeem dat endpoints serveert is verantwoordelijk voor zijn eigen token-endpoint (of een eigen identity provider erachter); er is geen centrale OKx-brede autorisatieserver. Dat sluit aan bij [U3, resource-eigenaarschap](#93-u3-resource-eigenaarschap): wie de resource bezit, bezit ook de toegang ertoe.

![Token ophalen en een endpoint aanroepen: volgorde van de interacties](../../Algemeen/src/diagrammen/beveiliging/token-ophalen-en-een-endpoint-aanroepen.png)

### 8.2 Toepassing op webhook-aflevering

Een webhook-event is zelf ook een HTTP-aanroep, van de bezitter naar de callback-URL die de ontvanger bij het registreren van zijn abonnement heeft opgegeven. Dezelfde regel geldt dan omgekeerd: de afzender authenticeert zich bij het afleveren met een Bearer-token, opgehaald bij de token-endpoint van de ontvanger, met de credentials die bij de abonnementregistratie zijn afgesproken.

### 8.3 Wat dit niet regelt

- **Scopes en autorisatieclaims** binnen het token: welke velden of operaties een token precies mag, is nog niet uitgewerkt.
- **Tokenlevensduur en vernieuwing**: Client Credentials kent geen refresh token; een consument vraagt bij verval opnieuw een token op. De concrete geldigheidsduur is een inrichtingskeuze van de leverancier.
- **Sleutelbeheer**: rotatie en intrekking van `client_secret` zijn een operationele afspraak tussen de partijen, geen onderdeel van deze standaard.
- **Gebruikersauthenticatie**: alle koppelingen in dit pakket zijn systeem-naar-systeem; een leerling of medewerker komt nergens in de lus voor. Delegated auth (authorization code grant) valt daarmee buiten scope.


<!-- pagina-einde -->

## 9 Uitgangspunten voor koppelingen

**Aanleiding.** Bij het uitwerken van de eerste koppelingen bleek dat elk document dezelfde aannames opnieuw uitlegde: wat een beschrijving vastlegt en wat niet, wie welke resource bezit, waarom een event dun blijft. Die herhaling maakte de documenten langer dan nodig en, erger, liet de redenering op meerdere plekken uit elkaar lopen zodra er iets wijzigde. Daarom staan de gedeelde aannames hier eenmaal.

Deze uitgangspunten gelden voor **elke** koppeling in dit pakket en voor de payloads die zij uitwisselt. Een individueel document noemt het uitgangspunt in één regel en verwijst hierheen; het herhaalt de motivering niet. Zo hoeft een wijziging in de redenering maar op één plek te gebeuren.

De uitgangspunten zijn genummerd (U1 tot en met U11) zodat je er in een document of een review naar kunt verwijzen: "conform U5".

Herkomst: de [OKx-architectuurprincipes](../../Referentiemateriaal/principes/principes.md) en [OKx-uitgangspunten](../../Referentiemateriaal/principes/uitgangspunten.md), plus de architectuurbesluiten in [`Referentiemateriaal/adr/`](../../Referentiemateriaal/adr). Waar een uitgangspunt op een besluit steunt, staat dat erbij.

### 9.1 U1. Bouwblokken liggen vast, de keuze van koppelingen is vrij

De **bouwblokken** zijn normatief: de koppelvlakdiensten met hun endpoints en payloads, en de interactiepatronen. Wie een bouwblok implementeert, implementeert het zoals het beschreven staat. Daardoor sluiten twee partijen die dezelfde berichtstroom implementeren op elkaar aan zonder aanvullende afspraak. Hoe een partij een bouwblok intern realiseert, blijft haar eigen keuze. Vast liggen de bouwblokken vanaf versie `1.0.0` van hun pakket; daaronder is een pakket alfa en kan een bouwblok nog wijzigen ([release management, §3](../../Algemeen/release-management/Release-management-algemeen.md#3-versienummering)).

De **keuze van koppelingen** is vrij. Een partij implementeert de koppelingen die zij nodig heeft; OKx verplicht niemand tot een koppeling en legt niet op wie met wie koppelt. Binnen een koppeling is niets vrij: wie haar implementeert, implementeert in zijn rol elke berichtstroom ervan. Voor twee partijen die dezelfde koppeling implementeren, staat daarmee vast welke stromen er tussen hen lopen.

De afweging is die tussen vrijheid en aansluiting. Een vrije keuze per stroom laat elke partij precies bouwen wat zij nodig heeft, maar garandeert niet dat twee partijen dezelfde stromen hebben. Een koppeling legt de verplichting op het niveau van één doel. De prijs is dat een partij een stroom implementeert die zij binnen die koppeling zelf niet nodig heeft.

De scenario's waarmee een stroom wordt toegelicht zijn illustratief: ze onderbouwen waarom een bouwblok bestaat, maar leggen zelf niets vast.

De bouwblokken komen voort uit die scenario's. We hebben nog beperkt zicht op de werking van het ecosysteem; door koppeling voor koppeling en scenario voor scenario de interacties te bestuderen, ontdekken we welke operaties, endpoints en data nodig zijn. De **som** van de koppelingbeschrijvingen levert de koppelvlakspecificatie per referentiecomponent op: de endpoints en operaties die dat component kan bieden, elk gegrond in een beschreven interactie.

![Van scenario naar koppelvlakspecificatie: scenario's en latere behoeften leveren koppelingen op, die samen per component de koppelvlakspecificatie vormen](../../Algemeen/src/diagrammen/uitgangspunten/van-scenario-naar-koppelvlakspecificatie.png)

De beschreven koppelingen zijn **niet uitputtend**. Nieuwe functionaliteit kan operaties vragen die niet uit de huidige scenario's naar voren komen. Voorbeeld: een studentkeuzesysteem dat namens een student onderwijs aanvraagt dat nog niet bestaat. Zo'n behoefte komt binnen als nieuw scenario met een eigen koppelingbeschrijving, en onderbouwt daarmee een nieuwe operatie op het koppelvlak. Het koppelvlak houdt die ruimte.

Sluit aan op [OKx-AP04 — Koppelvlakken als open, gestandaardiseerde contracten](../../Referentiemateriaal/principes/principes.md#okx-ap04--koppelvlakken-als-open-gestandaardiseerde-contracten) (het externe contract ligt vast, de interne realisatie niet), [OKx-AP02 — Semantiek vóór techniek](../../Referentiemateriaal/principes/principes.md#okx-ap02--semantiek-vóór-techniek) (geen API-first zonder voorafgaande keten- en informatiemodelcontext) en [OKx-AP06 — Contracten zijn versieerbaar en evolueerbaar](../../Referentiemateriaal/principes/principes.md#okx-ap06--contracten-zijn-versieerbaar-en-evolueerbaar).

### 9.2 U2. Koppeling versus koppelvlak

Een **koppeling** is één of meer endpoint-interacties met één doel, tussen een aanbieder en een afnemer. Zij is afgeleid van een applicatiedienst uit de domeinarchitectuur en komt één op één overeen met een OEAPI-profiel; de opbouw en de ontwerpregels staan bij [Koppelingen](#5-koppelingen). Een **koppelvlak** is de verzameling van alle koppelingen die één component raken, als aanbieder of als afnemer; de koppelvlakspecificatie is de optelsom per component.

Dit verfijnt [ADR 0021](../../Referentiemateriaal/adr/0021-koppeling-versus-koppelvlak-terminologie.md), waarin een koppeling de volledige informatiestroom tussen twee referentiecomponenten was. Wat dat besluit één koppeling noemt, zoals onderwijscatalogus naar planning en roostering, bestaat hier uit meerdere koppelingen met elk een eigen doel.

### 9.3 U3. Resource-eigenaarschap

Elk systeem bezit zijn eigen resource en is er de enige bron van. De onderwijscatalogus bezit de onderwijsspecificaties, planning bezit het onderwijsaanbod, roostering bezit het rooster, het studentinformatiesysteem bezit de verbintenissen en resultaten. Niemand kopieert de resource van een ander.

Over de koppeling gaan daarom **referenties** (uuid) en niet de resource zelf, tenzij die expliciet wordt opgevraagd. Dat voorkomt dat dezelfde gegevens op meerdere plekken een eigen leven gaan leiden.

### 9.4 U4. Event notification

Een melding over een koppeling is dun: zij draagt de aanleiding en een verwijzing, niet de inhoud, en de afnemer haalt de resource zelf op. Het patroon staat uitgewerkt bij [Event Notification](#71-event-notification).

Dit uitgangspunt legt de keuze vast en niet het patroon: elke koppeling in dit pakket gebruikt het, en het is geen afweging per koppeling. Vastgelegd in [ADR 0040](../../Referentiemateriaal/adr/0040-wijzigingen-specificaties-via-publish-subscribe.md).

### 9.5 U5. Bericht versus kanaal

Een koppeling legt het **bericht** vast: wat erin staat, wanneer het wordt verstuurd, hoe een ontvanger een herhaling herkent, en in welke volgorde berichten over dezelfde sleutel aankomen.

Hoe dat bericht bij de ontvanger komt, het **kanaal**, is een inrichtingskeuze van instelling en leverancier: een webhook, een bus, een broker of een cloud-pubsubdienst. OKx schrijft dat product niet voor.

Het kanaal is daarmee niet volledig vrij. [ADR 0018](../../Referentiemateriaal/adr/0018-enterprise-messaging-patronen-voor-betrouwbare-koppelvlakken.md) is technologie-agnostisch maar niet vrijblijvend: welk kanaal je ook kiest, het moet aantoonbaar vier eigenschappen leveren.

| Eigenschap | Wat het betekent | Waarom het niet vrij is |
|---|---|---|
| Gegarandeerde aflevering | Een bericht raakt niet stil zoek | Zonder deze eigenschap merkt de keten een gemiste mutatie pas veel later |
| Idempotente verwerking | Een herhaald bericht heeft geen extra effect | Vereist een stabiel event-id in het bericht; dat is dus wel onze zorg |
| Dead-letterpad | Onverwerkbare berichten komen ergens zichtbaar terecht | Anders verdwijnt een fout zonder spoor |
| Volgorde per sleutel | Berichten over dezelfde entiteit komen in volgorde aan | Veel cloud-pubsubdiensten garanderen dit niet standaard en vragen expliciete configuratie |

De laatste is de scherpste. Twee implementaties die allebei "een bericht sturen" maar de volgorde per entiteitsleutel niet bewaken, leveren verschillende uitkomsten op bij statusovergangen.

**Open punt.** Welk afleveringsmechanisme partijen onderling kiezen is nog niet belegd. Twee systemen die beide aan het bericht voldoen maar waarvan het ene een webhook aanbiedt en het andere op een eigen broker publiceert, kunnen zonder afspraak of adapter alsnog niet koppelen. Dat is een vraag voor het koppelvlak, niet voor een afzonderlijke koppeling.

### 9.6 U6. Semantiek uit de ankertabel

Begrippen komen uit de [ankertabel](../../Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#betrokken-informatie-bij-proces): kader, beoogde leeruitkomst, specificatie, aanbod, verbintenis, resultaat. Geen verzonnen termen; subtypen voluit met backquotes.

De **leeruitkomst is de sleutel**. Specificaties verankeren erop, en onderwijsresultaten worden erop behaald ([ADR 0022](../../Referentiemateriaal/adr/0022-resultaatbegrippen-conform-rosa-koi.md), conform het ROSA Kernmodel Onderwijsinformatie). Verankering gebeurt op de uuid van de leeruitkomst, niet op een tekstcode; een leesbare aanduiding mag ernaast staan.

### 9.7 U7. Payload plat met verwijzingen, en de sleutelconventie

Objecten staan in **platte arrays** met een zelfverwijzende ouder-pointer, niet fysiek genest. Daardoor is elk object los adresseerbaar en los te versioneren, en hoef je geen halve boom mee te sturen om één onderdeel te wijzigen. De prijs is dat de hiërarchie niet meer uit de JSON zelf blijkt; daarom hoort er een instantieboom bij (U8).

**Sleutelconventie.** Het eigen sleutelveld van een object binnen zijn array heet `id`. Zodra een veld naar een ander object wijst, draagt het een expliciete naam die zegt waarheen: `bovenliggendSpecificatieId`, `bovenliggendAanbodId`, `leeruitkomstId`, `locatieId`, `specificatieVerwijzing.specificatieId`. Een kaal `bovenliggendId` is context-gevoelig en dus niet toegestaan.

Dit wijkt bewust af van de Open Onderwijs API, die getypeerde sleutels hanteert zoals `educationSpecificationId`. De payloads zijn Nederlandstalig, dus die afwijking bestond al; te betrekken bij de latere binding (uitgangspunt [OEAPI, tenzij](../../Referentiemateriaal/principes/uitgangspunten.md#technologie-en-standaarden)).

**Taal.** Veldnamen en waarden in het Nederlands, met de Engelse of OEAPI-term tussen haakjes waar dat helpt.

### 9.8 U8. Machine-interpreteerbaar, met leesbare weergaven

Elke payload heeft een **JSON Schema** (draft 2020-12) in de [informatie- en gegevensmodellen](https://github.com/Npuls-OKx/Public/blob/informatie-en-gegevensmodellen-v0.1.0/Informatie-en-gegevensmodellen/README.md) dat de vorm vastlegt: types, verplicht of optioneel, enums en patronen. Enumeraties horen daar, niet in een aparte tabel. De volwassenheid wordt op het schema zelf gemarkeerd (`$comment`), niet in de documenttitel of de doelstelling (zie U10).

Sluit aan op de uitgangspunten [machine-interpreteerbare formaten](../../Referentiemateriaal/principes/uitgangspunten.md#technologie-en-standaarden) en [show don't tell](../../Referentiemateriaal/principes/uitgangspunten.md#afstemming-en-beschrijvingswijze).

### 9.9 U9. Scenario's en persona's

Documenten werken **leerroute 1** (regulier) uit aan de hand van persona **Jochem**, opleiding Apothekersassistent (SBB-kwalificatiedossier 23450, kwalificatie 27141). Leerroute 2 (temporiseren) en 3 (versnellen) volgen als **verschil** ten opzichte daarvan: de structuur blijft gelijk, een handvol attributen wijzigt.

De route en de persona staan volledig uitgewerkt in het [kaderscenario leerroute 1 — regulier](../../Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md). Dat document is de kaderstellende basis waarop de koppelingen hier doorbouwen; het beschrijft per processtap wat er gebeurt en welke informatie beweegt. De overige leerroutes: [`kaderscenario's/`](../../Referentiemateriaal/kaderscenario's).

### 9.10 U10. Scope- en documentdiscipline

- **Intra-instelling eerst.** Koppelingen worden eerst binnen één instelling uitgewerkt; federatie en cross-instelling volgen gefaseerd ([ADR 0008](../../Referentiemateriaal/adr/0008-scope-planning-eerst-intra-instelling.md)).
- **Scope sluit af.** Een document benoemt positief wat in scope is, noemt de afbakeningen die anders verwarring geven, en sluit af met de regel dat al het overige buiten het document valt. Een lezer hoeft dan niet te raden of iets vergeten of bewust weggelaten is.
- **Doel is toetsbaar.** Een document benoemt welke vragen het beantwoordt en wanneer het geslaagd is.
- **Geen statusaanduiding in de inhoud.** Woorden als "alpha" of "een eerste versie" horen niet in een titel, doel of scope. De volwassenheid van een artefact noteer je op dat artefact (bijvoorbeeld op het schema); de status van het werk staat in de pull request en de git-historie.
- **Geen metadatakop, geen issueverwijzingen.** Auteurschap en datums komen uit de git-historie; de weg waarlangs een document tot stand kwam staat in de pull requests. Deze documenten worden gereleased en moeten leesbaar zijn voor iemand die geen toegang heeft tot het werkproces erachter. Een verwijzing naar een issuenummer zegt zo'n lezer niets en veroudert bovendien: schrijf in plaats daarvan de **aanleiding** uit in de inleiding.
- **De inleiding is zelfdragend.** Ze benoemt de **aanleiding** (welk probleem of welke waarneming aanleiding gaf tot dit document), de **context** (waar het in de keten zit), het **doel** (welke vragen het beantwoordt) en de **scope** (wat er wel en niet in staat). Wie alleen de inleiding leest, weet of dit document zijn vraag beantwoordt.
- **Verwijzingen zijn links**, ook naar besluiten en naar andere documenten in deze map.

De bredere schrijfstijl staat in [`.cursor/rules/docs-style.mdc`](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/.cursor/rules/docs-style.mdc).

### 9.11 Gerelateerde documenten

- [Instap voor nieuwkomers](../README.md): ketenoverzicht, hoofdplaat, afkortingenlegenda en leesvolgorde.
- [OKx-architectuurprincipes](../../Referentiemateriaal/principes/principes.md) en [OKx-uitgangspunten](../../Referentiemateriaal/principes/uitgangspunten.md): de richting waarop deze uitgangspunten steunen.

### 9.12 U11. Toekomstvaste endpoints: volledige structuur en delta

OKx definieert endpoints die ook toekomstige scenario's mogelijk maken. Waar een resource als structuur wordt ontsloten, biedt de eigenaar daarom beide vormen aan: de volledige structuur en de wijziging (delta). Een implementatie kiest zelf wat bij haar situatie past: een eenvoudige implementatie verwerkt de volledige structuur opnieuw, een rijkere implementatie verwerkt alleen de delta.

Waarom: de keten kent implementaties van verschillende volwassenheid, en scenario's die we nog niet kennen. Eén verplichte vorm dwingt óf onnodige complexiteit af (delta-berekening voor wie die niet nodig heeft) óf onnodig zwaar verkeer (volledige structuur voor wie alleen de wijziging wil). Twee vormen op dezelfde resource houden beide routes open zonder de semantiek te splitsen.

Zichtbaar in de koppeling [Onderwijsspecificatie ophalen](#5103-specificatiewijziging-melden): de wijzigingsmelding is dun (conform U4), waarna de afnemer de volledige structuur of de delta ophaalt.
