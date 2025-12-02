# -*- coding: utf-8 -*-

"""Main module."""

from trade_mgr.conf_mgr import ConfManager, SecretsManager
import ccxt

class TradeManager():
    def __init__(self, exchange):
        self.conf = ConfManager()
        secrets_file = self.conf.conf['DEFAULT']['secrets_file']
        read_method = self.conf.conf['DEFAULT']['read_method']

        self.secrets = SecretsManager(secrets_file)
        api_key = self.secrets.conf[exchange]['apikey']
        secret = self.secrets.conf[exchange]['secret']
        self.exchange_class = ccxt.binance
        self.exchange = self.exchange_class({
            'apiKey': api_key,
            'secret': secret,
        })

    def get_pairs(self, exchange):
        self.markets = self.exchange.load_markets()
        for pair in self.markets:
            print('{}: {}'.format(pair, self.markets[pair]['id']))

    def get_wallets(self, exchange):
        self.balances = self.exchange.fetch_balance()
        self.free_balances = self.balances['free']
        self.total_balances = self.balances['total']
        self.used_balances = self.balances['used']
        for coin in self.free_balances:
            balance = self.free_balances[coin]
            if balance > 0:
                print('{}: {}'.format(coin, balance))

    def get_pair(self, exchange, pair):
        ticker = self.exchange.fetch_ticker(pair)
        dt = ticker['datetime']
        opened = ticker['open']
        high = ticker['high']
        low = ticker['low']
        bid = ticker['bid']
        last = ticker['last']
        ask = ticker['ask']
        bid_volume = ticker['bidVolume']
        ask_volume = ticker['askVolume']
        change = ticker['change']
        msg = """
Datetime: {}
Change: {}
Open: {}
High: {}
Low: {}

Ask: {}
Bid: {}
Last: {}

Ask volume: {}
Bid volume: {}
        """.format(
                dt,
                change,
                opened,
                high,
                low,
                ask,
                bid,
                last,
                ask_volume,
                bid_volume
            )
        print(msg)
