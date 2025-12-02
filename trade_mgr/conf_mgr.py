# -*- coding: utf-8 -*-

"""Conf module."""

import os
import configparser

class ConfManager():
    def __init__(self):
        self.conf = configparser.ConfigParser()
        cwd = os.getcwd()
        fn = '{}/trade-mgr.conf'.format(cwd)
        self.conf.read(fn)

    def conf(self):
        return self.conf

class SecretsManager():
    def __init__(self, secrets_file):
        self.conf = configparser.ConfigParser()
        cwd = os.getcwd()
        fn = '{}/{}'.format(cwd, secrets_file)
        self.conf.read(fn)

    def conf(self):
        return self.conf
