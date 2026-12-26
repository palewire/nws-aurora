"""The nwsaurora command-line interface."""

import json

import click

from nws_aurora import get_forecast, get_grid, get_images, get_latest_image


@click.group()
def cmd() -> None:
    """
    A command-line interface for downloading forecast data for Aurora Borealis and Aurora Australis
    from the National Weather Service
    """  # noqa: D205, D212, D415  # this text is the --help output, left as is


@cmd.command(help="Ovation model images from the last 24 hours")
@click.option("--latest", is_flag=True)
@click.option("--pole", required=True, type=click.Choice(["north", "south"]))
def images(pole: str, latest: bool) -> None:
    """Print OVATION image data for a pole.

    Args:
        pole: Either "north" or "south".
        latest: If true, print only the URL of the latest image.
    """
    if latest:
        click.echo(get_latest_image(pole))
    else:
        click.echo(json.dumps(get_images(pole)))


@cmd.command(help="Get auroral data in a gridded format for the entire Earth")
def grid() -> None:
    """Print the gridded auroral data as GeoJSON."""
    click.echo(json.dumps(get_grid()))


@cmd.command(help="Get Ovation Aurora Short Term Forecast data")
def forecast() -> None:
    """Print the short term forecast data as JSON."""
    click.echo(json.dumps(get_forecast()))


if __name__ == "__main__":
    cmd()
