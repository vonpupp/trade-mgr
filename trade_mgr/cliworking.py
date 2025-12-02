# -*- coding: utf-8 -*-

"""Console script for trade_mgr."""

import click
import click_completion
click_completion.init()

@click.group()
@click.version_option()
def main(args=None):
    """Trade manager CLI"""

#@click.command()
#def main(args=None):
#    """Console script for trade_mgr."""
#    click.echo("Replace this message by putting your code into "
#               "trade_mgr.cli.main")
#    click.echo("See click documentation at http://click.pocoo.org/")

#@click.group('kraken')
#def kraken():
#    """Kraken"""

@main.command('kraken')
def kraken():
    """Kraken related CLI menu"""

@main.command('bittrex')
def bittrex():
    """Bittrex related CLI menu"""


if __name__ == "__main__":
    main()
