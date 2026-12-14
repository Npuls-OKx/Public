#!/usr/bin/env python3
"""Testgevallen voor de regel dat een ADR geen status draagt.

Een ADR geldt zodra de review van zijn pull request is afgerond, en blijft gelden
tot het wordt verwijderd. Een statusregel zou dus alleen kunnen afwijken van wat
de repository al zegt. De datum mag blijven: die hoort bij het ADR-format. Ander
overgenomen bronmateriaal in `Referentiemateriaal/` behoudt de vorm van de bron.

Volgt de given-when-then-conventie.

Gebruik: python3 -m unittest discover -s tests -v
"""
import importlib.util
import os
import pathlib
import tempfile
import unittest

SCRIPTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts")

spec = importlib.util.spec_from_file_location("check_conventies", os.path.join(SCRIPTS, "check-conventies.py"))
check_conventies = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_conventies)


def schrijf(wortel: pathlib.Path, pad: str, inhoud: str) -> pathlib.Path:
    bestand = wortel / pad
    bestand.parent.mkdir(parents=True, exist_ok=True)
    bestand.write_text(inhoud, encoding="utf-8")
    return bestand


class GegevenHetReferentiemateriaal(unittest.TestCase):

    def setUp(self):
        self.wortel = pathlib.Path(tempfile.mkdtemp(prefix="okx-test-"))

    def test_wanneer_een_adr_een_status_draagt_dan_volgt_een_melding(self):
        adr = schrijf(self.wortel, "Referentiemateriaal/adr/0001-besluit.md",
                      "## Besluit\n\nStatus: Voorstel\n\nDatum: 2026-01-01\n")
        meldingen = check_conventies.controleer(adr, self.wortel)
        self.assertEqual(1, len(meldingen))
        self.assertTrue(meldingen[0].startswith("ADRSTATUS"))

    def test_wanneer_de_beslissingskop_een_status_draagt_dan_volgt_een_melding(self):
        adr = schrijf(self.wortel, "Referentiemateriaal/adr/0001-besluit.md",
                      "## Besluit\n\nDatum: 2026-01-01\n\n### Beslissing (concept)\n\nTekst.\n")
        meldingen = check_conventies.controleer(adr, self.wortel)
        self.assertEqual(1, len(meldingen))
        self.assertTrue(meldingen[0].startswith("ADRSTATUS"))

    def test_wanneer_de_beslissingskop_kaal_is_dan_volgt_geen_melding(self):
        adr = schrijf(self.wortel, "Referentiemateriaal/adr/0001-besluit.md",
                      "## Besluit\n\nDatum: 2026-01-01\n\n### Beslissing\n\nTekst.\n")
        self.assertEqual([], check_conventies.controleer(adr, self.wortel))

    def test_wanneer_een_adr_alleen_een_datum_draagt_dan_volgt_geen_melding(self):
        adr = schrijf(self.wortel, "Referentiemateriaal/adr/0001-besluit.md",
                      "## Besluit\n\nDatum: 2026-01-01\n")
        self.assertEqual([], check_conventies.controleer(adr, self.wortel))

    def test_wanneer_ander_bronmateriaal_een_status_draagt_dan_volgt_geen_melding(self):
        principes = schrijf(self.wortel, "Referentiemateriaal/principes/principes.md",
                            "# Principes\n\n**Status:** Voorstel\n")
        self.assertEqual([], check_conventies.controleer(principes, self.wortel))


if __name__ == "__main__":
    unittest.main()
