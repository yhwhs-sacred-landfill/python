#!/usr/bin/env python3

class O(Exception):

    __init__ = lambda s, v: setattr(s, '_value', v)

    method_names  = set()
    method_names |= set(dir(int))
    method_names |= set(dir(float))
    method_names |= set(dir(str))
    method_names |= set(dir(dict))
    method_names -= set(dir(Exception))

    for method_name in method_names:
        import textwrap
        code = textwrap.dedent(f""" 
        def {method_name}(self, *args, **kwargs):
            cls = self.__class__
            val = self._value.{method_name}(*args, **kwargs)
            nowraps = {{'__bool__'}}
            if '{method_name}' not in nowraps:
                return cls(val)
            else:
                return val
        """)
        exec(code, locals())

    del method_names
    del method_name
    del code


print(O(42) + 69)

try:
    raise O(42) + 69
except Exception as e:
    print('exception is 10 *', e/10)

try:
    o = O({})
    o.update({'a':42, 'b':69, 'o': o})
    raise o['o'].pop('o')
except Exception as e:
    print(e)

try:
    ooo = O('ha') * 3
    if ooo.startswith('haha'):
        raise (2 * ooo)
except Exception as e:
    print(e, '...cuz obviously')

