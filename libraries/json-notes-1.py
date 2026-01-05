#!/usr/bin/python3

# json
import json
fp = open('data.json', 'w')
d  = {"Item: "+ str(x):x**2 for x in range(10)}
json.dump(d, fp)
fp.close()

fp = open('data.json','r')
js = json.load(fp)
type(js)    # dict

