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

@main.group('wallets')
def wallets():
    """Retrieve wallets"""

@wallets.command('bittrex')
def wallets_bittrex():
    """Bittrex wallets"""


@main.group('pairs')
def pairs():
    """Retrieve pairs"""

@pairs.command('bittrex')
def pairs_bittrex():
    """Bittrex pairs"""

#@click.argument('accion')

if __name__ == "__main__":
    main()
