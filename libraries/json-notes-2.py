#!/usr/bin/python3

import xmltodict, json

o = xmltodict.parse("""
<e>
  <a>
    yo mama
  </a>
  <a>
    so fat
  </a>
</e>
""")

json.dumps(o)   # '{"e": {"a": ["yo mama", "so fat"]}}'

# pretty print a json string
goodstr = json.dumps(o, sort_keys=True, indent=2, separators=(',', ': '))
print(goodstr)

class Boop:
    pass

b = Boop()
b.cake  = 'yo mama'
b.pie   = dict(hah = 'so', hoo = 'fat')
b.func  = lambda x: print("hooray")
b.func


# This is really sloppy. I was just playing around.
def make_serializable(obj):
    in_dict     = obj.__dict__
    out_dict    = {}
    visible = lambda d: {k:v for k,v in d.items() if k[0] != '_'}
    keys = visible(in_dict).keys()
    for key in keys:
        if callable(in_dict[key]):
            out_dict[key] = '<callable>'
            continue
        try:
            json.dumps(in_dict[key])
            out_dict[key] = in_dict[key]
        except:
            try:
                json.dumps(visible(in_dict[key].__dict__))
                out_dict[key] = visible(in_dict[key].__dict__)
            except:
                out_dict[key] = '<skipped>'
    return out_dict

print(json.dumps(make_serializable(b)))

