# De student kiest op het niveau van de leeractiviteit

Datum: 2026-04-13

Status: actief

## Context

[ADR 0007](0007-student-keuze-criteria-als-query-parameters-onderwijs-aanbod.md) beschrijft de queryparameters waarmee een student aanbod filtert. Onduidelijk was op welk niveau de student binnen een instelling concreet kiest.

In het [kernteamoverleg over StudentKiest van 13 april 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260413_okx_kernteam_inhoud_uitwerken_studentkiest/summary.md) concludeerde het kernteam dat de leeractiviteit het juiste keuzeniveau is. Een leeractiviteit is een verzameling leeropdrachten met de bijbehorende lesuitkomsten: grof genoeg voor een keuze van de student, fijn genoeg om te personaliseren. Diepere niveaus, zoals een individuele leeropdracht of de lesvorm per les, zijn te fijnmazig voor de voorkant en horen bij het leermanagementsysteem.

## Overwogen opties

- **Kiezen op het niveau van de leertaak, per opleidingsonderdeel.** Een eenvoudiger gebruikersinterface met minder keuzes, maar te grof om te personaliseren: de student kan binnen een opleidingsonderdeel niet differentiëren.
- **Kiezen op het niveau van de lesopdracht.** Maximaal flexibel, maar te fijnmazig: onbeheersbaar voor de student, zeker op mbo-niveau 1 tot en met 3, en te complex voor catalogus en planning.
- **Kiezen op het niveau van de leeractiviteit (gekozen).** Een balans tussen granulariteit en beheersbaarheid. Instellingen moeten afstemmen hoe ze leeractiviteiten samenstellen en publiceren.

## Besluit

In het keuzeproces kiest de student op het niveau van de leeractiviteit: een verzameling leeropdrachten met de bijbehorende lesuitkomsten. Dat is het laagste niveau waarop het studentkeuzesysteem het articuleren van een keuze ondersteunt. Fijnere differentiatie, zoals individuele lesopdrachten of differentiatie binnen een leeractiviteit, valt onder het leermanagementsysteem en de uitvoering.

## Impact

- Beheerders van catalogi publiceren aanbod op het niveau van de leeractiviteit.
- Specificaties van het studentkeuzesysteem beschrijven de keuze-interactie op dit niveau; koppelingen met het leermanagementsysteem nemen het over voor fijnere differentiatie.
- Bij nominale routes op mbo-niveau 1 tot en met 3 ligt de keuze van leeractiviteiten vaak al vast. Het systeem maakt dat zichtbaar zonder de student te overweldigen.
- Hoe leervormen in de keuze meetellen, staat in [ADR 0031](0031-leervormen-als-aanbodkenmerk.md); waar de leeractiviteit in de hiërarchie van het aanbod staat, in [ADR 0032](0032-hierarchie-programma-leertaak-leeractiviteit-lesopdracht.md).
- In het ArchiMate-model in de meta-repository tonen de MOKA-koppelvlakspecificatieviews en de procesviews van StudentKiest de leeractiviteit als keuzeniveau.
