# De leeruitkomst is de verbindende sleutel

Datum: 2026-08-07

Status: actief

## Context

Binnen de koppeling van onderwijscatalogus naar planning en roostering heetten leeruitkomst-ids "opaque sleutels" ([ADR 0023](0023-leeruitkomsten-als-opaque-sleutels-in-koppeling-oc-p-en-r.md)). De werking klopt, maar de naam is voor functionele en businesslezers onbegrijpelijk jargon, en hij onderschat de rol van het begrip. De leeruitkomst is de sleutel die specificaties, keuzeregels, aanbod, voortgang, resultaten en waardepapieren aan elkaar knoopt ([ADR 0022](0022-resultaatbegrippen-conform-rosa-koi.md)). Dat een afnemer de inhoud van de leeruitkomst niet hoeft te kennen om ermee te werken, is een technische eigenschap: een toelichting, geen naam.

## Overwogen opties

- **"Opaque sleutel" behouden.** Afgewezen: technisch jargon dat de functionele lezer buitensluit en de verbindende rol van de leeruitkomst wegdrukt.
- **"Betekenisloze sleutel" of "pseudoniem".** Afgewezen: benoemt alleen de technische eigenschap. Voor de keten is de leeruitkomst juist betekenisvol; alleen de afnemer van deze ene koppeling hoeft de inhoud niet te kennen.
- **"De leeruitkomst als verbindende sleutel" (gekozen).**

## Besluit

De term is voortaan **de leeruitkomst als verbindende sleutel**: de leeruitkomst verbindt specificatie, keuzeregel, aanbod, voortgang, resultaat en waardepapier, en systemen wisselen leeruitkomst-ids en de status behaald uit. De werking verandert niet. Binnen de koppeling van onderwijscatalogus naar planning en roostering komen leeruitkomst-ids alleen voor in regelsetvoorwaarden (`voorwaardeVooraf`) voor volgordebepaling en planvalidatie, en de lijst `leeruitkomsten` gaat er niet mee. Een afnemer gebruikt de sleutel zonder de inhoud te hoeven kennen. "Opaque sleutel" verdwijnt uit de actuele documenten.

Dit besluit vervangt [ADR 0023](0023-leeruitkomsten-als-opaque-sleutels-in-koppeling-oc-p-en-r.md).

## Impact

- De koppeling van onderwijscatalogus naar planning en roostering, de payload voor de onderwijsspecificatie en het overzicht van de koppelvlakspecificaties gebruiken de nieuwe term en verwijzen naar dit besluit. `scripts/check-adr.py` toetst dat "opaque sleutel" niet meer voorkomt.
- In de meta-repository volgen de requirementsboom, in de feature over leeruitkomst-ids in keuzeregels, en het begrippenkader.
- Conformancetests en de werking van de koppeling veranderen niet.
