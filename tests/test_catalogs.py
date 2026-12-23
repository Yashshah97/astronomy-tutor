import unittest
from astronomy_tutor import catalogs

class TestCatalogs(unittest.TestCase):

    def test_star_catalog_init(self):
        catalog = catalogs.StarCatalog("My Catalog")
        self.assertEqual(catalog.name, "My Catalog")

    def test_hipparcos_catalog_init(self):
        catalog = catalogs.HipparcosCatalog()
        self.assertEqual(catalog.name, "Hipparcos")

    def test_tycho_catalog_init(self):
        catalog = catalogs.TychoCatalog()
        self.assertEqual(catalog.name, "Tycho")

    def test_star_catalog_get_stars(self):
        with self.assertRaises(NotImplementedError):
            catalogs.StarCatalog("Test").get_stars()

    def test_hipparcos_catalog_get_stars(self):
        catalog = catalogs.HipparcosCatalog()
        stars = catalog.get_stars()
        self.assertEqual(len(stars), 2)
        self.assertIsInstance(stars[0], dict)

    def test_tycho_catalog_get_stars(self):
        catalog = catalogs.TychoCatalog()
        stars = catalog.get_stars()
        self.assertEqual(len(stars), 2)
        self.assertIsInstance(stars[0], dict)


if __name__ == "__main__":
    unittest.main()
