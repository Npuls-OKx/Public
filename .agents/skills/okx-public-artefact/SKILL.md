---
name: okx-public-artefact
description: Gebruik deze skill bij het schrijven, wijzigen of reviewen van een document in de OKx Public-repository. Bevat de conventies voor gereleasde artefacten (geen issueverwijzingen, zelfdragende inleiding, gepinde verwijzingen naar meta) en de valkuilen die daarbij horen. Trigger op koppeling, koppelvlakdienst, kaderscenario, ankertabel, referentiemateriaal, of overhevelen uit meta.
---

# Een artefact in OKx Public

Dit repository draagt **releaseartefacten**. Het verschil met een kennisbasis bepaalt alles: de lezer is een architect of ontwikkelaar bij een instelling of leverancier, die het document jaren later kan opslaan en er een implementatie op baseert. Hij heeft geen toegang tot issues, pull requests of de werksessie waar iets uit voortkwam.

## De vier conventies

**Geen issueverwijzingen.** Geen `#123`, geen `Relateert aan: #12`, geen `See also #TBD`. Wat zo'n verwijzing impliciet droeg is de *aanleiding*; die schrijf je uit. Issueverwijzingen in commit messages en pull requests zijn juist wél gewenst: die horen bij het werkproces.

**De inleiding is zelfdragend.** Aanleiding, context, doel en scope. De scope sluit af met wat er buiten valt, zodat een lezer niet hoeft te raden of iets vergeten of bewust weggelaten is.

**Geen metadatakop.** Geen status, datum of auteur bovenaan; die komen uit de git-historie. Uitzondering: overgenomen bronmateriaal in `Referentiemateriaal/` behoudt de vorm van de bron, Een ADR draagt een datum en een status: `actief`, of `vervallen — <reden>`, bijvoorbeeld welk besluit het vervangt. Een ADR legt één besluit vast, met de delen Context, Overwogen opties, Besluit en Impact; zie de [template](../../../Referentiemateriaal/adr/template.md).

**Verwijzingen naar meta zijn gepind** op een commit-SHA, nooit op een branch. Een gereleased document mag niet meebewegen met zijn onderbouwing.

## Valkuilen

Deze zijn allemaal een keer misgegaan.

**Een link die buiten de repository wijst, lijkt lokaal goed.** `../../README.md` vanuit een submap kan toevallig resolveren naar een bestand in een naburige map op je schijf, terwijl hij op GitHub altijd stuk is. `check-links.py` vangt dit als `ONTSNAPT`.

**Anchors met een em-streep krijgen een dubbele koppelstreep.** GitHub vervangt *elke* spatie afzonderlijk, dus `### AP05 — Naam` wordt `#ap05--naam`. Wie `\s+` gebruikt in plaats van `\s` concludeert ten onrechte dat de link stuk is.

**`main` en `dev` van meta zijn uiteengelopen.** Ze dragen verschillende inhoud en zelfs verschillende ADR's onder hetzelfde nummer. Ga nooit uit van "main is de stabiele lijn"; controleer per pad waar het staat en of het op de gekozen commit bestaat.

**GitHub volgt symlinks niet in blob-URL's.** Een link door een symlink werkt lokaal wel en in de webweergave niet. In meta is `.cursor/skills` op sommige commits een gewone map en op andere een symlink naar `.agents/skills`; controleer dat per commit met `git ls-tree <sha> -- <pad>` (mode `120000` is een symlink) en pin dan op het echte pad. Binnen dit repository geldt hetzelfde: verwijs naar `.agents/skills/...`, niet naar de shims `.claude/skills/` of `.cursor/skills/`.

**Een regel met een issueverwijzing draagt vaak meer.** Sta er ook "Terminologie: ADR 0021" of "Waarden in het voorbeeld zijn indicatief" op, dan verdwijnt die zin mee als je de hele regel schrapt. Zet hem terug op de plek waar hij hoort.

**Een document kan zichzelf verbergen.** Een niet-gesloten `<!--` loopt door tot de eerstvolgende `-->`, ook door code fences heen. In het consumer-profiel van meta verbergt dat 2.244 regels. Controleer de balans als je een extract uit een groter document neemt.

## De taal van het domein

Gebruik de begrippen uit de [begrippenlijst](../../../Informatie-en-gegevensmodellen/begrippen.md) en de zeven begrippenfamilies van het [informatiemodel](../../../Informatie-en-gegevensmodellen/informatiemodel.md#begrippenfamilies), niet eigen termen: kwalificatiekader, onderwijskundig kader instelling, onderwijsspecificatie, onderwijsaanbod, onderwijsverbintenis, onderwijsresultaat, resultaatstructuur. De [ankertabel](../../../Referentiemateriaal/kaderscenario's/leerroute-1-regulier.md#betrokken-informatie-bij-proces) in het kaderscenario is de voorloper daarvan. De leeruitkomst is de sleutel die de kolommen doorkruist: specificaties en de resultaatstructuur verwijzen ernaar; resultaten ontstaan op de verbintenis en vormen via de resultaatstructuur het bewijs voor een leeruitkomst. Een objecttype dat op de plaat staat schrijf je zoals de begrippenlijst het schrijft, voluit en tussen backquotes.

Een **koppeling** is één of meer endpoint-interacties met één doel, tussen één aanbieder en zijn afnemers, afgeleid van een applicatiedienst uit de domeinarchitectuur. Een **koppelvlak** is de verzameling koppelingen die één component raken ([U2](../../../Algemeen/uitgangspunten.md#u2-koppeling-versus-koppelvlak)). Componenten benoem je als referentiecomponent, niet als product: OKx beschrijft wat een component doet en hoe het zich in de keten gedraagt, niet welke leverancier het invult.

## Voor je iets voorstelt

```bash
python3 scripts/check-links.py <pad>
python3 scripts/check-conventies.py <pad>
python3 scripts/json-tree.py --check <document>.md
python3 scripts/check-adr.py              # hele repository, tegen de architectuurbesluiten
```

Wat een script niet vangt: of de aanleiding echt een aanleiding is, of een diagram iets toevoegt boven de tekst, en of de scope werkelijk afsluit. Loop dat met de hand na, of gebruik `/controleer-document`.
