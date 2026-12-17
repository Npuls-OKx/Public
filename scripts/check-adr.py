#!/usr/bin/env python3
"""Toetst de repository aan de architectuurbesluiten in Referentiemateriaal/adr/.

Een besluit draagt een status: actief of vervallen. Een actief besluit geldt; een
pull request die er ongemerkt tegenin gaat, holt het uit. Dit script legt daarom
per actief besluit vast wat een script aan de gevolgen ervan kan nagaan, en
draait dat op elke pull request. Een vervallen besluit geldt niet meer; het
blijft staan als geschiedenis en wordt niet getoetst.

Elk actief besluit staat in het register onderaan, op een van drie manieren:

- **regels**: controles op wat het besluit in deze repository vastlegt (termen,
  schemavelden, structuur). Een overtreding geeft exitcode 1.
- **niet toetsbaar**: het besluit legt niets vast dat een script hier kan
  nagaan, bijvoorbeeld een werkafspraak of een scopekeuze. De reden staat erbij.
- **open**: het besluit is toetsbaar, maar de repository volgt het nog niet, of
  de vorm waarin het moet landen is nog niet gekozen. Het script noemt het bij
  elke run, zonder te falen, tot er een besluit over is genomen.

Daarnaast vier regels over de besluiten zelf:

1. Elk actief besluit staat in het register, en het register noemt geen
   vervallen of onbekend besluit. Een nieuw besluit vraagt dus altijd een
   keuze: regels, niet toetsbaar of open.
2. De tabellen in adr/README.md noemen precies de besluiten die er zijn: de
   actieve in de eerste tabel, de vervallen onder "Vervallen besluiten", elk
   met de datum die het besluit zelf draagt.
3. Een vermelding "ADR NNNN" verwijst naar een besluit dat er is.
4. Elk besluit volgt de opbouw van de template: één titel, een datum die
   bestaat, een status (actief, of vervallen met een reden) en de delen
   Context, Overwogen opties, Besluit en Impact, in die volgorde, niet leeg en
   zonder andere delen ernaast. Een subkop '### ' binnen een deel mag.

Gebruik:
    python3 scripts/check-adr.py              # toetsen; exitcode 1 bij een overtreding
    python3 scripts/check-adr.py --overzicht  # per besluit wat er wordt getoetst
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Callable

ADR_MAP = Path("Referentiemateriaal/adr")
ADR_BESTAND = re.compile(r"^(\d{4})-.+\.md$")
ADR_VERMELDING = re.compile(r"\bADR[ -](\d{4})\b")
OVERSLAAN = {".git", "node_modules", "dist", "__pycache__", ".likec4"}
# Waar een vermelding of term in kan staan: documenten, schema's en het model.
TEKSTBESTANDEN = ("*.md", "*.json", "*.c4", "*.mdc")
# De opbouw uit de template, in deze volgorde. Een kop draagt geen toevoeging
# zoals "(concept)": de status staat in de statusregel.
VERPLICHTE_KOPPEN = ("Context", "Overwogen opties", "Besluit", "Impact")
DATUMREGEL = re.compile(r"^Datum: (\d{4}-\d{2}-\d{2})\s*$", re.M)
STATUSREGEL = re.compile(r"^Status:(.*)$", re.M)
# Actief, of vervallen met een reden na een gedachtestreepje.
GELDIGE_STATUS = re.compile(r"^\s*(actief|vervallen\s+—\s+\S.*)\s*$")
VERVALLEN_KOP = re.compile(r"^##\s+Vervallen besluiten\s*$", re.M)

Regel = Callable[[Path], "list[str]"]


@dataclass
class Registratie:
    regels: list[tuple[str, Regel]] = field(default_factory=list)
    niet_toetsbaar: str | None = None
    open: str | None = None


# --- hulpfuncties -----------------------------------------------------------


def tekstbestanden(root: Path):
    for patroon in TEKSTBESTANDEN:
        for pad in root.rglob(patroon):
            if OVERSLAAN & set(pad.relative_to(root).parts) or pad.is_symlink():
                continue
            yield pad


def adr_bestanden(root: Path) -> dict[str, Path]:
    map_ = root / ADR_MAP
    if not map_.is_dir():
        return {}
    return {
        m.group(1): pad
        for pad in sorted(map_.iterdir())
        if (m := ADR_BESTAND.match(pad.name))
    }


def status(pad: Path) -> str | None:
    """'actief', 'vervallen', of None als de statusregel ontbreekt of ongeldig is."""
    treffer = STATUSREGEL.search(pad.read_text(encoding="utf-8"))
    if not treffer or not GELDIGE_STATUS.match(treffer.group(1)):
        return None
    return treffer.group(1).split()[0]


def vervallen_besluiten(root: Path) -> set[str]:
    return {nr for nr, pad in adr_bestanden(root).items() if status(pad) == "vervallen"}


def is_vervallen_besluit(root: Path, pad: Path) -> bool:
    """Een vervallen besluit is geschiedenis: oude termen en nummers mogen erin blijven staan."""
    if pad.parent != root / ADR_MAP or not ADR_BESTAND.match(pad.name):
        return False
    return status(pad) == "vervallen"


def lees_json(root: Path, pad: str):
    return json.loads((root / pad).read_text(encoding="utf-8"))


def term_ontbreekt(term: re.Pattern, behalve: set[str]) -> Regel:
    """Een term die volgens het besluit vervalt, staat nergens meer, behalve in `behalve`."""

    def regel(root: Path) -> list[str]:
        meldingen = []
        for pad in tekstbestanden(root):
            hier = pad.relative_to(root).as_posix()
            if hier in behalve or is_vervallen_besluit(root, pad):
                continue
            for nr, lijn in enumerate(pad.read_text(encoding="utf-8").splitlines(), 1):
                if treffer := term.search(lijn):
                    meldingen.append(f"{hier}:{nr}  \"{treffer.group(0)}\"")
        return meldingen

    return regel


def json_blokken(tekst: str):
    for blok in re.findall(r"```json\n(.*?)```", tekst, re.S):
        try:
            yield json.loads(blok)
        except json.JSONDecodeError:
            continue  # een onvolledig fragment ter illustratie; json-tree.py bewaakt de payloads


# --- regels per besluit -------------------------------------------------------


def studielast_in_sbu_of_ec(root: Path) -> list[str]:
    """0004: studielast in SBU (mbo) of EC (hbo) is een verplicht attribuut."""
    meldingen = []
    volume = lees_json(root, "Informatie-en-gegevensmodellen/schemas/volume.json")
    eenheden = set(volume.get("properties", {}).get("unit", {}).get("enum", []))
    if not {"SBU", "EC"} <= eenheden:
        meldingen.append(f"schemas/volume.json  eenheid kent {sorted(eenheden)}, niet SBU en EC")

    for pad in sorted((root / "Informatie-en-gegevensmodellen/schemas").glob("*.json")):
        def loop(knoop, plek):
            if isinstance(knoop, dict):
                for sleutel, waarde in knoop.items():
                    if sleutel == "studyLoad" and isinstance(waarde, dict) and waarde.get("$ref") != "./volume.json":
                        meldingen.append(f"schemas/{pad.name}  {plek}/studyLoad verwijst niet naar volume.json")
                    loop(waarde, f"{plek}/{sleutel}")
            elif isinstance(knoop, list):
                for i, waarde in enumerate(knoop):
                    loop(waarde, f"{plek}/{i}")

        loop(json.loads(pad.read_text(encoding="utf-8")), "")

    spec = lees_json(root, "Informatie-en-gegevensmodellen/schemas/education-specification.json")
    verplicht = spec["properties"]["educationSpecifications"]["items"].get("required", [])
    if "studyLoad" not in verplicht:
        meldingen.append("schemas/education-specification.json  studyLoad is niet verplicht")
    return meldingen


def sks_en_sis_gescheiden(root: Path) -> list[str]:
    """0005 en 0014: het SKS is een eigen referentiecomponent, los van het SIS."""
    meldingen = []
    model = (root / "Algemeen/src/likec4-model/componenten.c4").read_text(encoding="utf-8")
    for naam, pagina in (("sks", "studentkeuzesysteem.md"), ("sis", "studentinformatiesysteem.md")):
        if not re.search(rf"^\s*{naam}\s*=\s*systeem\b", model, re.M):
            meldingen.append(f"componenten.c4  geen eigen systeem '{naam}'")
        if not (root / "Algemeen/Applicatiecomponenten" / pagina).is_file():
            meldingen.append(f"Algemeen/Applicatiecomponenten/{pagina} ontbreekt")
    return meldingen


def aggregatie_invariant(root: Path) -> list[str]:
    """0037: de studielast van de onderdelen telt op tot die van de ouder.

    Alleen binnen onderdeel-van; varianten zijn alternatieven en tellen niet op.
    Welke relatie geldt staat in het manifest van de ouder (regels.md).
    """
    meldingen = []
    item = lees_json(root, "Informatie-en-gegevensmodellen/schemas/manifest-item.json")
    relaties = set(item.get("properties", {}).get("relation", {}).get("enum", []))
    if not {"onderdeel", "variant"} <= relaties:
        meldingen.append(f"schemas/manifest-item.json  relatie kent {sorted(relaties)}, niet onderdeel en variant")

    tekst = (root / "Informatie-en-gegevensmodellen/voorbeeldpayloads.md").read_text(encoding="utf-8")
    for payload in json_blokken(tekst):
        specs = payload.get("onderwijsspecificaties") if isinstance(payload, dict) else None
        if not specs:
            continue
        per_id = {s.get("id"): s for s in specs}
        for ouder in specs:
            delen = [m for m in ouder.get("manifest", []) if m.get("relatie") == "onderdeel"]
            # Een resultaateenheid of examenplan draagt geen studielast; daar
            # geldt de invariant niet.
            if not delen or "studielast" not in ouder:
                continue
            last = ouder["studielast"]
            som, eenheden = 0, {last.get("eenheid")}
            for deel in delen:
                kind = per_id.get(deel.get("specificatieId"))
                if kind is None:
                    meldingen.append(f"voorbeeldpayloads.md  {ouder.get('naam')}: onderdeel {deel.get('specificatieId')} ontbreekt")
                    continue
                if "studielast" not in kind:
                    meldingen.append(f"voorbeeldpayloads.md  {ouder.get('naam')}: onderdeel '{kind.get('naam')}' draagt geen studielast")
                    continue
                som += kind["studielast"].get("waarde", 0)
                eenheden.add(kind["studielast"].get("eenheid"))
            if len(eenheden) > 1:
                meldingen.append(f"voorbeeldpayloads.md  {ouder.get('naam')}: eenheden lopen door elkaar {sorted(map(str, eenheden))}")
            elif som != last.get("waarde"):
                meldingen.append(f"voorbeeldpayloads.md  {ouder.get('naam')}: onderdelen tellen op tot {som}, de ouder draagt {last.get('waarde')}")
    return meldingen


def koppelingpagina_heet_geen_koppelvlak(root: Path) -> list[str]:
    """0021: een pagina over één koppeling is een koppelingspecificatie."""
    meldingen = []
    for pad in sorted(root.glob("Koppelvlakspecificaties/*/Koppelingen/*.md")):
        hier = pad.relative_to(root).as_posix()
        titel = next((l for l in pad.read_text(encoding="utf-8").splitlines() if l.startswith("# ")), "")
        if "koppelvlak" in pad.stem.lower() or "koppelvlak" in titel.lower():
            meldingen.append(f"{hier}  beschrijft één koppeling maar heet koppelvlak")
    return meldingen


def verbintenis_bij_aanbod(root: Path) -> list[str]:
    """0043: een verbintenis gaat over deelname aan aanbod, niet over een specificatie."""
    meldingen = []
    model = lees_json(root, "Informatie-en-gegevensmodellen/informatiemodel.json")
    namen = {o["naam"] for o in model["objecttypen"]}
    buren: dict[str, set[str]] = {}
    for r in model["relaties"]:
        buren.setdefault(r["van"], set()).add(r["naar"])
        buren.setdefault(r["naar"], set()).add(r["van"])
    for naam in sorted(n for n in namen if n.lower().endswith(" verbintenis")):
        aanbod = naam[: -len(" verbintenis")]
        if aanbod not in buren.get(naam, set()):
            meldingen.append(f"informatiemodel.json  '{naam}' hangt niet aan het aanbod '{aanbod}'")
        elif not re.search(r"aanbod|gelegenheid", aanbod, re.I):
            meldingen.append(f"informatiemodel.json  '{naam}' hangt aan '{aanbod}', dat geen aanbod is")
        for buur in sorted(buren.get(naam, set())):
            if "specificatie" in buur.lower():
                meldingen.append(f"informatiemodel.json  '{naam}' hangt aan de specificatie '{buur}'")
    return meldingen


PRINCIPES = "Referentiemateriaal/principes/principes.md"
AP_VERMELDING = re.compile(r"\b(?:OKx-)?AP(\d{2})\b")


def principes_genummerd(root: Path) -> list[str]:
    """0027: de reeks loopt van OKx-AP01 tot en met AP14, de laatste uit dit besluit."""
    tekst = (root / PRINCIPES).read_text(encoding="utf-8")
    nummers = sorted({int(n) for n in re.findall(r"^#{2,4}\s+OKx-AP(\d{2})\b", tekst, re.M)})
    verwacht = list(range(1, 15))
    if nummers != verwacht:
        return [f"{PRINCIPES}  principes {nummers}, verwacht OKx-AP01 tot en met OKx-AP14 zonder gaten"]
    return []


def ap_vermeldingen_bestaan(root: Path) -> list[str]:
    """0027: een AP-nummer verwijst naar een principe in de huidige reeks.

    Vervallen besluiten, zoals ADR 0024 over de oude nummering, vallen erbuiten.
    """
    tekst = (root / PRINCIPES).read_text(encoding="utf-8")
    bestaand = {int(n) for n in re.findall(r"^#{2,4}\s+OKx-AP(\d{2})\b", tekst, re.M)}
    meldingen = []
    for pad in tekstbestanden(root):
        hier = pad.relative_to(root).as_posix()
        if is_vervallen_besluit(root, pad):
            continue
        for nr, lijn in enumerate(pad.read_text(encoding="utf-8").splitlines(), 1):
            for treffer in AP_VERMELDING.finditer(lijn):
                if int(treffer.group(1)) not in bestaand:
                    meldingen.append(f"{hier}:{nr}  {treffer.group(0)} bestaat niet in {PRINCIPES}")
    return meldingen


REQUIREMENTSBOOM = "Referentiemateriaal/requirementsboom"


def requirementsboom_gelaagd_met_bron(root: Path) -> list[str]:
    """0025: één document per laag plus een index, elke rij met een bron."""
    meldingen = []
    for naam in ("README.md", "opdracht.md", "epics.md", "features.md", "stories.md"):
        if not (root / REQUIREMENTSBOOM / naam).is_file():
            meldingen.append(f"{REQUIREMENTSBOOM}/{naam} ontbreekt")
    for naam in ("epics.md", "features.md", "stories.md"):
        pad = root / REQUIREMENTSBOOM / naam
        if not pad.is_file():
            continue
        lijnen = pad.read_text(encoding="utf-8").splitlines()
        tabellen = 0
        for i, lijn in enumerate(lijnen):
            if not (lijn.startswith("|") and i + 1 < len(lijnen) and re.match(r"^\|[\s:|-]+\|$", lijnen[i + 1])):
                continue
            kop = [c.strip() for c in lijn.strip().strip("|").split("|")]
            if kop[0] != "Id":
                continue
            tabellen += 1
            if "Bron" not in kop:
                meldingen.append(f"{REQUIREMENTSBOOM}/{naam}:{i + 1}  tabel zonder kolom Bron")
                continue
            plek = kop.index("Bron")
            for j in range(i + 2, len(lijnen)):
                if not lijnen[j].startswith("|"):
                    break
                cellen = [c.strip() for c in lijnen[j].strip().strip("|").split("|")]
                if len(cellen) <= plek or not cellen[plek]:
                    meldingen.append(f"{REQUIREMENTSBOOM}/{naam}:{j + 1}  rij zonder bron")
        if not tabellen:
            meldingen.append(f"{REQUIREMENTSBOOM}/{naam}  geen tabel met een kolom Id")
    return meldingen


def navigatiecontrole_in_ci(root: Path) -> list[str]:
    """0025, impact: de navigatiecontrole bewaakt de boom in de CI."""
    script = "scripts/validate-requirementsboom-navigatie.py"
    workflow = root / ".github/workflows/validatie.yml"
    if not (root / script).is_file():
        return [f"{script} ontbreekt"]
    if not workflow.is_file() or script not in workflow.read_text(encoding="utf-8"):
        return [f".github/workflows/validatie.yml  draait {script} niet"]
    return []


# --- register -----------------------------------------------------------------
#
# Elk actief besluit staat hier. Wie een besluit toevoegt, kiest: regels, niet
# toetsbaar (met de reden) of open (met wat er nog te kiezen is). Wie een besluit
# laat vervallen, haalt het hier weg; een vervallen besluit wordt niet getoetst.

# --- maker en beheerder (0048 tot en met 0061) ---------------------------------

EIGENAARSCHAP = "Informatie-en-gegevensmodellen/eigenaarschap.json"
INFORMATIEMODEL = "Informatie-en-gegevensmodellen/informatiemodel.json"
ROLVELDEN = {"maker", "beheerder", "besluit"}


def objecttypen_per_familie(root: Path) -> dict[str, str | None]:
    return {o["naam"]: o.get("kolom") for o in lees_json(root, INFORMATIEMODEL)["objecttypen"]}


def rollen_geldig(root: Path) -> list[str]:
    """0048: elk objecttype draagt alleen maker en beheerder, met een bekende component."""
    tabel = lees_json(root, EIGENAARSCHAP)
    bekend = set(tabel.get("componenten", {}))
    meldingen = []
    for naam, regel in sorted(tabel.get("objecttypen", {}).items()):
        if extra := set(regel) - ROLVELDEN:
            meldingen.append(f"eigenaarschap.json  '{naam}' draagt het onbekende veld {sorted(extra)}")
        if not regel.get("beheerder"):
            meldingen.append(f"eigenaarschap.json  '{naam}' heeft geen beheerder")
        for rol in ("maker", "beheerder"):
            if regel.get(rol) and regel[rol] not in bekend:
                meldingen.append(f"eigenaarschap.json  '{naam}' heeft de onbekende {rol} {regel[rol]}")
    return meldingen


def rol_is(namen: tuple[str, ...], maker: str | None = None, beheerder: str | None = None) -> Regel:
    """Elk genoemd objecttype bestaat in het informatiemodel en heeft deze maker en beheerder."""

    def regel(root: Path) -> list[str]:
        bekend = objecttypen_per_familie(root)
        tabel = lees_json(root, EIGENAARSCHAP)["objecttypen"]
        meldingen = []
        for naam in namen:
            if naam not in bekend:
                meldingen.append(f"informatiemodel.json  '{naam}' bestaat niet")
            for rol, verwacht in (("maker", maker), ("beheerder", beheerder)):
                feitelijk = tabel.get(naam, {}).get(rol)
                if verwacht and feitelijk != verwacht:
                    meldingen.append(f"eigenaarschap.json  '{naam}' heeft {rol} {feitelijk}, verwacht {verwacht}")
        return meldingen

    return regel


def niet_in_familie(component: str, families: set[str], besluit: str, besluiten: frozenset[str] = frozenset()) -> Regel:
    """Een component is maker noch beheerder van een objecttype uit deze families of uit deze besluiten."""

    def regel(root: Path) -> list[str]:
        familie = objecttypen_per_familie(root)
        tabel = lees_json(root, EIGENAARSCHAP)["objecttypen"]
        return [
            f"eigenaarschap.json  {component} is {rol} van '{naam}' ({besluit})"
            for naam, r in sorted(tabel.items())
            if familie.get(naam) in families or r.get("besluit") in besluiten
            for rol in ("maker", "beheerder") if r.get(rol) == component
        ]

    return regel


# Aanwezigheid valt buiten scope; een beoordeling beheert de component die beoordeelt (0061).
BUITEN_SVS = {"Aanwezigheid", "Formatieve beoordeling", "Summatieve beoordeling"}


def svs_beheert_resultaten(root: Path) -> list[str]:
    """0053: het SVS beheert elk vastgesteld onderwijsresultaat."""
    namen = tuple(sorted(
        naam for naam, familie in objecttypen_per_familie(root).items()
        if familie == "Onderwijsresultaat" and naam not in BUITEN_SVS
    ))
    return rol_is(namen, beheerder="SVS")(root)


def les_aan_leeronderdeel(root: Path) -> list[str]:
    """0051: de lesspecificatie hangt aan een leeronderdeelspecificatie."""
    paar = {"Leeronderdeel specificatie", "Les specificatie"}
    for r in lees_json(root, INFORMATIEMODEL)["relaties"]:
        if {r["van"], r["naar"]} == paar:
            return []
    return ["informatiemodel.json  geen relatie tussen 'Leeronderdeel specificatie' en 'Les specificatie'"]


ONDER_ONDERWIJSEENHEID = ("Leergelegenheid verbintenis", "Lesgelegenheid verbintenis", "Toetsgelegenheid verbintenis")


def krs_niet_onder_onderwijseenheid(root: Path) -> list[str]:
    """0056: de KRS beheert geen verbintenis op een leer-, les- of toetsgelegenheid."""
    tabel = lees_json(root, EIGENAARSCHAP)["objecttypen"]
    return [
        f"eigenaarschap.json  de KRS beheert '{naam}'"
        for naam in ONDER_ONDERWIJSEENHEID if tabel.get(naam, {}).get("beheerder") == "KRS"
    ]


def volgorde_is(sleutel: str, velden: tuple[str, ...], verwacht: list[tuple[str, ...]]) -> Regel:
    """De stappen of fasen staan in deze volgorde, met deze makers en beheerders."""

    def regel(root: Path) -> list[str]:
        rijen = lees_json(root, EIGENAARSCHAP).get(sleutel, [])
        feitelijk = [tuple(r.get(v) for v in velden) for r in rijen]
        if feitelijk != verwacht:
            return [f"eigenaarschap.json  {sleutel}: {feitelijk}, verwacht {verwacht}"]
        bekend = objecttypen_per_familie(root)
        return [
            f"eigenaarschap.json  {sleutel}: objecttype '{r['objecttype']}' bestaat niet"
            for r in rijen if "objecttype" in r and r["objecttype"] not in bekend
        ]

    return regel


AFRONDING = ("Opleiding resultaat", "Onderwijseenheid resultaat")


def afronding_naar_krs(root: Path) -> list[str]:
    """0058: het SVS meldt de afronding van opleiding en onderwijseenheid aan de KRS."""
    stromen = lees_json(root, EIGENAARSCHAP).get("stromen", [])
    meldingen = []
    for naam in AFRONDING:
        if not any(
            s.get("van") == "SVS" and s.get("naar") == "KRS" and s.get("objecttype") == naam
            and s.get("doel") == "diplomering en certificering"
            for s in stromen
        ):
            meldingen.append(f"eigenaarschap.json  geen stroom van SVS naar KRS voor '{naam}'")
    return meldingen


REGISTER: dict[str, Registratie] = {
    "0004": Registratie(regels=[("studielast in SBU of EC, verplicht op de specificatie", studielast_in_sbu_of_ec)]),
    "0005": Registratie(regels=[("SKS als eigen referentiecomponent naast het SIS", sks_en_sis_gescheiden)]),
    "0006": Registratie(niet_toetsbaar="oriëntatie als ketenfase met een trechter; een proceskeuze zonder vaste vorm in schema's, model of documentindeling"),
    "0007": Registratie(niet_toetsbaar="queryparameters richting de catalogus; de koppeling Keuzeaanbod ontsluiten legt nog geen queryparameters vast"),
    "0008": Registratie(niet_toetsbaar="scopekeuze (eerst intra-instelling); geen vorm die een script kan nagaan"),
    "0009": Registratie(niet_toetsbaar="rolverdeling SKS en SVS; het SVS is geen eigen systeem in het model maar een rol van het studentinformatiesysteem"),
    "0011": Registratie(niet_toetsbaar=(
        "het keuzeniveau is een proceskeuze voor het SKS; welk objecttype de leeractiviteit draagt, "
        "hangt af van 0032, dat open staat"
    )),
    "0012": Registratie(open=(
        "vraagt leerroute (globaal) en leertraject (binnen instelling) consistent in specificaties en "
        "model; informatiemodel.json kent alleen 'Nominale Leerroute', en leertraject staat alleen in ADR's "
        "en een persona. Te kiezen: opnemen in het model, of het besluit herzien"
    )),
    "0013": Registratie(niet_toetsbaar="scopekeuze: OKx definieert microcredentials niet; geen vorm die een script kan nagaan"),
    "0014": Registratie(regels=[("inschrijving (SIS) en studentkeuze (SKS) als aparte componenten", sks_en_sis_gescheiden)]),
    "0015": Registratie(niet_toetsbaar="interactiepatroon tussen SKS en planning; het verzoek tot aanbod (offering-request.json) is nog alfa en indicatief"),
    "0016": Registratie(niet_toetsbaar="eigenaarschap en toestemming rond de wallet; geen vastgelegde vorm in deze repository"),
    "0017": Registratie(niet_toetsbaar="de hiërarchie zelf; de toetsbare gevolgen landen in 0004 (studielast per specificatie) en 0037 (optelling)"),
    "0018": Registratie(open=(
        "vraagt per relevante stroom aantoonbaar idempotente verwerking en volgorde; geen koppeling noemt "
        "haar idempotentiesleutel of volgordegarantie, en niet elk interactiepatroon behandelt "
        "idempotentie. Te kiezen: waar dat wordt vastgelegd (per koppeling of per patroon), dan als regel"
    )),
    "0019": Registratie(niet_toetsbaar="conceptuele gelaagdheid; de toetsbare gevolgen landen in 0037 en 0043"),
    "0020": Registratie(niet_toetsbaar="happy flow tussen curriculumontwerp en catalogus; een procesafspraak zonder vaste vorm in schema's of model"),
    "0021": Registratie(regels=[("een pagina over één koppeling heet geen koppelvlak", koppelingpagina_heet_geen_koppelvlak)]),
    "0022": Registratie(regels=[
        ("de term resultaatregistratie vervalt", term_ontbreekt(
            re.compile(r"resultaatregistratie", re.I),
            {f"{ADR_MAP.as_posix()}/0022-resultaatbegrippen-conform-rosa-koi.md"},
        )),
    ]),
    "0025": Registratie(regels=[
        ("de requirementsboom per laag, elke rij met een bron", requirementsboom_gelaagd_met_bron),
        ("de navigatiecontrole draait in de CI", navigatiecontrole_in_ci),
    ]),
    "0026": Registratie(regels=[
        ("de term opaque sleutel verdwijnt", term_ontbreekt(
            re.compile(r"opaque[\s-]+sleutel", re.I),
            # De index noemt het vervallen besluit 0023 bij naam.
            {f"{ADR_MAP.as_posix()}/0026-leeruitkomst-als-verbindende-sleutel.md", f"{ADR_MAP.as_posix()}/README.md"},
        )),
    ]),
    "0027": Registratie(regels=[
        ("het principe eisen vóór techniekkeuze staat als OKx-AP14, de reeks loopt door", principes_genummerd),
        ("een AP-nummer verwijst naar een bestaand principe", ap_vermeldingen_bestaan),
    ]),
    "0028": Registratie(niet_toetsbaar="privacyscheiding in de oriëntatie; de uitwerking hoort in de specificaties van de betrokken koppelingen"),
    "0029": Registratie(niet_toetsbaar="rol van het SKS bij de vertaling van de leervraag; de koppeling Keuzeaanbod ontsluiten legt nog geen queryparameters vast"),
    "0030": Registratie(niet_toetsbaar="scheiding van rollen in de interfaces; een implementatie die rollen combineert, is in deze repository niet zichtbaar"),
    "0031": Registratie(niet_toetsbaar="leervorm als kenmerk van het aanbod; de koppeling Keuzeaanbod ontsluiten legt nog geen queryparameters vast"),
    "0032": Registratie(open=(
        "vraagt de hiërarchie programma, leertaak, leeractiviteit, lesopdracht herkenbaar in het "
        "informatiemodel; informatiemodel.json kent geen leertaak, leeractiviteit of lesopdracht, en 0017 "
        "en 0019 noemen andere niveaus. Te kiezen: welke indeling geldt, dan opnemen in het model"
    )),
    "0033": Registratie(niet_toetsbaar="omkeerbare keuzegate; gedrag van het SKS zonder vaste vorm in schema's of model"),
    "0034": Registratie(open=(
        "vraagt dat koppelvlakken issuer en registratie van een microcredential kunnen dragen; geen "
        "schema of objecttype draagt ze, en de credentialketen is nog niet uitgewerkt. Te kiezen: wanneer "
        "die keten landt, en dan als regel"
    )),
    "0035": Registratie(open=(
        "vraagt een processtap die bij de intake behaalde credentials uit de wallet controleert; geen "
        "koppeling noemt die controle. Te kiezen: in welke keten de stap landt, dan als regel"
    )),
    "0036": Registratie(niet_toetsbaar="ontsluiting via eduID; geen vastgelegde vorm in deze repository"),
    "0037": Registratie(regels=[("aggregatie-invariant van de studielast binnen onderdeel-van", aggregatie_invariant)]),
    "0038": Registratie(niet_toetsbaar=(
        "plaatsing van leeruitkomsten in het kwalificatiekader; staat op gespannen voet met 0045, "
        "en geen schema legt het niveau van een leeruitkomst vast"
    )),
    "0039": Registratie(niet_toetsbaar="naamgeving volgens ROSA en KOI, met gedocumenteerde afwijkingen; of een afwijking terecht is, kan een script niet beoordelen"),
    "0040": Registratie(niet_toetsbaar="doelpatroon voor de synchronisatie van specificaties; geen vaste vorm in schema's of model"),
    "0041": Registratie(niet_toetsbaar="adopteren of klonen van extern aanbod; federatie is in deze repository nog niet uitgewerkt"),
    "0043": Registratie(regels=[("een verbintenis hangt aan aanbod, niet aan een specificatie", verbintenis_bij_aanbod)]),
    "0044": Registratie(niet_toetsbaar="verhouding tussen nominaal template en individuele structuur; gedrag van SIS en SKS zonder vaste vorm die een script kan nagaan"),
    "0045": Registratie(niet_toetsbaar=(
        "korrelgrootte van leeruitkomsten voor nu; staat op gespannen voet met 0038, en geen schema "
        "legt het niveau van een leeruitkomst vast"
    )),
    "0046": Registratie(open=(
        "vraagt dat een story de interactie noemt en het systeem dat eigenaar wordt van de endpoints; "
        "niet elke story vult de kolom Ingevuld door in. Te kiezen: de stories aanvullen of de eis voor "
        "stories zonder koppeling bijstellen, dan als regel"
    )),
    "0047": Registratie(niet_toetsbaar="fasering van identificatienummers en uitvoerbare scenario's; de proef is nog niet gestart"),
    "0048": Registratie(regels=[("elk objecttype heeft een beheerder en, waar besloten, een maker uit de lijst componenten", rollen_geldig)]),
    "0049": Registratie(regels=[("de CO maakt en beheert de specificaties tot en met het leeronderdeel", rol_is((
        "Opleiding specificatie", "Opleidingsprogramma specificatie", "Onderwijseenheid specificatie",
        "Keuzedeel specificatie", "Minor specificatie", "Leeronderdeel specificatie",
        "Toetsonderdeel specificatie", "Examenonderdeelspecificatie"), maker="CO", beheerder="CO"))]),
    "0050": Registratie(regels=[("de CO maakt en beheert de summatieve resultaatstructuur", rol_is((
        "Summatieve resultaat structuur", "Examenplan", "Examenonderdeel weging", "Toetsonderdeel weging",
        "Summatief Afrondingscriterium"), maker="CO", beheerder="CO"))]),
    "0051": Registratie(regels=[
        ("het LMS maakt en beheert de lesspecificatie", rol_is(("Les specificatie",), maker="LMS", beheerder="LMS")),
        ("de lesspecificatie hangt aan het leeronderdeel", les_aan_leeronderdeel),
    ]),
    "0052": Registratie(regels=[("het LMS maakt de formatieve resultaatstructuur", rol_is(
        ("Formatieve resultaat structuur",), maker="LMS", beheerder="LMS"))]),
    "0053": Registratie(regels=[
        ("het SVS beheert de onderwijsresultaten", svs_beheert_resultaten),
        ("het SVS maakt en beheert geen resultaatstructuur", niet_in_familie("SVS", {"Resultaatstructuur"}, "0053")),
    ]),
    "0054": Registratie(regels=[("aanbod rijpt van OC via planning naar rooster", volgorde_is(
        "onderwijsaanbod", ("stap", "maker", "beheerder"),
        [("grofmazig", "OC", "OC"), ("gepland", "PLAN", "PLAN"), ("geroosterd", "ROOSTER", "ROOSTER")]))]),
    "0055": Registratie(regels=[("intekening, aanmelding en inschrijving zijn fasen van de verbintenis", volgorde_is(
        "onderwijsverbintenis", ("fase", "maker", "beheerder"),
        [("intekening", "SKS", "SKS"), ("aanmelding", "AANMELD", "AANMELD"), ("inschrijving", "KRS", "KRS")]))]),
    "0056": Registratie(regels=[
        ("de KRS beheert inschrijvingen tot en met onderwijseenheid en examen", rol_is((
            "Opleiding aanbod verbintenis", "Opleidingsprogramma aanbod verbintenis",
            "Onderwijseenheid aanbod verbintenis", "Keuzedeel aanbod verbintenis",
            "Minor aanbod verbintenis", "Examengelegenheid verbintenis"), beheerder="KRS")),
        ("de KRS beheert geen verbintenis onder de onderwijseenheid", krs_niet_onder_onderwijseenheid),
    ]),
    "0057": Registratie(regels=[
        ("planning maakt en beheert de leergelegenheidverbintenis", rol_is(
            ("Leergelegenheid verbintenis",), maker="PLAN", beheerder="PLAN")),
        ("het rooster maakt en beheert de les- en toetsgelegenheidverbintenis", rol_is(
            ("Lesgelegenheid verbintenis", "Toetsgelegenheid verbintenis"), maker="ROOSTER", beheerder="ROOSTER")),
    ]),
    "0058": Registratie(regels=[
        ("het SVS beheert de resultaten van opleiding en onderwijseenheid", rol_is(AFRONDING, beheerder="SVS")),
        ("het SVS meldt de afronding aan de KRS", afronding_naar_krs),
    ]),
    "0059": Registratie(regels=[("de catalogus maakt en beheert geen ontwerp", niet_in_familie(
        "OC", {"Onderwijsspecificatie", "Resultaatstructuur"}, "0059", frozenset({"0049", "0050"})))]),
    "0060": Registratie(open=(
        "vraagt dat de intekening aan grofmazig aanbod hangt en het verzoek tot aanbod een eigen begrip is; "
        "het informatiemodel voegt beide samen in 'Verzoek tot Aanbod / Intekening op specificatie'. "
        "Te kiezen: de splitsing in het model, dan als regel"
    )),
    "0061": Registratie(regels=[
        ("formatief: beoordeling in het LMS, vastgesteld in het SVS", volgorde_is(
            "formatief_resultaat", ("stap", "maker", "beheerder"),
            [("beoordeling", "LMS", "LMS"), ("vastgesteld", "SVS", "SVS")])),
        ("summatief: beoordeling in de keten examinering, vastgesteld in het SVS", volgorde_is(
            "summatief_resultaat", ("stap", "maker", "beheerder"),
            [("beoordeling", "OKE", "OKE"), ("vastgesteld", "SVS", "SVS")])),
        ("het LMS maakt en beheert de formatieve beoordeling", rol_is(
            ("Formatieve beoordeling",), maker="LMS", beheerder="LMS")),
        ("de keten examinering maakt en beheert de summatieve beoordeling", rol_is(
            ("Summatieve beoordeling",), maker="OKE", beheerder="OKE")),
        ("het SVS maakt en beheert het vastgestelde resultaat", rol_is(
            ("Formatief resultaat", "Summatief resultaat"), maker="SVS", beheerder="SVS")),
    ]),
}


# --- regels over de besluiten zelf -------------------------------------------


def register_volledig(root: Path, register: dict[str, Registratie]) -> list[str]:
    besluiten = adr_bestanden(root)
    vervallen = vervallen_besluiten(root)
    meldingen = [
        f"{pad.relative_to(root).as_posix()}  staat niet in het register van scripts/check-adr.py; "
        "kies regels, niet toetsbaar of open"
        for nr, pad in besluiten.items()
        if nr not in register and nr not in vervallen
    ]
    meldingen += [
        f"register noemt ADR {nr}, maar dat besluit bestaat niet meer; haal het uit het register"
        for nr in sorted(register)
        if nr not in besluiten
    ]
    meldingen += [
        f"register noemt ADR {nr}, maar dat besluit is vervallen; haal het uit het register"
        for nr in sorted(register)
        if nr in vervallen
    ]
    for nr, registratie in sorted(register.items()):
        if not (registratie.regels or registratie.niet_toetsbaar or registratie.open):
            meldingen.append(f"register: ADR {nr} heeft geen regels, geen reden en geen open punt")
        if registratie.niet_toetsbaar and (registratie.regels or registratie.open):
            meldingen.append(f"register: ADR {nr} is niet toetsbaar maar draagt toch regels of een open punt")
    return meldingen


def readme_tabel_klopt(root: Path) -> list[str]:
    besluiten = adr_bestanden(root)
    vervallen = vervallen_besluiten(root)
    readme = root / ADR_MAP / "README.md"
    if not readme.is_file():
        return [f"{ADR_MAP.as_posix()}/README.md ontbreekt"]
    tekst = readme.read_text(encoding="utf-8")
    grens = m.start() if (m := VERVALLEN_KOP.search(tekst)) else len(tekst)
    # Een rij opent met het nummer als link, gevolgd door de datum van het besluit.
    rij = re.compile(r"^\|\s*\[(\d{4})\]\(([^)]+)\)\s*\|([^|\n]*)", re.M)
    in_tabel = {t.group(1): (t.group(2), t.start() >= grens, t.group(3).strip()) for t in rij.finditer(tekst)}
    meldingen = []
    for nr, pad in besluiten.items():
        if nr not in in_tabel:
            meldingen.append(f"{ADR_MAP.as_posix()}/README.md  ADR {nr} ontbreekt in de tabel")
            continue
        bestand, onder_vervallen, datumcel = in_tabel[nr]
        if bestand != pad.name:
            meldingen.append(f"{ADR_MAP.as_posix()}/README.md  ADR {nr} wijst naar {bestand}, het bestand heet {pad.name}")
        # Zonder geldige datumregel meldt opbouw_volgt_template het al; hier dan niets te vergelijken.
        if (datum := DATUMREGEL.search(pad.read_text(encoding="utf-8"))) and datumcel != datum.group(1):
            meldingen.append(
                f"{ADR_MAP.as_posix()}/README.md  ADR {nr} draagt de datum {datum.group(1)}, "
                f"de tabel noemt '{datumcel or 'geen datum'}' in de tweede kolom"
            )
        if onder_vervallen and nr not in vervallen:
            meldingen.append(f"{ADR_MAP.as_posix()}/README.md  ADR {nr} staat onder de vervallen besluiten, maar is actief")
        elif not onder_vervallen and nr in vervallen:
            meldingen.append(f"{ADR_MAP.as_posix()}/README.md  ADR {nr} is vervallen; zet het in de tabel met vervallen besluiten")
    meldingen += [
        f"{ADR_MAP.as_posix()}/README.md  de tabel noemt ADR {nr}, dat niet bestaat"
        for nr in sorted(in_tabel)
        if nr not in besluiten
    ]
    return meldingen


def vermeldingen_bestaan(root: Path) -> list[str]:
    besluiten = adr_bestanden(root)
    meldingen = []
    for pad in tekstbestanden(root):
        hier = pad.relative_to(root).as_posix()
        for nr, lijn in enumerate(pad.read_text(encoding="utf-8").splitlines(), 1):
            for treffer in ADR_VERMELDING.finditer(lijn):
                if treffer.group(1) not in besluiten:
                    meldingen.append(f"{hier}:{nr}  {treffer.group(0)} bestaat niet (meer)")
    return meldingen


def zonder_codeblokken(tekst: str) -> str:
    """Laat de regels in een codeblok weg: een '# ' daarin is commentaar, geen kop."""
    return re.sub(r"^(```|~~~).*?^\1[^\n]*$", "", tekst, flags=re.M | re.S)


def opbouw_volgt_template(root: Path) -> list[str]:
    meldingen = []
    for nr, pad in adr_bestanden(root).items():
        hier = pad.relative_to(root).as_posix()
        tekst = pad.read_text(encoding="utf-8")
        if not tekst.startswith("# "):
            meldingen.append(f"{hier}  begint niet met een titel '# ...'")
        if len(re.findall(r"^#\s", zonder_codeblokken(tekst), re.M)) > 1:
            meldingen.append(f"{hier}  heeft meer dan één titel '# ...'; een ADR legt één besluit vast")
        if not (datum := DATUMREGEL.search(tekst)):
            meldingen.append(f"{hier}  mist de regel 'Datum: JJJJ-MM-DD'")
        else:
            try:
                date.fromisoformat(datum.group(1))
            except ValueError:
                meldingen.append(f"{hier}  datum {datum.group(1)} bestaat niet")
        if not (treffer := STATUSREGEL.search(tekst)):
            meldingen.append(f"{hier}  mist de regel 'Status: actief' of 'Status: vervallen — <reden>'")
        elif not GELDIGE_STATUS.match(treffer.group(1)):
            meldingen.append(
                f"{hier}  status '{treffer.group(1).strip()[:40]}' is ongeldig; "
                "gebruik 'actief' of 'vervallen — <reden>'"
            )
        romp = zonder_codeblokken(tekst)
        # Een deel loopt van zijn kop tot de volgende kop van hetzelfde niveau; een
        # subkop '### ' binnen een deel mag.
        delen = re.findall(r"^##\s+(.+?)\s*$\n(.*?)(?=^##\s|\Z)", romp, re.M | re.S)
        koppen = [kop for kop, _ in delen]
        for kop in VERPLICHTE_KOPPEN:
            if kop not in koppen:
                meldingen.append(f"{hier}  mist de kop '## {kop}'")
        for kop, inhoud in delen:
            if kop not in VERPLICHTE_KOPPEN:
                meldingen.append(
                    f"{hier}  de kop '## {kop}' hoort niet in een besluit; "
                    f"de delen zijn {', '.join(VERPLICHTE_KOPPEN)}"
                )
            elif not inhoud.strip():
                meldingen.append(f"{hier}  het deel '## {kop}' is leeg")
        gevonden = [k for k in koppen if k in VERPLICHTE_KOPPEN]
        if len(gevonden) == len(VERPLICHTE_KOPPEN) and tuple(gevonden) != VERPLICHTE_KOPPEN:
            meldingen.append(f"{hier}  koppen in de volgorde {', '.join(gevonden)}; verwacht {', '.join(VERPLICHTE_KOPPEN)}")
    return meldingen


def toets(root: Path, register: dict[str, Registratie] | None = None) -> tuple[list[str], list[str]]:
    """Geeft (overtredingen, open punten)."""
    register = REGISTER if register is None else register
    overtredingen = []
    for naam, regel in (
        ("register", lambda r: register_volledig(r, register)),
        ("README", readme_tabel_klopt),
        ("vermelding", vermeldingen_bestaan),
        ("opbouw", opbouw_volgt_template),
    ):
        overtredingen += [f"ADR-{naam.upper():<10} {m}" for m in regel(root)]

    besluiten = adr_bestanden(root)
    open_punten = []
    for nr, registratie in sorted(register.items()):
        if nr not in besluiten:
            continue
        for omschrijving, regel in registratie.regels:
            overtredingen += [f"ADR {nr}       {m}\n               ({omschrijving})" for m in regel(root)]
        if registratie.open:
            open_punten.append(f"ADR {nr}  {registratie.open}")
    return overtredingen, open_punten


def overzicht(register: dict[str, Registratie]) -> str:
    regels = []
    for nr, registratie in sorted(register.items()):
        for omschrijving, _ in registratie.regels:
            regels.append(f"ADR {nr}  regel          {omschrijving}")
        if registratie.niet_toetsbaar:
            regels.append(f"ADR {nr}  niet toetsbaar {registratie.niet_toetsbaar}")
        if registratie.open:
            regels.append(f"ADR {nr}  open           {registratie.open}")
    return "\n".join(regels)


def main(argv: list[str]) -> int:
    root = Path(__file__).resolve().parent.parent
    if "--overzicht" in argv:
        print(overzicht(REGISTER))
        return 0

    overtredingen, open_punten = toets(root)
    for melding in overtredingen:
        print(melding)
    if open_punten:
        print("\nOpen: toetsbaar, maar nog niet gevolgd of de vorm is nog niet gekozen")
        for punt in open_punten:
            print(f"  {punt}")
    getoetst = sum(1 for r in REGISTER.values() if r.regels)
    if overtredingen:
        print(f"\nNIET SCHOON: {len(overtredingen)} overtreding(en) van architectuurbesluiten.")
        return 1
    print(f"\nSCHOON - {getoetst} besluit(en) met regels, {len(open_punten)} open.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
