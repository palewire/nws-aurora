#! /usr/bin/env python
"""Tests that download live data from NOAA and check the parsers still work."""

import unittest

from nws_aurora import get_forecast, get_grid, get_images, get_latest_image


class NwsAuroraTest(unittest.TestCase):
    """Check each public function against the live NOAA feeds."""

    def test_images(self) -> None:
        """Download the image lists for both poles."""
        get_images("north")
        get_images("south")

    def test_latest_image(self) -> None:
        """Build the latest image URL for both poles."""
        get_latest_image("north")
        get_latest_image("south")

    def test_grid(self) -> None:
        """Download the gridded data."""
        get_grid()

    def test_forecast(self) -> None:
        """Download the short term forecast."""
        get_forecast()


if __name__ == "__main__":
    unittest.main()
