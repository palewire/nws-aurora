"""Download forecast data for Aurora Borealis and Aurora Australis from the National Weather Service."""

import re
from datetime import datetime

import pytz
import requests
from bs4 import BeautifulSoup
from geojson import Feature, FeatureCollection, Point

IMAGE_REGEX = re.compile("aurora_[N|S]_(.*).jpg")


def _parse_image_date(s: str) -> str:
    """Pull the timestamp out of an OVATION image file name.

    Args:
        s: The image file name, like "aurora_N_2024-05-10_1200.jpg".

    Returns:
        The time as an ISO 8601 string in UTC.

    Example:
        >>> _parse_image_date("aurora_N_2024-05-10_1200.jpg")
        '2024-05-10T12:00:00+00:00'
    """
    s = re.findall(IMAGE_REGEX, s)[0]
    d = datetime.strptime(s, "%Y-%m-%d_%H%M").replace(tzinfo=pytz.UTC)
    return d.isoformat()


def _parse_forecast_date(s: str) -> str:
    """Convert a forecast timestamp from the NOAA text file.

    Args:
        s: The timestamp, like "2024-05-10_12:00".

    Returns:
        The time as an ISO 8601 string in UTC.

    Example:
        >>> _parse_forecast_date("2024-05-10_12:00")
        '2024-05-10T12:00:00+00:00'
    """
    d = datetime.strptime(s, "%Y-%m-%d_%H:%M").replace(tzinfo=pytz.UTC)
    return d.isoformat()


def get_images(pole: str) -> list[dict[str, str]]:
    """Get URLs to all of the OVATION model images for the last 24 hours for the provided pole.

    Args:
        pole: Either "north" or "south".

    Returns:
        A list of dictionaries, each with the image url, timestamp and pole.

    Example:
        >>> get_images("north")  # doctest: +SKIP
    """
    url = f"https://services.swpc.noaa.gov/images/animations/ovation/{pole}/"
    r = requests.get(url)  # noqa: S113  # no timeout today, kept to avoid a behavior change
    s = BeautifulSoup(r.content, "html.parser")
    a_list = s.find_all("a")
    href_list = []
    for a in a_list:
        if "latest.jpg" in a["href"]:
            continue
        if ".jpg" not in a["href"]:
            continue
        href_list.append({
            "url": f"{url}{a['href']}",
            "timestamp": _parse_image_date(a["href"]),  # ty: ignore[invalid-argument-type]  # href is a string here
            "pole": pole,
        })
    return href_list


def get_latest_image(pole: str) -> str:
    """Get URL to the latest OVATION model image for the provided pole.

    Args:
        pole: Either "north" or "south".

    Returns:
        The image URL.

    Example:
        >>> get_latest_image("north")
        'https://services.swpc.noaa.gov/images/animations/ovation/north/latest.jpg'
    """
    return f"https://services.swpc.noaa.gov/images/animations/ovation/{pole}/latest.jpg"


def get_grid() -> FeatureCollection:
    """Get auroral data in a gridded format for the entire Earth.

    Returns:
        A GeoJSON feature collection with one point for each grid cell.

    Example:
        >>> get_grid()  # doctest: +SKIP
    """
    r = requests.get("https://services.swpc.noaa.gov/json/ovation_aurora_latest.json")  # noqa: S113  # no timeout today, kept to avoid a behavior change
    j = r.json()
    feature_list = []
    for d in j["coordinates"]:
        f = Feature(geometry=Point((d[0], d[1])), properties=dict(aurora=d[2]))  # noqa: C408
        feature_list.append(f)
    fc = FeatureCollection(feature_list)
    fc["properties"] = {
        "observation_time": j["Observation Time"],
        "forecast_time": j["Forecast Time"],
    }
    return fc


def get_forecast() -> list[dict[str, str | int]]:
    """Get Ovation Aurora Short Term Forecast data.

    Returns:
        A list of dictionaries with the observation time, forecast time and
        the hemispheric power index for each pole.

    Example:
        >>> get_forecast()  # doctest: +SKIP
    """
    r = requests.get(  # noqa: S113  # no timeout today, kept to avoid a behavior change
        "https://services.swpc.noaa.gov/text/aurora-nowcast-hemi-power.txt"
    )
    t = r.text.splitlines()
    str_list = t[16:]
    row_list = []
    for s in str_list:
        val_list = s.split()
        # NOAA sometimes serves the file while its last line is half written
        if len(val_list) != 4:
            continue
        d = dict(  # noqa: C408
            observation_time=_parse_forecast_date(val_list[0]),
            forecast_time=_parse_forecast_date(val_list[1]),
            hpi_north=int(val_list[2]),
            hpi_south=int(val_list[3]),
        )
        row_list.append(d)
    return row_list
