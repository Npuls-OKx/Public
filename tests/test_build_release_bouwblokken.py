#!/usr/bin/env python3
"""Testgevallen voor het weglaten van bouwblokken buiten de release in scripts/build-release.py.

Elke interactieketen is een eigen releasepakket, maar de documenten die elke keten deelt
noemen de koppelingen en koppelvlakdiensten van alle ketens. In de release van één keten
horen alleen de hare. Een tabelrij of lijstitem dat uitsluitend naar een bouwblok buiten
de release wijst, valt weg; de bron blijft volledig.

Volgt de given-when-then-conventie.

Gebruik: python3 -m unittest discover -s tests -v
"""
import importlib.util
import os
import pathlib
import tempfile
import unittest

SCRIPT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                      "scripts", "build-release.py")
spec = importlib.util.spec_from_file_location("build_release", SCRIPT)
build_release = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build_release)

# Het document dat gefilterd wordt staat, zoals een gedeeld document, buiten de pakketmap.
DOC = "../algemeen/overzicht.md"
PADEN = ["Koppelingen/eigen.md", "Koppelvlakdiensten/eigen-aanbieder.md", DOC]


def filter_(inhoud: str) -> tuple:
    """De when-stap: filter de inhoud voor een pakket dat alleen PADEN bevat."""
    wortel = pathlib.Path(tempfile.mkdtemp(prefix="okx-test-"))
    pakket = wortel / "keten"
    pakket.mkdir()
    in_release = {build_release.sleutel_van(os.path.join(str(pakket.resolve()), p))
                  for p in PADEN}
    return build_release.zonder_bouwblokken_buiten_release(inhoud, DOC, pakket, in_release)


EIGEN = "[Eigen](../keten/Koppelingen/eigen.md)"
VREEMD = "[Vreemd](../ander/Koppelingen/vreemd.md)"
VREEMDE_DIENST = "[Vreemde dienst](../ander/Koppelvlakdiensten/vreemd-afnemer.md)"


class TabelTest(unittest.TestCase):

    def test_given_row_pointing_only_outside_when_filtered_then_dropped(self):
        # Given: een tabel met een rij voor een koppeling van een andere keten
        inhoud = f"| Koppeling | Rol |\n|---|---|\n| {EIGEN} | Aanbieder |\n| {VREEMD} | Afnemer |\n"
        # When: de inhoud wordt gefilterd
        uit, weggelaten, leeg = filter_(inhoud)
        # Then: alleen de rij van de eigen koppeling blijft
        self.assertIn(EIGEN, uit)
        self.assertNotIn(VREEMD, uit)
        self.assertEqual((1, 0), (weggelaten, leeg))

    def test_given_row_pointing_inside_and_outside_when_filtered_then_kept(self):
        # Given: een rij die naar een eigen en een vreemde koppeling wijst
        inhoud = f"| Koppelingen |\n|---|\n| {EIGEN}, {VREEMD} |\n"
        # When: de inhoud wordt gefilterd
        uit, weggelaten, _ = filter_(inhoud)
        # Then: de rij blijft, want zij gaat ook over deze release
        self.assertIn(VREEMD, uit)
        self.assertEqual(0, weggelaten)

    def test_given_table_with_only_outside_rows_when_filtered_then_replaced_by_none_line(self):
        # Given: een tabel onder een kop, waarvan geen rij over deze release gaat
        inhoud = f"## Toegepast in\n\n| Koppeling |\n|---|\n| {VREEMD} |\n| {VREEMDE_DIENST} |\n\nSlot.\n"
        # When: de inhoud wordt gefilterd
        uit, weggelaten, leeg = filter_(inhoud)
        # Then: de tabel maakt plaats voor een regel dat er in deze release niets is
        self.assertEqual(f"## Toegepast in\n\n{build_release.GEEN_IN_RELEASE}\n\nSlot.\n", uit)
        self.assertEqual((2, 1), (weggelaten, leeg))

    def test_given_row_linking_to_folder_readme_when_filtered_then_kept(self):
        # Given: een rij die naar het overzicht van een map wijst, geen bouwblok
        inhoud = "| Waar |\n|---|\n| [Overzicht](../ander/Koppelingen/README.md) |\n"
        # When: de inhoud wordt gefilterd
        uit, weggelaten, _ = filter_(inhoud)
        # Then: de rij blijft
        self.assertIn("README.md", uit)
        self.assertEqual(0, weggelaten)


class LijstTest(unittest.TestCase):

    def test_given_list_item_pointing_outside_when_filtered_then_dropped_with_continuation(self):
        # Given: een lijst met een vreemd item dat een ingesprongen vervolgregel heeft
        inhoud = f"Gebruikt in:\n\n- {EIGEN}\n- {VREEMD}\n  met een toelichting\n- {VREEMDE_DIENST}\n\nDaarna.\n"
        # When: de inhoud wordt gefilterd
        uit, weggelaten, _ = filter_(inhoud)
        # Then: alleen het eigen item blijft, de vervolgregel verdwijnt mee
        self.assertEqual(f"Gebruikt in:\n\n- {EIGEN}\n\nDaarna.\n", uit)
        self.assertEqual(2, weggelaten)

    def test_given_link_in_prose_when_filtered_then_untouched(self):
        # Given: een verwijzing in lopende tekst, geen rij of item
        inhoud = f"Zie ook {VREEMD} voor de andere keten.\n"
        # When: de inhoud wordt gefilterd
        uit, weggelaten, _ = filter_(inhoud)
        # Then: de tekst blijft zoals hij was
        self.assertEqual(inhoud, uit)
        self.assertEqual(0, weggelaten)

    def test_given_outside_link_in_code_block_when_filtered_then_untouched(self):
        # Given: een codeblok met iets dat op een lijstitem lijkt
        inhoud = f"```\n- {VREEMD}\n```\n"
        # When: de inhoud wordt gefilterd
        uit, weggelaten, _ = filter_(inhoud)
        # Then: het codeblok blijft
        self.assertEqual(inhoud, uit)
        self.assertEqual(0, weggelaten)


class KoppelingTest(unittest.TestCase):
    """Een koppeling zelf wordt niet gefilterd; wat zij buiten de release noemt, wordt gemeld."""

    def test_given_koppeling_and_overview_paths_when_classified_then_only_koppeling_true(self):
        # Given: een koppeling, het overzicht van de map, en een dienst
        # When / Then: alleen het document in een map Koppelingen, niet de README, is een koppeling
        self.assertTrue(build_release.is_koppeling("../../Algemeen/Koppelingen/reconciliatie.md"))
        self.assertFalse(build_release.is_koppeling("../../Algemeen/Koppelingen/README.md"))
        self.assertFalse(build_release.is_koppeling("Koppelvlakdiensten/eigen-aanbieder.md"))

    def test_given_koppeling_using_outside_dienst_when_scanned_then_reported_once(self):
        # Given: een koppeling die twee keer naar een dienst buiten de release wijst
        wortel = pathlib.Path(tempfile.mkdtemp(prefix="okx-test-"))
        pakket = wortel / "keten"
        pakket.mkdir()
        doc = "Koppelingen/eigen.md"
        in_release = {build_release.sleutel_van(os.path.join(str(pakket.resolve()), p))
                      for p in PADEN}
        inhoud = ("| Diensten |\n|---|\n| [d](../../ander/Koppelvlakdiensten/vreemd-aanbieder.md) |\n\n"
                  "- [d](../../ander/Koppelvlakdiensten/vreemd-aanbieder.md)\n"
                  "- [eigen](../Koppelvlakdiensten/eigen-aanbieder.md)\n")
        # When: de koppeling wordt nagelopen
        buiten = build_release.bouwblokken_buiten_release(inhoud, doc, pakket, in_release)
        # Then: de vreemde dienst staat er één keer in, als pad vanaf de pakketmap
        self.assertEqual(["../ander/Koppelvlakdiensten/vreemd-aanbieder.md"], buiten)


class VolledigTest(unittest.TestCase):

    def test_given_section_marked_complete_when_listed_then_its_documents_returned(self):
        # Given: een manifest met een volledige en een gewone sectie
        documenten = [
            "README.md",
            {"sectie": "Boom", "volledig": True, "inleiding": "boom/README.md",
             "documenten": ["boom/stories.md"]},
            {"sectie": "Koppelingen", "documenten": ["Koppelingen/eigen.md"]},
        ]
        # When: de volledige documenten worden bepaald
        volledig = build_release.volledige_paden(documenten)
        # Then: alleen de inleiding en documenten van de volledige sectie
        self.assertEqual({"boom/README.md", "boom/stories.md"}, volledig)


if __name__ == "__main__":
    unittest.main()
