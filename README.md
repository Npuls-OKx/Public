# OKx Public

De **publieke bron** van de releaseartefacten van **OKx** (Onderwijskoppelingen): de specificaties waarmee instellingen en leveranciers gestandaardiseerde koppelvlakken voor onderwijslogistiek kunnen bouwen.

OKx werkt aan uniforme koppelvlakken zodat systemen in de onderwijsketen beter samenwerken. De scope start bij het MBO en breidt later uit naar het HO. OKx is onderdeel van [Npuls, pilaar Leren Zonder Drempels](https://npuls.nl/project-onderwijskoppelingen).

## Wat staat waar

| Map | Container | Inhoud |
| --- | --- | --- |
| [`Koppelvlakspecificaties/`](Koppelvlakspecificaties/) | Source Material | Per interactieketen een releasepakket **koppelvlakspecificatie**: de stromen van de keten, haar koppelingen met hun berichtstromen en haar koppelvlakdiensten |
| [`Algemeen/`](Algemeen/) | Source Material | Wat voor elke keten geldt en in elk releasedocument meegaat: de uitgangspunten, de auth-standaard, de interactiepatronen, de applicatiecomponenten, de koppelingen en diensten die elke keten gebruikt, en het LikeC4-model. Daarnaast het releasebeheer voor alle pakketten |
| [`Informatie-en-gegevensmodellen/`](Informatie-en-gegevensmodellen/) | Source Material | Het releasepakket **informatie- en gegevensmodellen**: het logisch gegevensmodel met de entiteiten achter de payloads, de JSON Schema's als technisch gegevensmodel, de regels die zo'n schema niet kan uitdrukken, en per koppeling welk deel ervan meegaat |
| [`Referentiemateriaal/`](Referentiemateriaal/) | Reference Material | De principes en uitgangspunten, de kaderscenario's per leerroute met hun persona's, en de architectuurbesluiten (ADR's) waarop de specificaties steunen; onderbouwing, geen onderdeel van een releasepakket |
| [`scripts/`](scripts/) | CI/CD | Gereedschap, waaronder de generator en validator voor de schema- en instantiebomen in de payload-specificaties |

De kolom *Container* verwijst naar het repo-setupmodel, dat deze repository beschrijft als **Public source**: de bron van de releaseartefacten, naast een private projectrepository en de gepubliceerde releasepakketten. Elk releasepakket is een map met een `release.json`, draagt een eigen versie en wordt onder een eigen tag uitgebracht; de koppelvlakspecificatie bouwt op de informatie- en gegevensmodellen en legt in haar manifest vast op welke versie.

**Templates staan bij hun onderwerp**, niet in een aparte map: wie een koppeling schrijft, vindt het template naast de uitgangspunten en de bestaande specificaties waar hij zich toch aan spiegelt. De container *Documentation* uit het repo-setupmodel wordt ingevuld door de README's zelf, die per map de weg wijzen.

## Waar te beginnen

Nieuw hier? Begin bij [`Koppelvlakspecificaties/README.md`](Koppelvlakspecificaties/README.md). Dat document geeft het ketenoverzicht, de afkortingenlegenda en de leesvolgorde.

## Verhouding met de meta-repository

De kaderstelling ontstaat in [`Npuls-OKx/meta`](https://github.com/Npuls-OKx/meta), de knowledge base waar referentiekader, scenario's, het ArchiMate-model en het OEAPI consumer-profiel worden ontwikkeld. Wat daar tot een releasebaar artefact rijpt, komt hierheen. Achtergronddocumenten die niet meeverhuizen worden vanuit deze repository **gepind** aangehaald op een meta-commit, zodat een gepubliceerde specificatie niet met de bron meebeweegt.

## Bijdragen

Iedereen mag issues en pull requests indienen; alleen het verantwoordelijke OKx-team merget. Werk gaat via een feature branch naar `dev`; van `dev` naar een release branch, waar een releasepakket een versielabel krijgt.
