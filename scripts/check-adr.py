#!/usr/bin/env python3
"""Toetst de repository aan de architectuurbesluiten in Referentiemateriaal/adr/.

Een besluit geldt zodra de review van zijn pull request is afgerond, en blijft
gelden tot het wordt verwijderd. Een pull request die er ongemerkt tegenin gaat,
holt het besluit uit. Dit script legt daarom per besluit vast wat een script aan
de gevolgen ervan kan nagaan, en draait dat op elke pull request.

Elk besluit staat in het register onderaan, op een van drie manieren:

- **regels**: controles op wat het besluit in deze repository vastlegt (termen,
  schemavelden, structuur). Een overtreding geeft exitcode 1.
- **niet toetsbaar**: het besluit legt niets vast dat een script hier kan
  nagaan, bijvoorbeeld een werkafspraak of een scopekeuze. De reden staat erbij.
- **open**: het besluit is toetsbaar, maar de repository volgt het nog niet, of
  de vorm waarin het moet landen is nog niet gekozen. Het script noemt het bij
  elke run, zonder te falen, tot er een besluit over is genomen.

Daarnaast vier regels over de besluiten zelf:

1. Elk besluit staat in het register, en het register noemt geen verwijderd
   besluit. Een nieuw besluit vraagt dus altijd een keuze: regels, niet
   toetsbaar of open.
2. De tabel in adr/README.md noemt precies de besluiten die er zijn.
3. Een vermelding "ADR NNNN" verwijst naar een besluit dat er is.
4. Elk besluit volgt de opbouw van de template.

Gebruik:
    python3 scripts/check-adr.py              # toetsen; exitcode 1 bij een overtreding
    python3 scripts/check-adr.py --overzicht  # per besluit wat er wordt getoetst
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

ADR_MAP = Path("Referentiemateriaal/adr")
ADR_BESTAND = re.compile(r"^(\d{4})-.+\.md$")
ADR_VERMELDING = re.compile(r"\bADR[ -](\d{4})\b")
OVERSLAAN = {".git", "node_modules", "dist", "__pycache__", ".likec4"}
# Waar een vermelding of term in kan staan: documenten, schema's en het model.
TEKSTBESTANDEN = ("*.md", "*.json", "*.c4", "*.mdc")
# De opbouw uit de template. De beslissingskop draagt geen toevoeging zoals
# "(concept)": een besluit heeft geen status.
VERPLICHTE_KOPPEN = ("Context", "Beslissing", "Alternatieven", "Consequenties", "Relaties en links")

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


def lees_json(root: Path, pad: str):
    return json.loads((root / pad).read_text(encoding="utf-8"))


def term_ontbreekt(term: re.Pattern, behalve: set[str]) -> Regel:
    """Een term die volgens het besluit vervalt, staat nergens meer, behalve in `behalve`."""

    def regel(root: Path) -> list[str]:
        meldingen = []
        for pad in tekstbestanden(root):
            hier = pad.relative_to(root).as_posix()
            if hier in behalve:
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
    """0004, punt 2: studielast in SBU (mbo) of EC (hbo) is een verplicht attribuut."""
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
    """0017, punt 4: de studielast van de onderdelen telt op tot die van de ouder.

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
    """0021, punten 1 en 2: een pagina over één koppeling is een koppelingspecificatie."""
    meldingen = []
    for pad in sorted(root.glob("Koppelvlakspecificaties/*/Koppelingen/*.md")):
        hier = pad.relative_to(root).as_posix()
        titel = next((l for l in pad.read_text(encoding="utf-8").splitlines() if l.startswith("# ")), "")
        if "koppelvlak" in pad.stem.lower() or "koppelvlak" in titel.lower():
            meldingen.append(f"{hier}  beschrijft één koppeling maar heet koppelvlak")
    return meldingen


def verbintenis_bij_aanbod(root: Path) -> list[str]:
    """0022, punt 4: een verbintenis gaat over deelname aan aanbod, niet over een specificatie."""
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
    """0024 en 0027: de reeks is OKx-AP01 tot en met AP13, plus AP14 uit 0027."""
    tekst = (root / PRINCIPES).read_text(encoding="utf-8")
    nummers = sorted({int(n) for n in re.findall(r"^#{2,4}\s+OKx-AP(\d{2})\b", tekst, re.M)})
    verwacht = list(range(1, 15))
    if nummers != verwacht:
        return [f"{PRINCIPES}  principes {nummers}, verwacht OKx-AP01 tot en met OKx-AP14 zonder gaten"]
    return []


def ap_vermeldingen_bestaan(root: Path) -> list[str]:
    """0024: na de consolidatie verwijst AP-nummer naar de nieuwe reeks.

    ADR 0024 zelf beschrijft de oude nummering en valt erbuiten.
    """
    tekst = (root / PRINCIPES).read_text(encoding="utf-8")
    bestaand = {int(n) for n in re.findall(r"^#{2,4}\s+OKx-AP(\d{2})\b", tekst, re.M)}
    meldingen = []
    for pad in tekstbestanden(root):
        hier = pad.relative_to(root).as_posix()
        if hier.startswith(f"{ADR_MAP.as_posix()}/0024-"):
            continue
        for nr, lijn in enumerate(pad.read_text(encoding="utf-8").splitlines(), 1):
            for treffer in AP_VERMELDING.finditer(lijn):
                if int(treffer.group(1)) not in bestaand:
                    meldingen.append(f"{hier}:{nr}  {treffer.group(0)} bestaat niet in {PRINCIPES}")
    return meldingen


REQUIREMENTSBOOM = "Referentiemateriaal/requirementsboom"


def requirementsboom_gelaagd_met_bron(root: Path) -> list[str]:
    """0025, punten 1 en 2: één document per laag plus een index, elke rij met een bron."""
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
    """0025, consequenties: de navigatiecontrole bewaakt de boom in de CI."""
    script = "scripts/validate-requirementsboom-navigatie.py"
    workflow = root / ".github/workflows/validatie.yml"
    if not (root / script).is_file():
        return [f"{script} ontbreekt"]
    if not workflow.is_file() or script not in workflow.read_text(encoding="utf-8"):
        return [f".github/workflows/validatie.yml  draait {script} niet"]
    return []


# --- register -----------------------------------------------------------------
#
# Elk besluit staat hier. Wie een besluit toevoegt, kiest: regels, niet toetsbaar
# (met de reden) of open (met wat er nog te kiezen is). Wie een besluit
# verwijdert, haalt het hier ook weg.

REGISTER: dict[str, Registratie] = {
    "0001": Registratie(niet_toetsbaar="werkafspraak over repository en samenwerking; GitHub-instellingen vallen buiten de inhoud"),
    "0002": Registratie(niet_toetsbaar="prioritering van ketens en een architectuurfundament; geen vastgelegde vorm in deze repository"),
    "0003": Registratie(niet_toetsbaar="domeinprincipes; de toetsbare gevolgen landen in 0004, 0017 en 0026"),
    "0004": Registratie(regels=[("studielast in SBU of EC, verplicht op de specificatie", studielast_in_sbu_of_ec)]),
    "0005": Registratie(regels=[("SKS als eigen referentiecomponent naast het SIS", sks_en_sis_gescheiden)]),
    "0006": Registratie(niet_toetsbaar="oriëntatie als ketenfase met een trechter; een proceskeuze zonder vaste vorm in schema's, model of documentindeling"),
    "0007": Registratie(niet_toetsbaar="queryparameters richting de catalogus; de koppeling Keuzeaanbod ontsluiten legt nog geen queryparameters vast"),
    "0008": Registratie(niet_toetsbaar="scopekeuze (eerst intra-instelling); geen vorm die een script kan nagaan"),
    "0009": Registratie(niet_toetsbaar="rolverdeling SKS en SVS; het SVS is geen eigen systeem in het model maar een rol van het studentinformatiesysteem"),
    "0010": Registratie(niet_toetsbaar="werkafspraken over het ArchiMate-model, dat in de meta-repository staat"),
    "0011": Registratie(open=(
        "punt 3 vraagt de hiërarchie programma, leertaak, leeractiviteit, lesopdracht herkenbaar in het "
        "informatiemodel; informatiemodel.json kent geen leertaak, leeractiviteit of lesopdracht. "
        "Te kiezen: opnemen in het model, of het besluit herzien"
    )),
    "0012": Registratie(open=(
        "punt 4 vraagt leerroute (globaal) en leertraject (binnen instelling) consistent in specificaties en "
        "model; informatiemodel.json kent alleen 'Nominale Leerroute', en leertraject staat alleen in ADR's "
        "en een persona. Te kiezen: opnemen in het model, of het besluit herzien"
    )),
    "0013": Registratie(open=(
        "punt 2 vraagt dat koppelvlakken issuer en registratie van een microcredential kunnen dragen; geen "
        "schema of objecttype draagt ze, en de credentialketen is nog niet uitgewerkt. Te kiezen: wanneer "
        "die keten landt, en dan als regel"
    )),
    "0014": Registratie(regels=[("inschrijving (SIS) en studentkeuze (SKS) als aparte componenten", sks_en_sis_gescheiden)]),
    "0015": Registratie(niet_toetsbaar="interactiepatroon tussen SKS en planning; het verzoek tot aanbod (offering-request.json) is nog alfa en indicatief"),
    "0016": Registratie(niet_toetsbaar="eigenaarschap en toestemming rond de wallet; geen vastgelegde vorm in deze repository"),
    "0017": Registratie(regels=[("aggregatie-invariant van de studielast binnen onderdeel-van", aggregatie_invariant)]),
    "0018": Registratie(open=(
        "vraagt per relevante stroom aantoonbaar idempotente verwerking en volgorde; geen koppeling noemt "
        "haar idempotentiesleutel of volgordegarantie, en niet elk interactiepatroon behandelt "
        "idempotentie. Te kiezen: waar dat wordt vastgelegd (per koppeling of per patroon), dan als regel"
    )),
    "0019": Registratie(niet_toetsbaar="conceptuele gelaagdheid; de toetsbare gevolgen landen in 0017 en 0022"),
    "0020": Registratie(niet_toetsbaar="happy flow, synchronisatie en de keuze adopteren of klonen; procesafspraken zonder vaste vorm in schema's of model"),
    "0021": Registratie(
        regels=[("een pagina over één koppeling heet geen koppelvlak", koppelingpagina_heet_geen_koppelvlak)],
        open=(
            "punt 3 legt de mapindeling koppelingspecificaties/<koppeling>/ en een centrale map gedeeld/ vast; "
            "de repository deelt in per keten (Koppelvlakspecificaties/<keten>/Koppelingen/) met de schema's in "
            "Informatie-en-gegevensmodellen/, en bundelt per keten een koppelvlakspecificatie. "
            "Te kiezen: de indeling aanpassen, of punt 3 herzien"
        ),
    ),
    "0022": Registratie(regels=[
        ("de term resultaatregistratie vervalt", term_ontbreekt(
            re.compile(r"resultaatregistratie", re.I),
            {f"{ADR_MAP.as_posix()}/0022-resultaatbegrippen-conform-rosa-koi.md"},
        )),
        ("een verbintenis hangt aan aanbod, niet aan een specificatie", verbintenis_bij_aanbod),
    ]),
    "0024": Registratie(regels=[
        ("de principes zijn doorlopend genummerd", principes_genummerd),
        ("een AP-nummer verwijst naar een bestaand principe", ap_vermeldingen_bestaan),
    ]),
    "0025": Registratie(regels=[
        ("de requirementsboom per laag, elke rij met een bron", requirementsboom_gelaagd_met_bron),
        ("de navigatiecontrole draait in de CI", navigatiecontrole_in_ci),
    ]),
    "0026": Registratie(regels=[
        ("de term opaque sleutel verdwijnt", term_ontbreekt(
            re.compile(r"opaque[\s-]+sleutel", re.I),
            {f"{ADR_MAP.as_posix()}/0026-leeruitkomst-als-verbindende-sleutel.md"},
        )),
    ]),
    "0027": Registratie(regels=[("het principe eisen vóór techniekkeuze staat als OKx-AP14", principes_genummerd)]),
}


# --- regels over de besluiten zelf -------------------------------------------


def register_volledig(root: Path, register: dict[str, Registratie]) -> list[str]:
    besluiten = adr_bestanden(root)
    meldingen = [
        f"{pad.relative_to(root).as_posix()}  staat niet in het register van scripts/check-adr.py; "
        "kies regels, niet toetsbaar of open"
        for nr, pad in besluiten.items()
        if nr not in register
    ]
    meldingen += [
        f"register noemt ADR {nr}, maar dat besluit bestaat niet meer; haal het uit het register"
        for nr in sorted(register)
        if nr not in besluiten
    ]
    for nr, registratie in sorted(register.items()):
        if not (registratie.regels or registratie.niet_toetsbaar or registratie.open):
            meldingen.append(f"register: ADR {nr} heeft geen regels, geen reden en geen open punt")
        if registratie.niet_toetsbaar and (registratie.regels or registratie.open):
            meldingen.append(f"register: ADR {nr} is niet toetsbaar maar draagt toch regels of een open punt")
    return meldingen


def readme_tabel_klopt(root: Path) -> list[str]:
    besluiten = adr_bestanden(root)
    readme = root / ADR_MAP / "README.md"
    if not readme.is_file():
        return [f"{ADR_MAP.as_posix()}/README.md ontbreekt"]
    in_tabel = dict(re.findall(r"^\|\s*\[(\d{4})\]\(([^)]+)\)", readme.read_text(encoding="utf-8"), re.M))
    meldingen = []
    for nr, pad in besluiten.items():
        if nr not in in_tabel:
            meldingen.append(f"{ADR_MAP.as_posix()}/README.md  ADR {nr} ontbreekt in de tabel")
        elif in_tabel[nr] != pad.name:
            meldingen.append(f"{ADR_MAP.as_posix()}/README.md  ADR {nr} wijst naar {in_tabel[nr]}, het bestand heet {pad.name}")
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


def opbouw_volgt_template(root: Path) -> list[str]:
    meldingen = []
    for nr, pad in adr_bestanden(root).items():
        koppen = re.findall(r"^###\s+(.+?)\s*$", pad.read_text(encoding="utf-8"), re.M)
        for kop in VERPLICHTE_KOPPEN:
            if kop not in koppen:
                meldingen.append(f"{pad.relative_to(root).as_posix()}  mist de kop '### {kop}'")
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
