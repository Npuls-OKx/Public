# Leeruitkomsten hangen aan het werkproces en aggregeren naar de kerntaak, niet aan het dossier

Datum: 2026-05-01

Status: actief

## Context

In het [overleg over informatiestromen en de hoofdplaat van 1 mei 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260501_nde_nvd_informatie_stromen_hoofdplaat/summary.md) is vastgesteld dat op het niveau van kwalificatie en dossier geen directe leeruitkomsten worden gemodelleerd, zoals in sommige MORA-voorstellen wel gebeurt. Op het niveau van de kerntaak zijn leeruitkomsten een aggregatie van de leeruitkomsten die op het niveau van het werkproces zijn gedefinieerd. Op het niveau van de les gaat het om lesdoelen of beoogde resultaten. Dat corrigeert een onderwijskundige oversimplificatie: "alles is een beloofde leeruitkomst op het niveau van het dossier".

## Overwogen opties

- **Alles is een beloofde leeruitkomst op het niveau van het dossier.** Eenvoudig te tekenen in één blok, maar in strijd met de onderwijskundige praktijk en de terminologie van de sectorstandaarden.
- **Leeruitkomsten op het werkproces, geaggregeerd naar de kerntaak (gekozen).**

## Besluit

Leeruitkomsten worden niet primair op het niveau van dossier of kwalificatie geplaatst. De aggregatie loopt van werkproces naar kerntaak. Op het niveau van de les gelden lesdoelen of beoogde uitkomsten, met een eigen betekenis.

Daarbij gelden deze cardinaliteiten:

- Een kerntaak heeft één of meer werkprocessen.
- Een werkproces heeft één of meer leeruitkomsten (summatief).
- Een leeruitkomst hoort bij nul of meer onderwijseenheden, leeronderdelen of toetsonderdelen: dezelfde leeruitkomst kan over meerdere onderdelen verdeeld zijn, en een onderdeel kan meerdere leeruitkomsten dekken.
- Een leeruitkomst heeft nul of meer lesuitkomsten (formatief), in een DAG- of boomstructuur.

## Impact

- Dit besluit staat op gespannen voet met [ADR 0045](0045-korrelgrootte-van-leeruitkomsten.md): dat noemt voor nu de eenheden uit het SBB-kwalificatiekader als leeruitkomsten, inclusief het kwalificatiedossier. Welke van de twee geldt, is nog niet besloten.
- In het ArchiMate-model in de meta-repository weerspiegelen de views rond het informatiemodel de aggregatie van leeruitkomsten van werkproces naar kerntaak.
