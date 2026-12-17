# Identificatienummers van eisen en uitvoerbare scenario's komen gefaseerd, als achtergrondmechaniek

Datum: 2026-08-06

Status: actief

## Context

Het [onderzoek in de meta-repository](https://github.com/Npuls-OKx/meta/tree/fe7db93f7f4efac0618f18c2c2425ca8aba4c7ab/architecture/agent-artifacts/research) vergeleek drie mechanismen om eisen en techniek aan elkaar te binden: het identificatienummer, het model en de test. ADR 0025 kiest de requirementsboom als getoonde koppeling. Open bleef wat er met identificatienummers en uitvoerbare scenario's gebeurt.

## Overwogen opties

- **Het identificatienummer draagt de koppeling** (Logius API Design Rules, notatie van OpenFastTrace). De sterkste herleidbaarheid per regel, maar te technisch als primaire laag, en volledige synchronisatie blijkt in de praktijk niet vol te houden.
- **De test draagt de koppeling** (Haal Centraal). De sterkste borging dat een eis blijft werken, maar het toont de businesslaag niet als leesbare ingang en vraagt een implementatie om tegen te draaien.
- **Beide als achtergrondmechaniek, gefaseerd ingevoerd (gekozen).**

## Besluit

Identificatienummers van eisen en uitvoerbare scenario's zijn achtergrondmechaniek, niet de getoonde koppeling. Ze worden gefaseerd ingevoerd zodra de requirementsboom zich heeft bewezen, te beginnen met een proef op één koppelingspecificatie.

## Impact

- Een conventie voor identificatienummers van eisen is in de meta-repository geparkeerd als achtergrondmechaniek, tot de proef start.
