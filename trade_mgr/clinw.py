# -*- coding: utf-8 -*-

"""Console script for trade_mgr."""

import click
import click_completion
click_completion.init()


class ClickCLI(click.MultiCommand):

    def list_commands(self, ctx):
        rv = ['bittrex', 'kraken']
        rv.sort()
        return rv

    def get_command(self, ctx, name):
        ns = {}
        params = [
            click.Option(("--dyn-opt1",), is_flag=True, default=False),
            click.Option(("--dyn-opt2",))
        ]
        @click.pass_context
        def callback(*args, **kwargs):
            print('in inner')
            print(args)
            print(kwargs)
        ret = click.Command(name, params=params, callback=callback)
        return ret

@click.group()
def main():
    pass

@main.group('wallets')
@click.command(cls=ClickCLI)
@click.pass_context
def wallets(ctx, *args, **kvargs):
    print('in outer')
    print(args)
    print(kvargs)

#@main.group('wallets')
#@click.command(cls=ClickCLI)
#@click.pass_context
#def wallets(ctx, *args, **kvargs):
#    print('in outer')
#    print(args)
#    print(kvargs)


#@click.group()
#@click.version_option()
#def main(args=None):
#    """Trade manager CLI"""
#
##@click.command()
##def main(args=None):
##    """Console script for trade_mgr."""
##    click.echo("Replace this message by putting your code into "
##               "trade_mgr.cli.main")
##    click.echo("See click documentation at http://click.pocoo.org/")
#
##@click.group('kraken')
##def kraken():
##    """Kraken"""
#
#@main.command('kraken')
#def kraken():
#    """Kraken related CLI menu"""
#
#@main.command('bittrex')
#def bittrex():
#    """Bittrex related CLI menu"""
#

if __name__ == "__main__":
    main()
