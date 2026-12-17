#!/usr/bin/env python3
"""Testgevallen voor `meeleveren` in scripts/build-release.py.

Een manifest kan bestanden noemen die als bestand met de release meegaan, zoals het
LikeC4-model. De pakketten per interactieketen delen dat model buiten hun eigen map, dus het
pad mag buiten de pakketmap wijzen. De naam in de zip mag dan geen `../` dragen.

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


def repository() -> pathlib.Path:
    """Een pakketmap per keten, met het gedeelde model buiten die map."""
    wortel = pathlib.Path(tempfile.mkdtemp(prefix="okx-test-"))
    model = wortel / "src" / "model"
    model.mkdir(parents=True)
    (model / "a.c4").write_text("model {}\n", encoding="utf-8")
    (model / "views").mkdir()
    (model / "views" / "b.c4").write_text("views {}\n", encoding="utf-8")
    pakket = wortel / "keten"
    pakket.mkdir()
    (pakket / "eigen.txt").write_text("x\n", encoding="utf-8")
    return pakket


class MeeleverIngangenTest(unittest.TestCase):

    def test_given_folder_outside_package_when_listed_then_names_without_parent_steps(self):
        # Given: een map een niveau boven de pakketmap
        pakket = repository()
        manifest = {"meeleveren": ["../src/model"]}
        # When: de ingangen voor de zip worden bepaald
        namen = [naam for _, naam in build_release.meelever_ingangen(pakket, manifest, [])]
        # Then: elk bestand staat erin, onder zijn pad zonder ../
        self.assertEqual(["src/model/a.c4", "src/model/views/b.c4"], namen)

    def test_given_file_inside_package_when_listed_then_name_unchanged(self):
        # Given: een los bestand in de pakketmap zelf
        pakket = repository()
        manifest = {"meeleveren": ["eigen.txt"]}
        # When: de ingangen voor de zip worden bepaald
        ingangen = build_release.meelever_ingangen(pakket, manifest, [])
        # Then: de naam is het pad zoals het manifest het noemt
        self.assertEqual(["eigen.txt"], [naam for _, naam in ingangen])
        self.assertTrue(ingangen[0][0].is_file())

    def test_given_manifest_document_in_folder_when_listed_then_skipped(self):
        # Given: een bestand in de map dat ook als document in het manifest staat
        pakket = repository()
        manifest = {"meeleveren": ["../src/model"]}
        # When: de ingangen worden bepaald met dat document onder de paden
        namen = [naam for _, naam in build_release.meelever_ingangen(
            pakket, manifest, ["../src/model/a.c4"])]
        # Then: het gaat niet nog eens als bronbestand mee
        self.assertEqual(["src/model/views/b.c4"], namen)


if __name__ == "__main__":
    unittest.main()
