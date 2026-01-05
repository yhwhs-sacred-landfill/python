#!/usr/bin/env python3

import os
import sys
import bs4
import requests


class Character:

    def __init__(self, char):
        self.char = char
        self.url  = f'https://en.wiktionary.org/wiki/{self.char}'
        self.page = requests.get(self.url).content.decode()
        self.soup = bs4.BeautifulSoup(self.page, 'html.parser')

    def phonetics(self):
        lis = []
        ts = self.soup(attrs={'data-toggle-category':'pronunciations'})
        for t in ts:
            lis += t.find_all('li')

        phonetics = []
        for li in lis:
            a = li.find('a')
            if a is None:
                continue
            family = a.text.strip()
            dds = li.find_all('dd')
            for dd in dds:
                dialects = dd.find_all('small')
                pronunciations = dd.find_all('span')
                for dialect, pronunciation in zip(dialects, pronunciations):
                    phonetic = str(family), str(dialect.text), str(pronunciation.text)
                    phonetics.append(phonetic)

        return phonetics

    def semantics(self):
        ds = self.soup.find(attrs={'id': 'Definitions'})
        ol = ds.parent.find_next_sibling('ol')
        if ol is None:
            return []
        definitions = []
        for li in ol:
            if not isinstance(li, bs4.element.Tag):
                continue
            for a in li.find_all('a'):
                classes = a.get_attribute_list('class')
                href = a.get('href')
                if href.endswith('#Chinese'):
                    continue
                if 'extiw' in classes:
                    continue
                if 'new' in classes:
                    continue
                if a.find('span') is not None:
                    continue
                definitions.append(a.text)
        return definitions


# TODO: cache results on disk.
# TODO: add command line arguments.
# TODO: follow "see also" if the above fails, for characters like 风
c = Character('風')
s = c.semantics()
p = c.phonetics()

