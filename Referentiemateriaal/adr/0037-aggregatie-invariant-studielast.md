# De studielast van de onderdelen telt op tot die van het geheel

Datum: 2026-04-20

Status: actief

## Context

In het [kernteamoverleg over studentkeuze, roostering, planning en proofs of concept van 17 april 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260417_okx_kernteam_inhoud_uitwerken_studentkeuze_roostering_planning_pocs/summary.md) is expliciet genoemd dat de som van de studiebelasting van de onderdelen moet optellen tot het macro-ontwerp, bijvoorbeeld een nominaal programma van 4800 SBU.

## Overwogen opties

- **Een hiërarchie zonder aggregatieregel.** Flexibel in te richten, maar macro en micro tellen dan niet vanzelf op; planners kunnen niet op de studielast vertrouwen, en afstemming achteraf wordt complex.
- **Een hiërarchie met een aggregatieregel (gekozen).** Consistentie voor planning en uitwisseling, tegen de eis van goede datakwaliteit.

## Besluit

Voor een samengesteld onderdeel is de studielast van het bovenliggende niveau consistent met de som van de studielast van de onderliggende delen, binnen afgesproken toleranties en afronding. Modellen en uitwisseling hanteren dit expliciet als regel: de som van de delen telt op tot het bovenliggende niveau.

## Impact

- `scripts/check-adr.py` toetst de regel op de voorbeeldpayloads: binnen de relatie onderdeel-van tellen de delen op tot de ouder. Varianten zijn alternatieven en tellen niet op.
- De requirementsboom vraagt dat de keten bij publicatie op deze regel valideert ([story-0001](../requirementsboom/stories.md#story-0001)).
- In het ArchiMate-model in de meta-repository wordt de aggregatie van studielast over de onderdeel-van-relaties vastgelegd.
