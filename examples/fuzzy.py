#!/usr/bin/python3 -B

import os, sys

class Fuzzy:

    # cls = __qualname__

    @classmethod
    def dist(cls, w1, w2):
        import editdistance
        return editdistance.eval(w1, w2)

    @classmethod
    def mostlike(cls, word, wordlist, strict=False):
        dists   = {w:cls.dist(word, w) for w in wordlist}
        mindist = min(dists.values())
        cutoff  = mindist if not strict else min(1, mindist)
        bests   = [w for w in dists if dists[w] == cutoff]
        return bests

    @classmethod
    def handle_typos(cls, word, wordlist, strict=False):
        if word in wordlist:
            print('%s: Got it' % word)
            return
        bests = cls.mostlike(word, wordlist, strict=strict)
        print('You typed "%s": Did you mean' % word)
        [print("    %s" % best) for best in bests]

    @classmethod
    def spellcheck(cls, words, blessed_words):
        [Fuzzy.handle_typos(word, blessed_words) for word in words]


def test_fuzzy():
    words    = sys.argv[1:] if (len(sys.argv) > 1) else ['cake','cakey']
    word     = words[0]
    wordfile = '/usr/share/cracklib/cracklib-small'
    wordlist = open(wordfile, 'r').read().split()

    # Get the list of distances
    # distances = [Fuzzy.dist(word, w) for w in wordlist]

    # Get the list of words most like the input word
    # bests = Fuzzy.mostlike(word, wordlist)
    # print(bests)

    # Spellcheck a single word
    # Fuzzy.handle_typos(word, wordlist)

    # Spellcheck a list of words

    Fuzzy.spellcheck(words, wordlist)


if __name__ == "__main__":
    test_fuzzy()
