#!/usr/bin/env python3
"""Testgevallen voor de datum en status van een ADR in check-conventies.py.

Een gereleased document draagt geen metadatakop: auteur, datum en status komen
uit de git-historie. Een ADR is de uitzondering: het draagt een datum en een
status (actief, of vervallen met een reden), en scripts/check-adr.py bewaakt die
opbouw. check-conventies.py mag een ADR daar dus niet op afkeuren. Ander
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

    def test_wanneer_een_adr_actief_is_dan_volgt_geen_melding(self):
        adr = schrijf(self.wortel, "Referentiemateriaal/adr/0001-besluit.md",
                      "# Besluit\n\nDatum: 2026-01-01\n\nStatus: actief\n")
        self.assertEqual([], check_conventies.controleer(adr, self.wortel))

    def test_wanneer_een_adr_vervallen_is_dan_volgt_geen_melding(self):
        adr = schrijf(self.wortel, "Referentiemateriaal/adr/0001-besluit.md",
                      "# Besluit\n\nDatum: 2026-01-01\n\nStatus: vervallen — vervangen door ADR 0002\n")
        self.assertEqual([], check_conventies.controleer(adr, self.wortel))

    def test_wanneer_ander_bronmateriaal_een_status_draagt_dan_volgt_geen_melding(self):
        principes = schrijf(self.wortel, "Referentiemateriaal/principes/principes.md",
                            "# Principes\n\n**Status:** Voorstel\n")
        self.assertEqual([], check_conventies.controleer(principes, self.wortel))


class GegevenEenGereleasdDocument(unittest.TestCase):

    def setUp(self):
        self.wortel = pathlib.Path(tempfile.mkdtemp(prefix="okx-test-"))

    def test_wanneer_het_een_status_draagt_dan_volgt_een_melding(self):
        document = schrijf(self.wortel, "Algemeen/document.md", "# Document\n\nStatus: Voorstel\n")
        meldingen = check_conventies.controleer(document, self.wortel)
        self.assertEqual(1, len(meldingen))
        self.assertTrue(meldingen[0].startswith("METADATAKOP"))


if __name__ == "__main__":
    unittest.main()
