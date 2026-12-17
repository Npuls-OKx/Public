# Het studentkeuzesysteem (SKS) is een zelfstandige referentiecomponent

Datum: 2026-03-27

Status: actief

## Context

De hoofdplaat van OKx en de interpretatietabel in het [projectoverzicht](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/doc/OKx_Projectoverzicht.md) behandelen "Student Kiest" (nog niet in MORA) als eigen referentiecomponent, met stromen naar onder meer de onderwijscatalogus, het studentvolgsysteem (SVS), het KRS en de student.

In het [kernteamoverleg ter voorbereiding van de leverancierssessie van 27 maart 2026](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260327_OKx_kernteam_inhoud_voorbereidingleveranciersessie/summary.md) is vastgehouden dat OKx formeel richting geeft aan een SKS, met een SVS dat daaraan gekoppeld wordt. De belangrijkste conclusie in dat overleg ([transcript](https://github.com/Npuls-OKx/meta/blob/d47bb0c74ec899a4384d06331692f74b9bd1db58/architecture/meetings/20260327_OKx_kernteam_inhoud_voorbereidingleveranciersessie/transcript.md)): "student kiest" moet een losse referentiecomponent worden, zodat de koppelinteractie explicieter wordt dan wanneer de keuze verspreid of verborgen zit in andere bouwstenen, zoals een portaal, alleen de catalogus of het leermanagementsysteem. OKx hoeft het SKS niet volledig uit te schrijven, maar levert wel genoeg informatie voor een MVP voor leveranciers: het fundament en de minimale informatie, "een snelweg zonder volledige routebeschrijving".

Zonder deze keuze implementeren leveranciers en instellingen de keuze in willekeurige producten, zonder gedeelde componentgrens. De ketenstromen rond catalogus, wallet en intake, inschrijving en voortgang zijn dan niet interoperabel.

## Overwogen opties

- **Geen aparte component: keuze alleen als gebruikersinterface boven de catalogus.** Een eenvoudigere tekening, maar geen gedeelde betekenis voor het articuleren van keuzes en de meta-informatie daarover, en haaks op de conclusie dat het een losse referentiecomponent moet worden.
- **SKS samenvoegen met het SVS.** In sommige instellingen denkbaar als één product, maar de verschillende verantwoordelijkheden (kiezen tegenover volgen en voortgang) vervagen, in strijd met de uitgesproken koppeling tussen twee onderdelen.
- **SKS alleen als proces in MORA, zonder eigen systeemcomponent.** Sluit aan op de procesarchitectuur, maar is onvoldoende voor de API- en data-afspraken in OKx-koppelvlakken.
- **SKS als eigen referentiecomponent met expliciete koppelvlakken (gekozen).** Herleidbare stromen, een MVP-fundament voor leveranciers en consistent met de hoofdplaat. Daar staat tegenover dat er meer koppelvlakken te beschrijven zijn, en dat het ontbreken in MORA een signalering blijft tot de sector het borgt.

## Besluit

Het SKS is in de OKx-architectuur (hoofdplaat, ArchiMate-model, koppelvlakbeschrijvingen) een zelfstandige referentiecomponent: de plek waar de keuze van de student (articuleren, selecteren, en de meta-informatie over gevraagd en aangeboden aanbod) als zichtbare bouwsteen in de keten wordt gemodelleerd. Het wordt niet stilzwijgend samengevoegd met de onderwijscatalogus, het leermanagementsysteem, een studieportaal of het SVS. De koppelingen met het SVS en met andere buren, zoals catalogus, KRS en wallet of intake, blijven bewuste relaties tussen afzonderlijke componenten.

Dit besluit legt de architectuurgrens vast. De volledige functionele en technische specificatie van het SKS valt buiten de verantwoordelijkheid van OKx; de minimale informatie, de interfaces en de aanhaakpunten in de keten werkt OKx wel uit, zodat leveranciers een MVP kunnen invullen.

## Impact

- Leveranciers weten dat keuze een eigen integratiepunt is; instellingen kunnen eisen stellen aan de grenzen tussen het SKS en de systemen eromheen.
- Stromen met "Student Kiest" in de interpretatietabel, onder meer naar SVS, KRS en student en in interactie met catalogus en aanbod, worden onder het SKS gemodelleerd waar dat inhoudelijk klopt.
- Overlap met bestaande portalen blijft een risico. Daartegen helpt het onderscheid tussen de rol van de referentiecomponent (wat over de keten moet) en de implementatie: één product mag delen combineren, mits de interfaces kloppen; zie [ADR 0030](0030-rollen-gescheiden-in-interfaces-ook-in-een-product.md).
- Wijzigingen aan de hoofdplaat die Student Kiest raken, worden getoetst aan deze afbakening.
- In het ArchiMate-model in de meta-repository is het SKS een onderscheiden applicatie- of systeemelement waar de keuze van de student centraal staat, gescheiden van onderwijscatalogus, SVS, leermanagementsysteem en KRS, tenzij een later besluit een herindeling met migratiepad vastlegt. Stromen uit het projectoverzicht met Student Kiest als bron of doel zijn terug te vinden als relaties van en naar het SKS-element. Berichtdefinities en OEAPI-consumerprofielen volgen uit de technische uitwerking binnen deze grens.
