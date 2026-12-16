## Uitwerking in het LMS op basis van het ontwerp uit de catalogus

Status: Voorstel

Datum: 2026-12-16

### Context

In de onderwijscatalogus (OC) ligt het ontwerp van het onderwijs: de specificatiestructuur van opleiding, programma, onderwijseenheid en leeronderdeel, met de toetsonderdeelspecificatie. Die structuur ontstaat bij het ontwerpen van het curriculum. Daarna werkt een onderwijsontwikkelaar het onderwijs fijnmazig uit: lessen, opdrachten, toetsen, deadlines, leervormen en leermaterialen.

De vraag is in welk systeem die fijne uitwerking gebeurt, en wat de catalogus ervan weet. Twee richtingen lagen op tafel. In een sparsessie op 4 november 2026 stelde het team vast dat de onderwijsontwikkelaar in de praktijk in het leermanagementsysteem (LMS) werkt, en dat de catalogus alleen een verwijzing terug nodig heeft ([meta-issue 501](https://github.com/Npuls-OKx/meta/issues/501)). In de sessie over fase 4 van de leerroute-uitwerking op 1 december 2026 lag de richting dat de catalogus elk afgerond leeronderdeel opnieuw naar het LMS stuurt ([meta-issue 610](https://github.com/Npuls-OKx/meta/issues/610)).

Dit besluit kiest tussen die twee. De werkbrief staat in [meta-issue 630](https://github.com/Npuls-OKx/meta/issues/630).

### Beslissing

1. De onderwijsontwikkelaar werkt de les en de toets uit in het LMS.
2. Die uitwerking gebeurt op basis van het ontwerp uit de onderwijscatalogus. Elk onderdeel dat in het LMS ontstaat, hangt aan een specificatie die de catalogus kent.
3. De catalogus blijft de bron van het ontwerp (resource-eigenaarschap, [U3](../../Koppelvlakspecificaties/uitgangspunten.md#u3-resource-eigenaarschap)). Het LMS bezit de inrichting en de fijne uitwerking daaronder.

Twee redenen dragen het besluit:

- **De beschrijflast kan later verschuiven.** Omdat het LMS op het ontwerp uit de catalogus bouwt, kan een instelling een deel van de beschrijving later in de catalogus leggen, zonder dat de keten anders wordt ingericht.
- **De catalogus kent alles wat in het LMS ontstaat.** Een onderdeel in het LMS zonder specificatie in de catalogus is voor de rest van de keten onzichtbaar: voor planning, roostering, het studentvolgsysteem en de student.

```mermaid
flowchart LR
    OC["Onderwijscatalogus<br/>bezit: ontwerp, specificatiestructuur"]
    LMS["LMS<br/>bezit: inrichting, les- en toetsuitwerking"]
    OO(["Onderwijsontwikkelaar"])
    OC -- "ontwerp: specificatiestructuur" --> LMS
    OO -- "werkt uit" --> LMS
    LMS -. "status en referentie,<br/>gekoppeld aan een specificatie" .-> OC
```

### Alternatieven

- **Optie A: uitwerken in het LMS, met alleen een verwijzing terug** ([meta-issue 501](https://github.com/Npuls-OKx/meta/issues/501)). Het LMS is vrij in wat het opbouwt en meldt alleen een adres en een status terug. Afgewezen: dan ontstaan in het LMS onderdelen die de catalogus niet kent, en ligt de beschrijflast vast in het LMS.
- **Optie B: de catalogus stuurt elk afgerond leeronderdeel opnieuw naar het LMS** (sessie 1 december 2026). De fijne uitwerking ligt dan in de catalogus en het LMS ontvangt haar. Afgewezen: de onderwijsontwikkelaar werkt in het LMS, en de catalogus wordt zo een werkomgeving die de praktijk niet volgt.

### Consequenties

Voor de koppeling tussen onderwijscatalogus en LMS (OC-LMS), uitgewerkt in het [interactiepatroon](../../Koppelvlakspecificaties/Interactiepatronen/onderwijscatalogus-leermanagementsysteem.md):

- **Het ontwerp gaat naar het LMS vóór de uitwerking begint.** Het LMS haalt de specificatiestructuur op, tot en met het leeronderdeel en de toetsonderdeelspecificatie. Dat dekken het melden van een beschikbare specificatie (L1) en het ophalen van de structuur (L2).
- **Wat het LMS opbouwt verwijst naar een specificatie.** De inrichtingsstatus met referentie (L3) en de leermiddelkoppeling (L4 en L5) dragen het id en de versie van de specificatie waar zij aan hangen.
- **Een wijziging in het ontwerp volgt het LMS.** Het melden van een specificatiewijziging (L6) blijft de route; het LMS werkt zijn inrichting bij op het nieuwe ontwerp.
- **De les- en toetsuitwerking blijft in het LMS.** Lessen, opdrachten, deadlines en leermaterialen horen bij de inrichting van het LMS. Een uitwisseling daarvan is een toekomstbeeld voor het geval de beschrijflast verschuift, buiten de huidige scope van de koppeling.
- Een aanvullende eis aan de koppeling, zoals een controle dat een LMS-onderdeel aan een bekende specificatie hangt, volgt in de uitwerking van het interactiepatroon.

Voor de leerroute-uitwerking in de meta-repository: fase 4 toont de uitwerking in het LMS op basis van het ontwerp uit fase 1 en 2.

Voor het ArchiMate-model in de meta-repository: geen wijziging uit dit besluit zelf.

### Relaties en links

- ADR's: [0019](0019-conceptuele-gelaagdheid-kwalificatie-specificatie-aanbod-rosa-koi.md) (gelaagdheid specificatie en aanbod), [0020](0020-curriculumontwerp-onderwijscatalogus-happy-flow-synchronisatie-en-federatie-adopt-klonen.md) (notify-then-pull vanuit het curriculumontwerp)
- Koppelvlakspecificaties: [interactiepatroon OC-LMS](../../Koppelvlakspecificaties/Interactiepatronen/onderwijscatalogus-leermanagementsysteem.md), [leermanagementsysteem](../../Koppelvlakspecificaties/Applicatiecomponenten/leermanagementsysteem.md), [onderwijscatalogus](../../Koppelvlakspecificaties/Applicatiecomponenten/onderwijscatalogus.md)
- Meta: [meta-issue 630](https://github.com/Npuls-OKx/meta/issues/630) (werkbrief), [meta-issue 501](https://github.com/Npuls-OKx/meta/issues/501) (verwijzing terug), [meta-issue 610](https://github.com/Npuls-OKx/meta/issues/610) (fase 4), [meta-issue 503](https://github.com/Npuls-OKx/meta/issues/503) (specificatiestructuur als input)
- ArchiMate model: geen wijziging
