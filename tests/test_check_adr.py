#!/usr/bin/env python3
"""Testgevallen voor scripts/check-adr.py.

Elke regel krijgt een geval dat hem laat afgaan en een geval dat hem stil laat,
tegen een minimale repository in een tijdelijke map. Zo blijkt dat een regel
een overtreding vangt, en niet alleen dat de huidige repository schoon is.

Volgt de given-when-then-conventie.

Gebruik: python3 -m unittest discover -s tests -v
"""
import importlib.util
import json
import os
import pathlib
import re
import shutil
import sys
import tempfile
import unittest

SCRIPTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts")

spec = importlib.util.spec_from_file_location("check_adr", os.path.join(SCRIPTS, "check-adr.py"))
check_adr = importlib.util.module_from_spec(spec)
# dataclasses zoekt de module op in sys.modules; zonder deze regel faalt het laden.
sys.modules[spec.name] = check_adr
spec.loader.exec_module(check_adr)

ADR_TEKST = (
    "# Besluit\n\nDatum: 2026-01-01\n\nStatus: actief\n\n## Context\n\nx\n\n"
    "## Overwogen opties\n\nx\n\n## Besluit\n\nx\n\n## Impact\n\nx\n"
)
VERVALLEN_TEKST = ADR_TEKST.replace("Status: actief", "Status: vervallen — vervangen door een later besluit")


class Repo:
    """Een minimale repository in een tijdelijke map."""

    def __init__(self):
        self.wortel = pathlib.Path(tempfile.mkdtemp(prefix="okx-adr-"))

    def schrijf(self, pad: str, inhoud: str) -> pathlib.Path:
        bestand = self.wortel / pad
        bestand.parent.mkdir(parents=True, exist_ok=True)
        bestand.write_text(inhoud, encoding="utf-8")
        return bestand

    def json(self, pad: str, inhoud) -> None:
        self.schrijf(pad, json.dumps(inhoud, ensure_ascii=False))

    def adr(self, nr: str, inhoud: str = ADR_TEKST, in_tabel: bool = True, onder_vervallen: bool | None = None) -> None:
        """Schrijft een besluit en zet het in de README, standaard in de tabel die bij zijn status hoort."""
        naam = f"{nr}-besluit.md"
        self.schrijf(f"Referentiemateriaal/adr/{naam}", inhoud)
        readme = self.wortel / "Referentiemateriaal/adr/README.md"
        actief, vervallen = [], []
        if readme.exists():
            tekst = readme.read_text(encoding="utf-8")
            boven, _, onder = tekst.partition("## Vervallen besluiten\n")
            actief = [r for r in boven.splitlines() if r.startswith("| [")]
            vervallen = [r for r in onder.splitlines() if r.startswith("| [")]
        if onder_vervallen is None:
            onder_vervallen = "Status: vervallen" in inhoud
        datum = m.group(1) if (m := re.search(r"^Datum: (\S+)", inhoud, re.M)) else ""
        if in_tabel:
            (vervallen if onder_vervallen else actief).append(f"| [{nr}]({naam}) | {datum} | Besluit |")
        readme.write_text(
            "| Nr | Datum | Besluit |\n| --- | --- | --- |\n" + "".join(r + "\n" for r in actief)
            + "\n## Vervallen besluiten\n\n| Nr | Datum | Besluit |\n| --- | --- | --- |\n"
            + "".join(r + "\n" for r in vervallen),
            encoding="utf-8",
        )

    def readme(self, oud: str, nieuw: str) -> None:
        """Past de README van de besluiten aan."""
        pad = self.wortel / "Referentiemateriaal/adr/README.md"
        pad.write_text(pad.read_text(encoding="utf-8").replace(oud, nieuw), encoding="utf-8")

    def opruimen(self):
        shutil.rmtree(self.wortel, ignore_errors=True)


def registratie():
    return check_adr.Registratie(niet_toetsbaar="voor de test")


class GegevenDeBesluitenZelf(unittest.TestCase):

    def setUp(self):
        self.repo = Repo()
        self.addCleanup(self.repo.opruimen)

    def test_wanneer_alles_klopt_dan_volgen_geen_overtredingen(self):
        self.repo.adr("0001")
        overtredingen, open_punten = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual([], overtredingen)
        self.assertEqual([], open_punten)

    def test_wanneer_een_besluit_niet_in_het_register_staat_dan_volgt_een_overtreding(self):
        self.repo.adr("0001")
        self.repo.adr("0002")
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual(1, len(overtredingen))
        self.assertIn("0002-besluit.md  staat niet in het register", overtredingen[0])

    def test_wanneer_het_register_een_verwijderd_besluit_noemt_dan_volgt_een_overtreding(self):
        self.repo.adr("0001")
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie(), "0002": registratie()})
        self.assertEqual(1, len(overtredingen))
        self.assertIn("ADR 0002, maar dat besluit bestaat niet meer", overtredingen[0])

    def test_wanneer_een_registratie_leeg_is_dan_volgt_een_overtreding(self):
        self.repo.adr("0001")
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": check_adr.Registratie()})
        self.assertEqual(1, len(overtredingen))
        self.assertIn("geen regels, geen reden en geen open punt", overtredingen[0])

    def test_wanneer_de_readme_een_besluit_mist_dan_volgt_een_overtreding(self):
        self.repo.adr("0001", in_tabel=False)
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual(1, len(overtredingen))
        self.assertIn("ADR 0001 ontbreekt in de tabel", overtredingen[0])

    def test_wanneer_de_readme_een_verwijderd_besluit_noemt_dan_volgt_een_overtreding(self):
        self.repo.adr("0001")
        readme = self.repo.wortel / "Referentiemateriaal/adr/README.md"
        readme.write_text(readme.read_text(encoding="utf-8") + "| [0002](0002-weg.md) | Weg |\n", encoding="utf-8")
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual(1, len(overtredingen))
        self.assertIn("de tabel noemt ADR 0002, dat niet bestaat", overtredingen[0])

    def test_wanneer_de_readme_een_andere_datum_noemt_dan_volgt_een_overtreding(self):
        self.repo.adr("0001")
        self.repo.readme("| 2026-01-01 |", "| 2026-02-02 |")
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual(1, len(overtredingen))
        self.assertIn("ADR 0001 draagt de datum 2026-01-01, de tabel noemt '2026-02-02'", overtredingen[0])

    def test_wanneer_de_readme_geen_datumkolom_heeft_dan_volgt_een_overtreding(self):
        self.repo.adr("0001")
        self.repo.readme("| 2026-01-01 |", "|")
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual(1, len(overtredingen))
        self.assertIn("draagt de datum 2026-01-01, de tabel noemt 'Besluit'", overtredingen[0])

    def test_wanneer_de_datumcel_leeg_is_dan_volgt_een_overtreding(self):
        self.repo.adr("0001")
        self.repo.readme("| 2026-01-01 |", "|  |")
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual(1, len(overtredingen))
        self.assertIn("de tabel noemt 'geen datum'", overtredingen[0])

    def test_wanneer_een_vervallen_besluit_de_juiste_datum_draagt_dan_volgt_geen_overtreding(self):
        self.repo.adr("0001", VERVALLEN_TEKST)
        overtredingen, _ = check_adr.toets(self.repo.wortel, {})
        self.assertEqual([], overtredingen)

    def test_wanneer_een_document_een_verwijderd_besluit_noemt_dan_volgt_een_overtreding(self):
        self.repo.adr("0001")
        self.repo.schrijf("Algemeen/tekst.md", "Zie ADR 0001 en ADR 0023.\n")
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual(1, len(overtredingen))
        self.assertIn("Algemeen/tekst.md:1  ADR 0023 bestaat niet", overtredingen[0])

    def test_wanneer_een_besluit_een_kop_van_de_template_mist_dan_volgt_een_overtreding(self):
        self.repo.adr("0001", ADR_TEKST.replace("## Overwogen opties", "## Alternatieven"))
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual(2, len(overtredingen))
        self.assertIn("mist de kop '## Overwogen opties'", overtredingen[0])
        self.assertIn("de kop '## Alternatieven' hoort niet in een besluit", overtredingen[1])

    def test_wanneer_de_besluitkop_een_status_draagt_dan_telt_hij_niet_als_besluit(self):
        self.repo.adr("0001", ADR_TEKST.replace("## Besluit", "## Besluit (concept)"))
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual(2, len(overtredingen))
        self.assertIn("mist de kop '## Besluit'", overtredingen[0])
        self.assertIn("de kop '## Besluit (concept)' hoort niet in een besluit", overtredingen[1])

    def test_wanneer_naast_impact_een_deel_consequenties_staat_dan_volgt_een_overtreding(self):
        self.repo.adr("0001", ADR_TEKST + "\n## Consequenties\n\nx\n")
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual(1, len(overtredingen))
        self.assertIn("de kop '## Consequenties' hoort niet in een besluit", overtredingen[0])

    def test_wanneer_een_deel_een_subkop_heeft_dan_volgt_geen_overtreding(self):
        self.repo.adr("0001", ADR_TEKST.replace("## Impact\n\nx\n", "## Impact\n\nx\n\n### Mergeprocedure\n\ny\n"))
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual([], overtredingen)

    def test_wanneer_een_deel_leeg_is_dan_volgt_een_overtreding(self):
        self.repo.adr("0001", ADR_TEKST.replace("## Overwogen opties\n\nx\n\n", "## Overwogen opties\n\n"))
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual(1, len(overtredingen))
        self.assertIn("het deel '## Overwogen opties' is leeg", overtredingen[0])

    def test_wanneer_het_laatste_deel_leeg_is_dan_volgt_een_overtreding(self):
        self.repo.adr("0001", ADR_TEKST.replace("## Impact\n\nx\n", "## Impact\n"))
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual(1, len(overtredingen))
        self.assertIn("het deel '## Impact' is leeg", overtredingen[0])

    def test_wanneer_een_besluit_twee_titels_heeft_dan_volgt_een_overtreding(self):
        self.repo.adr("0001", ADR_TEKST + "\n# Tweede besluit\n\nx\n")
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual(1, len(overtredingen))
        self.assertIn("meer dan één titel", overtredingen[0])

    def test_wanneer_een_kop_in_een_codeblok_staat_dan_telt_hij_niet(self):
        codeblok = "```bash\n# commentaar\n## ook commentaar\n```\n"
        self.repo.adr("0001", ADR_TEKST.replace("## Impact\n\nx\n", f"## Impact\n\nx\n\n{codeblok}"))
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual([], overtredingen)

    def test_wanneer_de_datum_niet_bestaat_dan_volgt_een_overtreding(self):
        self.repo.adr("0001", ADR_TEKST.replace("2026-01-01", "2026-02-30"))
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual(1, len(overtredingen))
        self.assertIn("datum 2026-02-30 bestaat niet", overtredingen[0])

    def test_wanneer_de_koppen_in_een_andere_volgorde_staan_dan_volgt_een_overtreding(self):
        tekst = ADR_TEKST.replace("## Besluit\n\nx\n\n## Impact", "## Impact\n\nx\n\n## Besluit")
        self.repo.adr("0001", tekst)
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual(1, len(overtredingen))
        self.assertIn("koppen in de volgorde", overtredingen[0])

    def test_wanneer_de_datum_ontbreekt_dan_volgt_een_overtreding(self):
        self.repo.adr("0001", ADR_TEKST.replace("Datum: 2026-01-01\n\n", ""))
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual(1, len(overtredingen))
        self.assertIn("mist de regel 'Datum: JJJJ-MM-DD'", overtredingen[0])

    def test_wanneer_de_status_ontbreekt_dan_volgt_een_overtreding(self):
        self.repo.adr("0001", ADR_TEKST.replace("Status: actief\n\n", ""))
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual(1, len(overtredingen))
        self.assertIn("mist de regel 'Status: actief'", overtredingen[0])

    def test_wanneer_de_status_geen_actief_of_vervallen_is_dan_volgt_een_overtreding(self):
        self.repo.adr("0001", ADR_TEKST.replace("Status: actief", "Status: voorstel"))
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertTrue(any("status 'voorstel' is ongeldig" in o for o in overtredingen))

    def test_wanneer_een_besluit_vervalt_zonder_reden_dan_volgt_een_overtreding(self):
        self.repo.adr("0001", ADR_TEKST.replace("Status: actief", "Status: vervallen"), onder_vervallen=False)
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertTrue(any("status 'vervallen' is ongeldig" in o for o in overtredingen))

    def test_wanneer_een_vervallen_besluit_niet_in_het_register_staat_dan_volgt_geen_overtreding(self):
        self.repo.adr("0001")
        self.repo.adr("0002", VERVALLEN_TEKST)
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual([], overtredingen)

    def test_wanneer_het_register_een_vervallen_besluit_noemt_dan_volgt_een_overtreding(self):
        self.repo.adr("0001", VERVALLEN_TEKST)
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual(1, len(overtredingen))
        self.assertIn("ADR 0001, maar dat besluit is vervallen", overtredingen[0])

    def test_wanneer_een_vervallen_besluit_in_de_tabel_met_actieve_staat_dan_volgt_een_overtreding(self):
        self.repo.adr("0001", VERVALLEN_TEKST, onder_vervallen=False)
        overtredingen, _ = check_adr.toets(self.repo.wortel, {})
        self.assertEqual(1, len(overtredingen))
        self.assertIn("ADR 0001 is vervallen; zet het in de tabel met vervallen besluiten", overtredingen[0])

    def test_wanneer_een_actief_besluit_onder_de_vervallen_staat_dan_volgt_een_overtreding(self):
        self.repo.adr("0001", onder_vervallen=True)
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": registratie()})
        self.assertEqual(1, len(overtredingen))
        self.assertIn("ADR 0001 staat onder de vervallen besluiten, maar is actief", overtredingen[0])

    def test_wanneer_een_besluit_open_staat_dan_wordt_het_genoemd_zonder_te_falen(self):
        self.repo.adr("0001")
        overtredingen, open_punten = check_adr.toets(
            self.repo.wortel, {"0001": check_adr.Registratie(open="nog te kiezen")})
        self.assertEqual([], overtredingen)
        self.assertEqual(["ADR 0001  nog te kiezen"], open_punten)

    def test_wanneer_een_regel_afgaat_dan_draagt_de_overtreding_het_besluitnummer(self):
        self.repo.adr("0001")
        regel = check_adr.Registratie(regels=[("altijd mis", lambda root: ["iets"])])
        overtredingen, _ = check_adr.toets(self.repo.wortel, {"0001": regel})
        self.assertEqual(1, len(overtredingen))
        self.assertTrue(overtredingen[0].startswith("ADR 0001"))
        self.assertIn("(altijd mis)", overtredingen[0])


class GegevenEenVervallenTerm(unittest.TestCase):

    def setUp(self):
        self.repo = Repo()
        self.addCleanup(self.repo.opruimen)
        self.regel = check_adr.term_ontbreekt(
            check_adr.re.compile(r"opaque[\s-]+sleutel", check_adr.re.I),
            {"Referentiemateriaal/adr/0026-besluit.md"})

    def test_wanneer_de_term_in_een_document_staat_dan_volgt_een_melding(self):
        self.repo.schrijf("Koppelvlakspecificaties/x.md", "Leeruitkomsten als Opaque sleutels.\n")
        self.assertEqual(1, len(self.regel(self.repo.wortel)))

    def test_wanneer_de_term_alleen_in_het_besluit_zelf_staat_dan_volgt_geen_melding(self):
        self.repo.schrijf("Referentiemateriaal/adr/0026-besluit.md", "\"Opaque sleutel\" verdwijnt.\n")
        self.assertEqual([], self.regel(self.repo.wortel))

    def test_wanneer_de_term_in_een_vervallen_besluit_staat_dan_volgt_geen_melding(self):
        self.repo.schrijf("Referentiemateriaal/adr/0023-besluit.md",
                          VERVALLEN_TEKST.replace("## Besluit\n\nx", "## Besluit\n\nOpaque sleutels."))
        self.assertEqual([], self.regel(self.repo.wortel))

    def test_wanneer_de_term_in_een_actief_besluit_staat_dan_volgt_een_melding(self):
        self.repo.schrijf("Referentiemateriaal/adr/0023-besluit.md",
                          ADR_TEKST.replace("## Besluit\n\nx", "## Besluit\n\nOpaque sleutels."))
        self.assertEqual(1, len(self.regel(self.repo.wortel)))

    def test_wanneer_de_term_in_node_modules_staat_dan_volgt_geen_melding(self):
        self.repo.schrijf("node_modules/pakket/README.md", "opaque sleutel\n")
        self.assertEqual([], self.regel(self.repo.wortel))


class GegevenDeStudielast(unittest.TestCase):
    """ADR 0004 en 0037."""

    SCHEMAS = "Informatie-en-gegevensmodellen/schemas"

    def setUp(self):
        self.repo = Repo()
        self.addCleanup(self.repo.opruimen)
        self.repo.json(f"{self.SCHEMAS}/volume.json", {"properties": {"unit": {"enum": ["SBU", "EC"]}}})
        self.repo.json(f"{self.SCHEMAS}/education-specification.json", {"properties": {"educationSpecifications": {
            "items": {"required": ["id", "studyLoad"], "properties": {"studyLoad": {"$ref": "./volume.json"}}}}}})
        self.repo.json(f"{self.SCHEMAS}/manifest-item.json",
                       {"properties": {"relation": {"enum": ["onderdeel", "variant", "referentie"]}}})

    def payload(self, ouder_last, delen):
        specs = [{"id": "p", "naam": "Programma", "studielast": ouder_last,
                  "manifest": [{"specificatieId": f"k{i}", "relatie": rel} for i, (rel, _) in enumerate(delen)]}]
        specs += [{"id": f"k{i}", "naam": f"Deel {i}", "studielast": last} for i, (_, last) in enumerate(delen)]
        self.repo.schrijf("Informatie-en-gegevensmodellen/voorbeeldpayloads.md",
                          "# Voorbeelden\n\n```json\n" + json.dumps({"onderwijsspecificaties": specs}) + "\n```\n")

    def test_wanneer_de_schemas_sbu_en_ec_dragen_dan_volgt_geen_melding(self):
        self.assertEqual([], check_adr.studielast_in_sbu_of_ec(self.repo.wortel))

    def test_wanneer_ec_als_eenheid_ontbreekt_dan_volgt_een_melding(self):
        self.repo.json(f"{self.SCHEMAS}/volume.json", {"properties": {"unit": {"enum": ["SBU"]}}})
        self.assertEqual(1, len(check_adr.studielast_in_sbu_of_ec(self.repo.wortel)))

    def test_wanneer_een_studielast_een_eigen_vorm_heeft_dan_volgt_een_melding(self):
        self.repo.json(f"{self.SCHEMAS}/education-design.json",
                       {"properties": {"studyLoad": {"type": "number"}}})
        meldingen = check_adr.studielast_in_sbu_of_ec(self.repo.wortel)
        self.assertEqual(1, len(meldingen))
        self.assertIn("education-design.json", meldingen[0])

    def test_wanneer_de_studielast_niet_verplicht_is_dan_volgt_een_melding(self):
        self.repo.json(f"{self.SCHEMAS}/education-specification.json", {"properties": {"educationSpecifications": {
            "items": {"required": ["id"], "properties": {"studyLoad": {"$ref": "./volume.json"}}}}}})
        self.assertEqual(1, len(check_adr.studielast_in_sbu_of_ec(self.repo.wortel)))

    def test_wanneer_de_onderdelen_optellen_tot_de_ouder_dan_volgt_geen_melding(self):
        self.payload({"waarde": 60, "eenheid": "EC"},
                     [("onderdeel", {"waarde": 30, "eenheid": "EC"}), ("onderdeel", {"waarde": 30, "eenheid": "EC"})])
        self.assertEqual([], check_adr.aggregatie_invariant(self.repo.wortel))

    def test_wanneer_de_onderdelen_niet_optellen_tot_de_ouder_dan_volgt_een_melding(self):
        self.payload({"waarde": 60, "eenheid": "EC"},
                     [("onderdeel", {"waarde": 30, "eenheid": "EC"}), ("onderdeel", {"waarde": 15, "eenheid": "EC"})])
        meldingen = check_adr.aggregatie_invariant(self.repo.wortel)
        self.assertEqual(1, len(meldingen))
        self.assertIn("tellen op tot 45", meldingen[0])

    def test_wanneer_varianten_elk_de_volle_omvang_dragen_dan_volgt_geen_melding(self):
        self.payload({"waarde": 4800, "eenheid": "SBU"},
                     [("variant", {"waarde": 4800, "eenheid": "SBU"}), ("variant", {"waarde": 4800, "eenheid": "SBU"})])
        self.assertEqual([], check_adr.aggregatie_invariant(self.repo.wortel))

    def test_wanneer_eenheden_door_elkaar_lopen_dan_volgt_een_melding(self):
        self.payload({"waarde": 60, "eenheid": "EC"},
                     [("onderdeel", {"waarde": 30, "eenheid": "EC"}), ("onderdeel", {"waarde": 30, "eenheid": "SBU"})])
        self.assertEqual(1, len(check_adr.aggregatie_invariant(self.repo.wortel)))

    def test_wanneer_de_relatie_variant_ontbreekt_in_het_manifest_schema_dan_volgt_een_melding(self):
        self.repo.json(f"{self.SCHEMAS}/manifest-item.json", {"properties": {"relation": {"enum": ["onderdeel"]}}})
        self.payload({"waarde": 1, "eenheid": "EC"}, [("onderdeel", {"waarde": 1, "eenheid": "EC"})])
        self.assertEqual(1, len(check_adr.aggregatie_invariant(self.repo.wortel)))


class GegevenHetInformatiemodel(unittest.TestCase):
    """ADR 0043."""

    def setUp(self):
        self.repo = Repo()
        self.addCleanup(self.repo.opruimen)

    def model(self, relaties):
        namen = {n for r in relaties for n in (r[0], r[1])}
        self.repo.json("Informatie-en-gegevensmodellen/informatiemodel.json", {
            "objecttypen": [{"naam": n} for n in sorted(namen)],
            "relaties": [{"soort": "Association", "van": v, "naar": n, "label": None} for v, n in relaties],
        })

    def test_wanneer_de_verbintenis_aan_haar_aanbod_hangt_dan_volgt_geen_melding(self):
        self.model([("Minor aanbod", "Minor aanbod verbintenis"), ("Inschrijving", "Minor aanbod verbintenis")])
        self.assertEqual([], check_adr.verbintenis_bij_aanbod(self.repo.wortel))

    def test_wanneer_de_verbintenis_aan_een_specificatie_hangt_dan_volgt_een_melding(self):
        self.model([("Minor aanbod", "Minor aanbod verbintenis"), ("Minor specificatie", "Minor aanbod verbintenis")])
        meldingen = check_adr.verbintenis_bij_aanbod(self.repo.wortel)
        self.assertEqual(1, len(meldingen))
        self.assertIn("Minor specificatie", meldingen[0])

    def test_wanneer_de_verbintenis_niet_aan_haar_aanbod_hangt_dan_volgt_een_melding(self):
        self.model([("Inschrijving", "Minor aanbod verbintenis")])
        self.assertEqual(1, len(check_adr.verbintenis_bij_aanbod(self.repo.wortel)))


class GegevenHetEigenaarschap(unittest.TestCase):
    """ADR 0048 tot en met 0061, meta#635. BE-1: maker en beheerder per objecttype; BE-2: een afwijking valt op."""

    def setUp(self):
        self.repo = Repo()
        self.addCleanup(self.repo.opruimen)
        # Given: een informatiemodel met een specificatie, resultaten en een resultaatstructuur
        self.repo.json("Informatie-en-gegevensmodellen/informatiemodel.json", {
            "objecttypen": [
                {"naam": "Leeronderdeel specificatie", "kolom": "Onderwijsspecificatie"},
                {"naam": "Les specificatie", "kolom": "Onderwijsspecificatie"},
                {"naam": "Opleiding resultaat", "kolom": "Onderwijsresultaat"},
                {"naam": "Onderwijseenheid resultaat", "kolom": "Onderwijsresultaat"},
                {"naam": "Aanwezigheid", "kolom": "Onderwijsresultaat"},
                {"naam": "Summatieve resultaat structuur", "kolom": "Resultaatstructuur"},
                {"naam": "Aanmelding", "kolom": None},
            ],
            "relaties": [{"soort": "Aggregation", "van": "Leeronderdeel specificatie", "naar": "Les specificatie", "label": None}],
        })

    def eigenaarschap(self, objecttypen, **rest):
        self.repo.json("Informatie-en-gegevensmodellen/eigenaarschap.json", {
            "componenten": {"CO": "", "OC": "", "SVS": "", "KRS": "", "LMS": ""}, "objecttypen": objecttypen, **rest,
        })

    def test_be1_given_known_maker_and_manager_when_checked_then_no_finding(self):
        # Given
        self.eigenaarschap({"Les specificatie": {"maker": "LMS", "beheerder": "LMS", "besluit": "0051"}})
        # When
        meldingen = check_adr.rollen_geldig(self.repo.wortel)
        # Then
        self.assertEqual([], meldingen)

    def test_be1_given_the_old_term_owner_when_checked_then_findings_name_it(self):
        self.eigenaarschap({"Les specificatie": {"bezitter": "LMS"}})
        meldingen = check_adr.rollen_geldig(self.repo.wortel)
        self.assertTrue(any("bezitter" in m for m in meldingen))
        self.assertTrue(any("geen beheerder" in m for m in meldingen))

    def test_be1_given_an_unknown_component_when_checked_then_one_finding(self):
        self.eigenaarschap({"Les specificatie": {"maker": "XYZ", "beheerder": "LMS"}})
        self.assertEqual(1, len(check_adr.rollen_geldig(self.repo.wortel)))

    def test_be2_given_another_manager_when_checked_then_one_finding(self):
        self.eigenaarschap({"Leeronderdeel specificatie": {"maker": "CO", "beheerder": "OC"}})
        meldingen = check_adr.rol_is(("Leeronderdeel specificatie",), maker="CO", beheerder="CO")(self.repo.wortel)
        self.assertEqual(1, len(meldingen))
        self.assertIn("beheerder OC", meldingen[0])

    def test_be2_given_an_unknown_objecttype_when_checked_then_a_finding_names_it(self):
        self.eigenaarschap({})
        meldingen = check_adr.rol_is(("Onbekend",), beheerder="CO")(self.repo.wortel)
        self.assertTrue(any("bestaat niet" in m for m in meldingen))

    def test_be2_given_svs_manages_results_except_attendance_when_checked_then_no_finding(self):
        self.eigenaarschap({
            "Opleiding resultaat": {"maker": None, "beheerder": "SVS"},
            "Onderwijseenheid resultaat": {"maker": None, "beheerder": "SVS"},
        })
        self.assertEqual([], check_adr.svs_beheert_resultaten(self.repo.wortel))

    def test_be2_given_svs_makes_a_result_structure_when_checked_then_one_finding(self):
        self.eigenaarschap({"Summatieve resultaat structuur": {"maker": "SVS", "beheerder": "CO"}})
        regel = check_adr.niet_in_familie("SVS", {"Resultaatstructuur"}, "0053")
        self.assertEqual(1, len(regel(self.repo.wortel)))

    def test_be2_given_the_catalogue_manages_a_specification_when_checked_then_one_finding(self):
        self.eigenaarschap({"Leeronderdeel specificatie": {"maker": "CO", "beheerder": "OC"}})
        regel = check_adr.niet_in_familie("OC", {"Onderwijsspecificatie", "Resultaatstructuur"}, "0059")
        self.assertEqual(1, len(regel(self.repo.wortel)))

    def test_be2_given_no_relation_from_learning_component_to_lesson_when_checked_then_one_finding(self):
        model = json.loads((self.repo.wortel / "Informatie-en-gegevensmodellen/informatiemodel.json").read_text())
        model["relaties"] = []
        self.repo.json("Informatie-en-gegevensmodellen/informatiemodel.json", model)
        self.assertEqual(1, len(check_adr.les_aan_leeronderdeel(self.repo.wortel)))

    def test_be2_given_krs_manages_a_lesson_enrolment_when_checked_then_one_finding(self):
        self.eigenaarschap({"Lesgelegenheid verbintenis": {"maker": "KRS", "beheerder": "KRS"}})
        self.assertEqual(1, len(check_adr.krs_niet_onder_onderwijseenheid(self.repo.wortel)))

    def test_be2_given_the_steps_out_of_order_when_checked_then_one_finding(self):
        self.eigenaarschap({}, onderwijsaanbod=[{"stap": "gepland", "maker": "PLAN"}, {"stap": "grofmazig", "maker": "OC"}])
        regel = check_adr.volgorde_is("onderwijsaanbod", ("stap", "maker"), [("grofmazig", "OC"), ("gepland", "PLAN")])
        self.assertEqual(1, len(regel(self.repo.wortel)))

    def test_be2_given_a_phase_on_an_unknown_objecttype_when_checked_then_one_finding(self):
        self.eigenaarschap({}, onderwijsverbintenis=[
            {"fase": "aanmelding", "objecttype": "Aanmeldingen", "maker": "AANMELD", "beheerder": "KRS"}])
        regel = check_adr.volgorde_is("onderwijsverbintenis", ("fase", "maker", "beheerder"), [("aanmelding", "AANMELD", "KRS")])
        self.assertEqual(1, len(regel(self.repo.wortel)))

    def test_be1_given_svs_manages_an_assessment_when_checked_then_it_is_not_required(self):
        # Given: een beoordeling bij het LMS en een vastgesteld resultaat bij het SVS
        model = json.loads((self.repo.wortel / "Informatie-en-gegevensmodellen/informatiemodel.json").read_text())
        model["objecttypen"].append({"naam": "Formatieve beoordeling", "kolom": "Onderwijsresultaat"})
        self.repo.json("Informatie-en-gegevensmodellen/informatiemodel.json", model)
        self.eigenaarschap({
            "Opleiding resultaat": {"maker": None, "beheerder": "SVS"},
            "Onderwijseenheid resultaat": {"maker": None, "beheerder": "SVS"},
            "Formatieve beoordeling": {"maker": "LMS", "beheerder": "LMS"},
        })
        # When
        meldingen = check_adr.svs_beheert_resultaten(self.repo.wortel)
        # Then
        self.assertEqual([], meldingen)

    def test_be2_given_an_assessment_fixed_in_the_lms_when_checked_then_one_finding(self):
        self.eigenaarschap({}, formatief_resultaat=[
            {"stap": "beoordeling", "maker": "LMS", "beheerder": "LMS"},
            {"stap": "vastgesteld", "maker": "LMS", "beheerder": "LMS"}])
        regel = check_adr.volgorde_is("formatief_resultaat", ("stap", "maker", "beheerder"),
                                      [("beoordeling", "LMS", "LMS"), ("vastgesteld", "SVS", "SVS")])
        self.assertEqual(1, len(regel(self.repo.wortel)))

    def test_be2_given_both_completion_flows_when_checked_then_no_finding(self):
        stroom = {"van": "SVS", "naar": "KRS", "doel": "diplomering en certificering"}
        self.eigenaarschap({}, stromen=[{**stroom, "objecttype": n} for n in check_adr.AFRONDING])
        self.assertEqual([], check_adr.afronding_naar_krs(self.repo.wortel))

    def test_be2_given_only_the_programme_completion_flow_when_checked_then_one_finding(self):
        self.eigenaarschap({}, stromen=[{"van": "SVS", "naar": "KRS", "objecttype": "Opleiding resultaat",
                                         "doel": "diplomering en certificering"}])
        self.assertEqual(1, len(check_adr.afronding_naar_krs(self.repo.wortel)))

    def test_be2_given_another_manager_for_a_result_when_checked_then_one_finding(self):
        # Given: een vastgesteld resultaat met het LMS als beheerder
        self.eigenaarschap({
            "Opleiding resultaat": {"maker": None, "beheerder": "LMS"},
            "Onderwijseenheid resultaat": {"maker": None, "beheerder": "SVS"},
        })
        # When
        meldingen = check_adr.svs_beheert_resultaten(self.repo.wortel)
        # Then
        self.assertEqual(1, len(meldingen))
        self.assertIn("Opleiding resultaat", meldingen[0])

    def test_be2_given_the_catalogue_manages_an_exam_plan_without_family_when_checked_then_one_finding(self):
        # Given: een objecttype zonder familie, uit besluit 0050, met de catalogus als beheerder
        self.eigenaarschap({"Examenplan": {"maker": "CO", "beheerder": "OC", "besluit": "0050"}})
        # When
        regel = check_adr.niet_in_familie("OC", {"Onderwijsspecificatie"}, "0059", frozenset({"0050"}))
        # Then
        self.assertEqual(1, len(regel(self.repo.wortel)))


class GegevenDePrincipes(unittest.TestCase):
    """ADR 0027."""

    def setUp(self):
        self.repo = Repo()
        self.addCleanup(self.repo.opruimen)
        koppen = "".join(f"### OKx-AP{n:02d} — Principe\n\n" for n in range(1, 15))
        self.repo.schrijf(check_adr.PRINCIPES, "# Principes\n\n" + koppen)

    def test_wanneer_de_reeks_doorloopt_tot_ap14_dan_volgt_geen_melding(self):
        self.assertEqual([], check_adr.principes_genummerd(self.repo.wortel))

    def test_wanneer_ap14_ontbreekt_dan_volgt_een_melding(self):
        tekst = (self.repo.wortel / check_adr.PRINCIPES).read_text(encoding="utf-8")
        self.repo.schrijf(check_adr.PRINCIPES, tekst.replace("OKx-AP14", "Ander principe"))
        self.assertEqual(1, len(check_adr.principes_genummerd(self.repo.wortel)))

    def test_wanneer_een_document_een_oud_ap_nummer_noemt_dan_volgt_een_melding(self):
        self.repo.schrijf("Algemeen/uitgangspunten.md", "Volgt OKx-AP04 en AP17.\n")
        meldingen = check_adr.ap_vermeldingen_bestaan(self.repo.wortel)
        self.assertEqual(1, len(meldingen))
        self.assertIn("AP17", meldingen[0])

    def test_wanneer_een_vervallen_besluit_oude_nummers_noemt_dan_volgt_geen_melding(self):
        self.repo.schrijf("Referentiemateriaal/adr/0024-consolidatie.md",
                          VERVALLEN_TEKST.replace("## Besluit\n\nx", "## Besluit\n\nAP17 gaat op in AP13."))
        self.assertEqual([], check_adr.ap_vermeldingen_bestaan(self.repo.wortel))

    def test_wanneer_een_actief_besluit_oude_nummers_noemt_dan_volgt_een_melding(self):
        self.repo.schrijf("Referentiemateriaal/adr/0024-consolidatie.md",
                          ADR_TEKST.replace("## Besluit\n\nx", "## Besluit\n\nAP17 gaat op in AP13."))
        self.assertEqual(1, len(check_adr.ap_vermeldingen_bestaan(self.repo.wortel)))


class GegevenDeRequirementsboom(unittest.TestCase):
    """ADR 0025."""

    def setUp(self):
        self.repo = Repo()
        self.addCleanup(self.repo.opruimen)
        boom = check_adr.REQUIREMENTSBOOM
        for naam in ("README.md", "opdracht.md"):
            self.repo.schrijf(f"{boom}/{naam}", "# Laag\n")
        for naam in ("epics.md", "features.md", "stories.md"):
            self.repo.schrijf(f"{boom}/{naam}", "# Laag\n\n| Id | Naam | Bron |\n|---|---|---|\n| x-1 | Iets | ADR 0025 |\n")
        self.repo.schrijf("scripts/validate-requirementsboom-navigatie.py", "")
        self.repo.schrijf(".github/workflows/validatie.yml",
                          "run: python3 scripts/validate-requirementsboom-navigatie.py\n")

    def test_wanneer_elke_rij_een_bron_draagt_dan_volgt_geen_melding(self):
        self.assertEqual([], check_adr.requirementsboom_gelaagd_met_bron(self.repo.wortel))

    def test_wanneer_een_rij_geen_bron_draagt_dan_volgt_een_melding(self):
        self.repo.schrijf(f"{check_adr.REQUIREMENTSBOOM}/stories.md",
                          "| Id | Naam | Bron |\n|---|---|---|\n| s-1 | Iets |  |\n")
        meldingen = check_adr.requirementsboom_gelaagd_met_bron(self.repo.wortel)
        self.assertEqual(1, len(meldingen))
        self.assertIn("stories.md:3  rij zonder bron", meldingen[0])

    def test_wanneer_een_laag_ontbreekt_dan_volgt_een_melding(self):
        (self.repo.wortel / check_adr.REQUIREMENTSBOOM / "epics.md").unlink()
        self.assertEqual(1, len(check_adr.requirementsboom_gelaagd_met_bron(self.repo.wortel)))

    def test_wanneer_de_ci_de_navigatiecontrole_draait_dan_volgt_geen_melding(self):
        self.assertEqual([], check_adr.navigatiecontrole_in_ci(self.repo.wortel))

    def test_wanneer_de_ci_de_navigatiecontrole_niet_draait_dan_volgt_een_melding(self):
        self.repo.schrijf(".github/workflows/validatie.yml", "run: python3 scripts/check-links.py\n")
        self.assertEqual(1, len(check_adr.navigatiecontrole_in_ci(self.repo.wortel)))


class GegevenDeComponentenEnKoppelingen(unittest.TestCase):
    """ADR 0005, 0014 en 0021."""

    def setUp(self):
        self.repo = Repo()
        self.addCleanup(self.repo.opruimen)
        self.repo.schrijf("Algemeen/src/likec4-model/componenten.c4",
                          "model {\n  sis = systeem 'Studentinformatiesysteem' {\n  }\n"
                          "  sks = systeem 'Studentkeuzesysteem' {\n  }\n}\n")
        for pagina in ("studentkeuzesysteem.md", "studentinformatiesysteem.md"):
            self.repo.schrijf(f"Algemeen/Applicatiecomponenten/{pagina}", "# Component\n")

    def test_wanneer_sks_en_sis_elk_een_systeem_zijn_dan_volgt_geen_melding(self):
        self.assertEqual([], check_adr.sks_en_sis_gescheiden(self.repo.wortel))

    def test_wanneer_het_sks_geen_eigen_systeem_is_dan_volgt_een_melding(self):
        self.repo.schrijf("Algemeen/src/likec4-model/componenten.c4",
                          "model {\n  sis = systeem 'Studentinformatiesysteem' {\n    sks = module 'Keuze'\n  }\n}\n")
        meldingen = check_adr.sks_en_sis_gescheiden(self.repo.wortel)
        self.assertEqual(1, len(meldingen))
        self.assertIn("'sks'", meldingen[0])

    def test_wanneer_een_koppelingpagina_koppeling_heet_dan_volgt_geen_melding(self):
        self.repo.schrijf("Koppelvlakspecificaties/keten/Koppelingen/aanbod-ophalen.md", "# Aanbod ophalen\n")
        self.assertEqual([], check_adr.koppelingpagina_heet_geen_koppelvlak(self.repo.wortel))

    def test_wanneer_een_koppelingpagina_koppelvlak_heet_dan_volgt_een_melding(self):
        self.repo.schrijf("Koppelvlakspecificaties/keten/Koppelingen/aanbod-ophalen.md",
                          "# Koppelvlakspecificatie aanbod ophalen\n")
        self.assertEqual(1, len(check_adr.koppelingpagina_heet_geen_koppelvlak(self.repo.wortel)))


class GegevenDeRepositoryZelf(unittest.TestCase):
    """Het register dekt precies de actieve besluiten die er zijn."""

    def test_wanneer_het_register_wordt_gelezen_dan_dekt_het_elk_besluit(self):
        root = pathlib.Path(SCRIPTS).parent
        self.assertEqual([], check_adr.register_volledig(root, check_adr.REGISTER))


if __name__ == "__main__":
    unittest.main()
