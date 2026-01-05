#!/usr/bin/env python3

__all__ = [
    'function',
    'typed',
]

import ast
import dis
import inspect
import tokenize
import functools

class function:

    """
        A classy function.
    """

    def __new__(cls, func=None, *args, **kwds):
        # allows decorator to work with or without arguments
        if func is None:
            return lambda func: function.__new__(cls, func=func, *args, **kwds)
        else:
            self = object.__new__(cls)
            self.func = func
            self.__signature__ = self.signature()
            self.__name__ = self.func.__name__
            self.__annotations__ = self.func.__annotations__
            return self

    def __init__(self, func=None, *args, **kwds):
        pass

    def __precall__(self, *args, **kwds):
        return args, kwds

    def __postcall__(self, result):
        return result

    @property
    def name(self):
        return self.func.__name__

    def signature(self):
        return inspect.signature(self.func)

    def parameters(self):
        return self.signature().parameters

    def types(self):
        dct = {k:v.annotation for k,v in self.parameters().items()}
        dct = {k:v if v is not inspect._empty else None for k,v in dct.items()}
        ret = self.func.__annotations__.get('return')
        dct['return'] = ret
        return dct

    def kinds(self):
        return {k: p.kind for k, p in self.parameters().items()}

    def disassemble(self):
        return dis.disassemble(self.func.__code__)

    def ast(self):
        return ast.parse(self.source())

    def tokens(self):
        fp = io.BytesIO(self.source().encode())
        tokens = tokenize.tokenize(fp.readline)
        return [t.string for t in tokens]

    def source(self):
        return inspect.getsource(self.func)

    def __call__(self, *args, **kwds):
        args, kwds = self.__precall__(*args, **kwds)
        result = self.func(*args, **kwds)
        result = self.__postcall__(result)
        return result

    def __repr__(self):
        return self.source()

    def assert_raises(self, exc_type):
        def assertion(*args, **kwds):
            try:
                self(*args, **kwds)
            except exc_type:
                pass
            except Exception as exc:
                raise AssertionError(
                    f"func raised {exc.__class__.__name__} instead of "
                    f"required {exc_type.__name__}, the exception was:\n"
                    f" * {exc.__class__.__name__}: {exc}"
                )
            else:
                raise AssertionError(f"func did not raise {exc_type}")
        return function(assertion)

    def partial(self, *args, **kwds):
        return function(functools.partial(self.func, *args, **kwds))


class typed(function):

    """
        A subclass of function to type promote existing functions
        to require strong typing via annotations. Can be used as
        a decorator on any function.
    """

    def __precall__(self, *args, **kwds):
        sig = inspect.signature(self.func)
        bound = sig.bind(*args, **kwds)
        bound.apply_defaults()
        dct = dict(bound.arguments)
        for k,p in sig.parameters.items():
            p = sig.parameters[k]
            v = bound.arguments[k] # bound value
            ty = p.annotation
            if (ty is not p.empty):
                if not isinstance(ty, type):
                    raise ValueError(f"annotation is not a type: {ty}")
                if not isinstance(v, ty):
                    ty_v = type(v)
                    if not isinstance(v, ty):
                        raise TypeError(
                            f"input type mismatch: {self.func} received value {v} "
                            f"of type {ty_v.__name__} for parameter {k} of type "
                            f" {ty.__name__}."
                        )
            else:
                print(f"function's parameter {k} has no annotation.")
            dct[k] = v
        args = ()
        kwds = dct
        return args, kwds

    def __postcall__(self, result):
        sig = inspect.signature(self.func)
        ty = sig.return_annotation
        if ty is sig.empty:
            raise TypeError(f"typed function has no return annotation.")
        if not isinstance(result, ty):
            ty_r = type(result).__name__
            ty_a = ty.__name__
            raise TypeError(
                f"return type mismatch: returned {result} of type {ty_r} "
                f"but function's return annotation is of type {ty_a}."
            )
        return result



def curry(func):

    import inspect
    import functools

    main_sig = inspect.signature(func)

    def format_signature(sig, types=True, defaults=True):
        # format rest of signature
        fmts = []
        for name, param in sig.parameters.items():
            fmt = name
            if (ty := param.annotation) is not param.empty and types:
                fmt = f"{fmt}:{ty.__name__}"
            if (val := param.default) is not param.empty and defaults:
                fmt = f"{fmt}={val}"
            fmts.append(fmt)

        sig_fmt = ', '.join(fmts)
        return sig_fmt

    def do_curry(func):

        sig = inspect.signature(func)
        params = list(sig.parameters.values())

        this = params[:1]
        rest = params[1:]

        [param] = list(sig.parameters.keys())[:1]

        sig_this = inspect.Signature(this)
        sig_rest = inspect.Signature(rest)

        fmt_sig_this = format_signature(sig_this)
        fmt_sig_rest = format_signature(sig_rest)

        fmt_call_this = format_signature(sig_this, types=False, defaults=False)
        fmt_call_rest = format_signature(sig_rest, types=False, defaults=False)

        if len(sig_rest.parameters) == 0:

            return func

        else:
            import textwrap
            code = textwrap.dedent(f"""
                def {func.__name__}({fmt_sig_this}):
                    val = locals()[param]
                    def {func.__name__}({fmt_sig_rest}):
                        return func({fmt_call_this}, {fmt_call_rest})
                    f = do_curry({func.__name__})
                    f.__qualname__ = f'curried({func.__name__}, {fmt_sig_this}={{val}})'
                    return f
                    """)
            ns = {'functools':functools, 'func':func, 'do_curry':do_curry, 'param':param}
            exec(code, ns) # use ns as locals and locals as globals
            newfunc = ns[f'{func.__name__}']
            newfunc.__name__ = func.__name__
            newfunc.__signature__ = sig_this
            newfunc.__qualname__ = f'curried({func.__name__})'
            return newfunc

    result = do_curry(func)
    result.__qualname__ = func.__name__
    result.__signature__ = main_sig
    return result

def func1(base:float, power:int) -> float:
    return base**power

@function
def func2(base:float, power:int) -> float:
    return base**power

@typed
def func3(base:float, power:int) -> float:
    return base**power

@typed(x=2)
def func4(base:int, power:int) -> int:
    return base**power

@typed
def func5(base:int, power:int) -> float:
    return base**power

func1(2, 3)
func2(2, 3)
func3.assert_raises(TypeError)(2, 3)
func4(2, 3)
func5.assert_raises(TypeError)(2, 3)

F = curry(func1)
print(repr(F))
print(repr(F(3)))
print(repr(F(3)(4)))

