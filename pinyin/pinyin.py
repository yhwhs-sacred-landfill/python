#!/usr/bin/env python3

import re
import pickle


class Character:

    def __init__(self, character, pinyin=None, translation=None, th_number=None, sh_number=None):
        self.character = character
        self.pinyin = pinyin
        self.translation = translation
        self.th_number = th_number
        self.sh_number = sh_number

    def __repr__(self):
        return f"Char({self.character}, {self.pinyin}, {self.translation})"

    def radicals(self):
        raise NotImplementedError(f"Use Ibus libpinyin document.")


pinyin_txt_path = 'pinyin.txt'
lines = open(pinyin_txt_path).read().strip().splitlines()
characters = []
for line in lines:
    th_number, sh_number, char, pinyin, *translation = line.split(' ')
    if not re.match('^[A-Za-z].*', pinyin):
        chars = [char, pinyin]
        pinyin = translation[0]
        translation = translation[1:]
    else:
        chars = [char]
    translation = ' '.join(translation)
    for char in chars:
        character = Character(char, pinyin, translation, th_number, sh_number)
        characters.append(character)

with open('pinyin.pkl', 'wb') as fp:
    pickle.dump(characters, fp)

