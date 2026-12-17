# Drie lagen tussen kwalificatie en uitvoering: kwalificatiekader, onderwijsspecificatie en onderwijsaanbod

Datum: 2026-05-01

Status: actief

## Context

In het [overleg over informatiestromen en de hoofdplaat van 1 mei 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260501_nde_nvd_informatie_stromen_hoofdplaat/summary.md) ([transcript](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260501_nde_nvd_informatie_stromen_hoofdplaat/transcript.md)) is het informatiemodel verder uitgewerkt, om inhoudelijke consistentie te bereiken en discussies met externe architecten, onder meer over de verwijzing naar MORA, te vermijden. De kern:

- Strikte kolommen: kwalificatiekader of kwalificatiedossier, onderwijsspecificatie (het ontwerp) en onderwijsaanbod (de realisatie), met daaronder de sporen voor toetsing en resultaat.
- Leeruitkomsten staan los van het kwalificatiekader; zie [ADR 0038](0038-plaatsing-van-leeruitkomsten.md).
- De structuur is een gerichte acyclische graaf (DAG), zonder kringredeneringen; informeel heet ze ook een boomstructuur.
- De onderwijsspecificatie is uitgelijnd met ROSA en het Kernmodel Onderwijsinformatie (KOI), en de termen voor het aanbod sluiten daarop aan; zie [ADR 0039](0039-naamgeving-volgens-rosa-en-koi.md).

In het eerdere [overleg over SKS, examens en resultaatstructuren van 28 april 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260428_okx_nde_nvd_sks_examens_resultaat_structuren/summary.md) speelde dezelfde spanning: het examen als abstracte container, het exameninstrument, de resultaatstructuur, en de verwarring tussen opleidingsonderdeel, onderwijseenheid, leeronderdeel en leeractiviteit (de alignment tussen MORA en HORA). Dat overleg benadrukte ook dat leeruitkomsten en onderwijsspecificaties verschillende rollen hebben, "wat" tegenover "hoe", met EC of SBU als brug. Dit besluit herdefinieert dat niet, maar plaatst het in de lagen.

## Overwogen opties

- **Alles is een beloofde leeruitkomst op het niveau van het dossier, zoals in sommige MORA-voorstellen.** Eenvoudig te tekenen in één blok, maar in strijd met de onderwijskundige praktijk en met de terminologie van de sectorstandaarden; het lokt debat met architecten uit.
- **Alleen het aanbod modelleren, met de specificatie impliciet.** Minder objecttypen, maar geen heldere bron voor curriculumontwerp, examenstructuur en planning.
- **Drie lagen, met de naamgeving van ROSA en KOI en een expliciete plaatsing van leeruitkomsten (gekozen).** Sluit aan bij de standaarden en bij het onderscheid tussen examen en specificatie uit het overleg van 28 april. Het vraagt een zorgvuldige mapping naar OEAPI en het bijhouden van nieuwe releases van de standaarden.

## Besluit

OKx gebruikt in domein- en koppelvlakbeschrijvingen drie hoofdlagen tussen kwalificatie en uitvoering: kwalificatiekader, onderwijsspecificatie en onderwijsaanbod. Het aanbod omvat de verbintenissen en resultaten, op de granulariteit die past bij ROSA en KOI.

### De lagen per niveau

Het model maakt de informatiestapeling zichtbaar die OKx overal gebruikt. Per niveau van het kwalificatiekader (een rij) is er een beoogde uitkomst, een specificatie, een aanbod, een verbintenis en uiteindelijk een resultaat.

| Kolom | Betekenis | Aansluiting op OEAPI |
| --- | --- | --- |
| **Kwalificatiekader** | Normatief kader uit SBB of CROHO dat bepaalt wat geldig is | `qualificationReference` (OKx) met `levelOfQualification` en `fieldsOfStudy` |
| **Beoogde leeruitkomst** | Inhoudelijke uitkomsten die op dit niveau gedekt moeten worden | `LearningOutcome` (OEAPI) met OKx `hierarchyLevel` |
| **Onderwijsspecificatie** | Het ontwerp: wat gaan we organiseren | `Programme`, `Course`, `LearningComponent`, `TestComponent` met OKx `educationSpecification` |
| **Onderwijsaanbod** | Een concrete instantie in tijd en capaciteit | `*Offering` met `OfferingProperties` |
| **Onderwijsverbintenis** | De relatie tussen student en aanbod (intekening of inschrijving) | `Association` met `AssociationProperties` |
| **Onderwijsresultaat** | Resultaat, aanwezigheid of afronding op die verbintenis | `Association.state` en resultaatattributen op het aanbod (OEAPI) |

De termen zijn uitgelijnd met klus 53 van het MBO Digitaal Architectuurberaad (alignment MORA en HORA) en met de ROSA-terminologie.

| Kwalificatiekader | Beoogde leeruitkomst | Onderwijsspecificatie | Onderwijsaanbod | Onderwijsverbintenis | Onderwijsresultaat |
| --- | --- | --- | --- | --- | --- |
| `Kwalificatiedossier` | *niet op dit niveau* | `Opleidingsspecificatie` | `Opleidingsaanbod` | `Opleidingsverbintenis` | `Opleidingsresultaat` |
| `Kwalificatie` | *niet op dit niveau* | `Opleidingsprogramma specificatie` | `Opleidingsprogramma aanbod` | `Opleidingsprogramma verbintenis` | `Opleidingsprogramma resultaat` |
| `Kerntaak` | **Verzameling van verzamelingen leeruitkomsten**: een werkproces heeft meerdere leeruitkomsten en een kerntaak meerdere werkprocessen, dus een lijst met lijsten van leeruitkomsten | `Onderwijseenheid specificatie` | `Onderwijseenheid aanbod` | `Onderwijseenheid verbintenis` | `Onderwijseenheid resultaat` |
| `Werkproces` | **Verzameling leeruitkomsten**, of van onderop een verzameling van verzamelingen lesuitkomsten | `Leeronderdeel specificatie` | **Leergelegenheid** = `LearningComponentOffering` waar `LearningComponent.consumer.okx.hierarchyLevel = learning_activity` | `Association` op `LearningComponentOffering` | `Association.state` (eventueel met een resultaatkoppeling) |
| *niet in het kwalificatiekader* | `Lesdoel / Lesuitkomst` | `Lesspecificatie` | **Lesgelegenheid** = `LearningComponentOffering` waar `LearningComponent.consumer.okx.hierarchyLevel = lesson_assignment` | `Association` op `LearningComponentOffering` | `Association.state` (eventueel met aanwezigheid of resultaat) |
| Summatief: vaststelling door de examencommissie tegen de leeruitkomsten; formatief: beleid van de instelling | `Lesuitkomst`, `Leeruitkomst`, `Werkproces` of sets daarvan (de scope van de toetsing) | `Toetsonderdeel specificatie` | `Toetsgelegenheid` | `Toetsgelegenheid verbintenis` | `Toetsresultaat / Aanwezigheid` |

OKx richt zich in dit profiel vooral op de laag van het werkproces. De leergelegenheid, een groep lessen, leidt uiteindelijk tot individueel geroosterde lessen. Binnen die lessen kunnen weer individuele of geneste lessen zitten, en ook die moeten in de toekomst recursief volgens dit datamodel te modelleren zijn. Dat geldt ook voor diepere lagen, zoals een lessenreeks of leeractiviteiten binnen een les. Onder een leergelegenheid of lessenreeks kan dus nog een hiërarchie van leeronderdelen bestaan. Dat raakt direct hoe het datamodel de aggregatie van opleidingen en programma's van onderop en van bovenaf ondersteunt.

## Impact

- De hiërarchie van macro naar micro en de aggregatie van SBU of EC blijven gelden zoals in [ADR 0017](0017-hierarchisch-datamodel-onderwijsaanbod.md) en [ADR 0037](0037-aggregatie-invariant-studielast.md); dit besluit voegt de scheiding tussen kader, specificatie en aanbod toe. De verbintenis bij het aanbod is uitgewerkt in [ADR 0043](0043-verbintenis-hoort-bij-het-aanbod.md), de resultaatkant in [ADR 0022](0022-resultaatbegrippen-conform-rosa-koi.md).
- Specificaties en sequentiediagrammen gebruiken de termen uit deze lagen consequent.
- Onderwijskundigen en examencommissies krijgen een kader voor waar formatief, summatief en toetsing in de matrix thuishoren; de verdieping volgt in aparte uitwerkingen.
- De keten van SKS via toetsinstrumenten naar de resultaatstructuur in het SVS, beschreven op 28 april, blijft functioneel onder [ADR 0009](0009-sks-svs-rollenverdeling-keuze-vs-resultaat-voortgang.md). Dit besluit plaatst de gegevens waarop die structuren steunen in de kolommen specificatie en aanbod.
- De niveaus in de tabel wijken af van die in ADR 0017 en [ADR 0032](0032-hierarchie-programma-leertaak-leeractiviteit-lesopdracht.md). Welke indeling geldt, is nog niet besloten.
- Een eerste vertaling naar OEAPI van 1 mei 2026 staat in de meta-repository: het [specificatiedocument OKx op OEAPI](https://github.com/Npuls-OKx/meta/blob/8930f0f9e6c64d39adfdd068d9a7a5c56a611530/architecture/agent-artifacts/eerste-vertaalpoging-naar-oeapi-met-ai/doc/20260501_Specificatie_document_OKx_OEAPI_profiel.md).
- In het ArchiMate-model in de meta-repository weerspiegelen de views rond het informatiemodel, de hoofdplaat en het MOKA-informatiemodel de drie kolommen in beeld en elementnamen. Relaties naar specificatie- en aanbodobjecten volgen de termen van ROSA en KOI, en cycli worden vermeden volgens de DAG-gedachte. Zie ook de documenten over [informatiestromen](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/doc/OKx_Informatiesstromen.md) en over [informatiestromen, ArchiMate en de MOKA-view](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/doc/OKx_Informatiestromen-ArchiMate-en-MOKA-view.md).
