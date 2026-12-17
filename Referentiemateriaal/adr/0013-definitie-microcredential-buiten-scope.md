# OKx bepaalt niet wat een microcredential of leeruitkomst is

Datum: 2026-04-13

Status: actief

## Context

In het [kernteamoverleg over StudentKiest van 13 april 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260413_okx_kernteam_inhoud_uitwerken_studentkiest/summary.md) kwam de rol van microcredentials aan de orde: wie definieert wat een leeruitkomst of microcredential is, wie geeft die uit, en wanneer worden behaalde credentials relevant in het keuzeproces? [ADR 0004](0004-leeruitkomsten-sbu-ec-logistieke-containergrootte.md) maakt studielast tot logistieke maat, maar geen besluit sprak zich uit over de grens van OKx ten aanzien van de definitie van een microcredential.

In het overleg was er consensus: OKx hoeft niet te bepalen wat precies een leeruitkomst of microcredential is; dat is aan de sector en de instellingen. Wat OKx wel moet faciliteren, is dat credentials uitgewisseld kunnen worden.

## Overwogen opties

- **OKx definieert microcredentials volledig.** Uniformiteit in de keten, maar buiten het mandaat van OKx: sector en OCW zijn aan zet, en het risico op vertraging is groot.
- **De definitie ligt bij de sector en de instellingen (gekozen).** Een duidelijke afbakening van OKx, en flexibel voor ontwikkelingen in de sector.

## Besluit

OKx neemt geen positie in over de precieze definitie van een microcredential of leeruitkomst, bijvoorbeeld of aanwezigheid volstaat of een summatieve toets nodig is. Dat is een beslissing van de sector en de instellingen. OKx gaat uit van het bestaan van leeruitkomsten en beschrijft de interfaces waarmee ze worden uitgewisseld.

## Impact

- OKx-specificaties beschrijven interfaces voor het ophalen en controleren van credentials, maar schrijven niet voor wat een credential inhoudelijk bevat.
- Instellingen houden autonomie over de definitie van microcredentials.
- Programma's en richtlijnen van OCW, in het overleg genoemd, ontwikkelen zich los van OKx. OKx-koppelvlakken moeten meebewegen met veranderende definities.
- Wie credentials uitgeeft, staat in [ADR 0034](0034-instelling-is-issuer-van-microcredentials.md); wanneer ze worden gecontroleerd, in [ADR 0035](0035-credentialcontrole-bij-intake-uit-de-wallet.md).
- In het ArchiMate-model in de meta-repository legt OKx de inhoudelijke structuur van een credential, wat het tot credential maakt, niet vast.
