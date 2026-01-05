#!/usr/bin/python3

"""
    Unicode :D

"""

肏 = lambda 弦: ''.join(map(chr, [(c >> 8*d) & 255 for c in map(ord, 弦) for d in range(1,-1,-1)]))

印 = getattr(__import__(肏('扵楬瑩湳')), 肏('灲楮瑴')[:-1])

class 物:

    def 創(自, 名, 数):
        自.名 = 名
        自.数 = 数

    locals()[肏('彟楮楴彟')] = 創

    def 說(自):
        印(肏('䡥汬漬⁷潲汤'))

我的物 = 物('东西', '六十九')

我的物.說()
