# Een story eindigt bij de techniek: ze noemt de interactie en het systeem dat eigenaar wordt van de endpoints

Datum: 2026-08-06

Status: actief

## Context

De requirementsboom bindt business en techniek. Daarvoor moest vastliggen waar de onderste laag, de story, ophoudt: bij een functionele wens, of bij een aanwijsbaar stuk van de specificatie. De bronnen zijn het [onderzoek in de meta-repository](https://github.com/Npuls-OKx/meta/tree/fe7db93f7f4efac0618f18c2c2425ca8aba4c7ab/architecture/agent-artifacts/research) en de sparsessie van 5 augustus 2026.

## Overwogen opties

De bron legt voor dit punt geen afzonderlijke alternatieven vast.

## Besluit

Een story noemt de interactie in een koppelingspecificatie en het systeem dat eigenaar wordt van de bijbehorende set endpoints. De redenering: wie deze featureset wil ondersteunen, wordt eigenaar van deze endpoints. Hoe een leverancier dat intern oplost, valt buiten de standaard.

## Impact

- De kolom "Ingevuld door" in de [stories](../requirementsboom/stories.md) linkt naar de berichtstroom in een koppeling die de story realiseert.
- Leveranciers lezen uit de stories welke endpoints ze moeten implementeren om een featureset te ondersteunen.
