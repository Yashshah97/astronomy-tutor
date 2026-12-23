"""
Star catalog data models and retrieval.

This module defines classes for working with star catalogs, including a base class
for catalogs and specific implementations for the Hipparcos and Tycho catalogs.
"""

class StarCatalog:
    """Base class for star catalogs."""

    def __init__(self, name):
        """
        Initialize a star catalog instance.

        :param str name: Name of the catalog.
        """
        self.name = name

    def get_stars(self):
        """
        Retrieve stars from the catalog.

        :return list[dict]: List of dictionaries representing stars in the catalog.
        """
        raise NotImplementedError("Subclasses must implement this method")


class HipparcosCatalog(StarCatalog):
    """Hipparcos star catalog implementation."""

    def __init__(self, name="Hipparcos"):
        super().__init__(name)

    def get_stars(self):
        # Sample data for demonstration purposes
        return [
            {"id": 1, "ra": 12.5, "dec": 34.2},
            {"id": 2, "ra": 23.7, "dec": 45.9}
        ]


class TychoCatalog(StarCatalog):
    """Tycho star catalog implementation."""

    def __init__(self, name="Tycho"):
        super().__init__(name)

    def get_stars(self):
        # Sample data for demonstration purposes
        return [
            {"id": 3, "ra": 56.8, "dec": 78.1},
            {"id": 4, "ra": 90.2, "dec": 12.5}
        ]
