#! /usr/bin/env python
"""Tests that download live data from NOAA and check the parsers still work."""

import unittest
from unittest import mock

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

    def test_forecast_skips_half_written_line(self) -> None:
        """Ignore a last line that is missing a value."""
        header = "#\n" * 16
        rows = (
            "2026-12-26_15:10    2026-12-26_16:08      33      28\n"
            "2026-12-26_15:15    2026-12-26_16:13      31"
        )
        with mock.patch("requests.get") as get:
            get.return_value.text = header + rows
            forecast = get_forecast()
        assert len(forecast) == 1
        assert forecast[0]["hpi_south"] == 28


if __name__ == "__main__":
    unittest.main()
