# nws-aurora

Download forecast data for Aurora Borealis and Aurora Australis from the [National Weather Service](https://www.swpc.noaa.gov/products/aurora-30-minute-forecast)

```{contents} Table of contents
:local:
:depth: 2
```

## Installation

```bash
pip install nws-aurora
```

## Command-line usage

```bash
Usage: nwsaurora [OPTIONS] COMMAND [ARGS]...

  A command-line interface for downloading forecast data for Aurora Borealis
  and Aurora Australis from the National Weather Service

Options:
  --help  Show this message and exit.

Commands:
  forecast  Get Ovation Aurora Short Term Forecast data
  grid      Get auroral data in a gridded format for the entire Earth
  images    Ovation model images from the last 24 hours
```

Download data from the National Weather Service.

```bash
nwsaurora images --pole=north
nwsaurora images --pole=south
nwsaurora images --pole=north --latest
nwsaurora images --pole=south --latest
nwsaurora grid
nwsaurora forecast
```

## Python usage

Import the library.

```python
import nws_aurora

nws_aurora.get_images("north")
nws_aurora.get_images("south")
nws_aurora.get_latest_image("north")
nws_aurora.get_latest_image("south")
nws_aurora.grid()
nws_aurora.forecast()
```

## Contributing

This project uses [uv](https://docs.astral.sh/uv/). Install dependencies and the pre-commit hooks.

```bash
make install
```

Run the lint, format and type checks.

```bash
make check
```

Run tests. They download live data from NOAA, so they need a network connection and can fail if the feed is down.

```bash
make test
```

## Developing the CLI

The command-line interface is implemented using Click and setuptools. To install it locally for development run the following installation command, as prescribed by the [Click documentation](https://click.palletsprojects.com/en/7.x/setuptools/#setuptools-integration).

```bash
uv pip install --editable .
```

## Other resources

* Source: [www.swpc.noaa.gov](https://www.swpc.noaa.gov/products/aurora-30-minute-forecast)
* Issues: [github.com/palewire/nws-aurora/issues](https://github.com/palewire/nws-aurora/issues)
* Packaging: [pypi.python.org/pypi/nws-aurora](https://pypi.python.org/pypi/nws-aurora)
* Testing: [github.com/palewire/nws-aurora/actions](https://github.com/palewire/nws-aurora/actions)
