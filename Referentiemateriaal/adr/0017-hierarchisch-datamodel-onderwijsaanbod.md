# Onderwijsaanbod is een hiërarchie, met leeruitkomsten en studielast per niveau

Datum: 2026-04-20

Status: actief

## Context

In het [kernteamoverleg over studentkeuze, roostering, planning en proofs of concept van 17 april 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260417_okx_kernteam_inhoud_uitwerken_studentkeuze_roostering_planning_pocs/summary.md) is benadrukt dat planning alleen werkt als het onderwijsaanbod gestructureerd en datagedreven is vastgelegd. Daarbij is een hiërarchische opbouw genoemd: programma, opleidingsonderdelen, leergelegenheden en lessen. In het [kernteamoverleg over StudentKiest van 13 april 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260413_okx_kernteam_inhoud_uitwerken_studentkiest/summary.md) was al een hiërarchie benoemd die aansluit op het keuzeniveau: programma, leertaak, leeractiviteit en lesopdracht, waarbij de student kiest op het niveau van de leeractiviteit ([ADR 0011](0011-keuzeniveau-leeractiviteit.md)).

## Overwogen opties

- **Een plat model zonder hiërarchie: een losse lijst van aanbod.** Een eenvoudig datamodel, maar onvoldoende voor planning, roostering en aggregatie; het keuzeniveau is onduidelijk, en studielast en afhankelijkheden zijn lastig te begrijpen.
- **Een hiërarchie met leeruitkomsten en studielast per niveau (gekozen).** Consistentie voor planning, analyse en koppelvlakken, aansluiting op het keuzeniveau, en ondersteuning van de proof of concept tussen catalogus en roostering. Het vraagt datakwaliteit en beheer, en een expliciete mapping naar de constructen van OEAPI.

## Besluit

OKx modelleert onderwijsaanbod en de uitwerking van route en traject als een hiërarchie van samenstellende onderdelen, van macro naar micro. De naamgeving van de niveaus kan per sector en instelling verschillen, maar het model ondersteunt ten minste het onderscheid tussen de macrostructuur (programma) en het keuzeniveau (leeractiviteit). Elk relevant niveau kan gekoppeld zijn aan één of meer leeruitkomsten, en kan een studielast dragen in SBU (mbo) of EC (hoger onderwijs), zoals in [ADR 0004](0004-leeruitkomsten-sbu-ec-logistieke-containergrootte.md). Waar dat van toepassing is, kan het model verwijzen naar externe begrippenkaders en taxonomieën, zoals CompetentNL, kwalificatiedossiers of Bloom-niveaus voor complexiteit, zonder dat OKx die kaders inhoudelijk definieert.

## Impact

- Specificaties bieden ruimte om zowel macro (programma, onderdeel) als micro (leeractiviteit) eenduidig uit te wisselen, met studielast en koppelingen naar leeruitkomsten.
- Waar OEAPI-termen worden gebruikt (program, course, learning component), wordt de mapping naar deze hiërarchie expliciet gemaakt, zoals de [principes](../principes/principes.md) vragen.
- Een eerste uitwerking van de keten tussen onderwijscatalogus en planning is in het overleg genoemd als logisch kader om te toetsen of dit datamodel de planning voedt. Dit besluit schrijft geen aanpak of planning voor die proof of concept voor.
- Dat de studielast van de delen optelt tot die van het geheel, staat in [ADR 0037](0037-aggregatie-invariant-studielast.md).
- De twee overleggen noemen verschillende niveaus, en [ADR 0032](0032-hierarchie-programma-leertaak-leeractiviteit-lesopdracht.md) en [ADR 0019](0019-gelaagdheid-kwalificatie-specificatie-aanbod.md) noemen er weer andere. Welke indeling geldt, is nog niet besloten.
- In het ArchiMate-model in de meta-repository komen informatieobjecten voor de niveaus, met onderdeel-van-relaties, studielast en koppelingen naar leeruitkomsten, en de mapping naar de OEAPI-constructen.
