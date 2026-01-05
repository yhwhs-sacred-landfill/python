#!/usr/bin/env python3

__all__ = [
    'function',
    'typed',
]

import re
import ast
import dis
import inspect
import tokenize
import functools


class function:

    """
        A classy function.
    """

    # TODO: make a symbol-like object that does type inference
    # by passing itself through a function and figuring out
    # which magic methods are called on itself, then use this
    # to construct type constraints like Haskell's notation
    # (Num a => a -> a), (Eq a => a -> a -> bool), etc.

    def __new__(cls, func=None, *args, **kwds):
        # allows decorator to work with or without arguments
        if func is None:
            return lambda func: function.__new__(cls, func=func, *args, **kwds)
        else:
            self = object.__new__(cls)
            self.func = func
            self.__name__ = self.func.__name__
            self.__annotations__ = self.func.__annotations__
            self.__signature__ = self.signature()
            self.__components__ = self.components()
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

    def __matmul__(self, other):
        " __compose__ "
        if callable(other):
            @self.__class__
            def composed(*args, **kwds):
                return self(other(*args, **kwds))
            return composed
        else:
            return self(other)

    def __rmatmul__(self, other):
        if callable(other):
            return self @ self.__class__(other)
        else:
            return self(other)

    def return_type(self):
        return self.__annotations__.get('return')

    def components(self):
        try:
            return self.__components__
        except:
            try:
                components = self.func.__components__
            except:
                components = [self]

        self.__components__ = components
        return self.__components__

    def signature(self):
        try:
            return self.__signature__
        except:
            try:
                sig = self.func.__signature__
            except:
                sig = inspect.signature(self.func)
        if (ret_type := self.return_type()) is not None:
            sig = sig.replace(
                return_annotation = ret_type
            )
        self.__signature__ = sig
        return self.__signature__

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
        if callable(result):
            return function(result)
        else:
            return result

    def _repr_sig(self, sig):
        s = repr(sig)
        s = s.replace('<Signature ', self.__class__.__name__)
        s = re.sub('>$', '', s)
        return s

    def __repr__(self):
        return self._repr_sig(self.signature())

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

    def compose(self, other):
        if not isinstance(other, function):
            other = function(other)
        def composed(*args, **kwds):
            return other(self(*args, **kwds))
        result = composed
        arg_sig = self.signature()
        ret_sig = other.signature()
        result.__signature__ = arg_sig.replace(
            return_annotation=ret_sig.return_annotation
        )
        result.__components__ = self.__components__ + other.__components__
        return function(result)

    def __or__(self, other):
        return self.compose(other)

    def __ror__(self, other):
        return other.compose(self)

    def __getitem__(self, item):
        raise NotImplementedError(f"TODO: implement generics for function.")

    def takes(self):
        if len(self.parameters()) > 1:
            raise NotImplementedError(
                "input_type only implemented on one argument functions."
            )
        try:
            [(name, param)] = list(self.parameters().items())
            return param.annotation
        except:
            return object

    def gives(self):
        ty = self.signature().return_annotation
        if ty is inspect._empty:
            return object
        elif isinstance(ty, function): # Hack until we implement function[ty1, ty2]
            return function
        else:
            return ty

    def make_typed(self, arg_type=None, ret_type=None, arg_name=None):
        """
            How to use closures to make a function that
            attaches type signatures to passed functions.
        """

        from functools import wraps
        from inspect import Signature, Parameter

        if len(self.parameters()) > 1:
            raise NotImplementedError(
                "make_typed only implemented on one argument functions."
            )
        if arg_type is None:
            arg_type = self.takes()

        if ret_type is None:
            ret_type = self.gives()

        if arg_name is None:
            [(arg_name, param)] = list(self.parameters().items())

        @wraps(self.func)
        def wrapper(arg:arg_type) -> ret_type:
            if not isinstance(arg, arg_type):
                raise TypeError(f"{arg_type} {arg}")
            ret = self.func(arg)
            if not isinstance(ret, ret_type):
                raise TypeError(f"{ret_type} {ret}")
            return ret
        sig = Signature(
            [Parameter(
                arg_name,
                Parameter.POSITIONAL_OR_KEYWORD,
                annotation=arg_type,
            )],
            return_annotation = ret_type
        )
        wrapper.__signature__ = sig
        if wrapper.__module__ == '__main__':
            wrapper.__module__ = ''
        return function(wrapper)

    @classmethod
    def curried(cls, func):
        return cls(func).curry

    @property
    def curry(self):

        try:
            return self.__curried__
        except:
            pass

        def format_signature(sig, types=True, defaults=True):
            # format rest of signature
            fmts = []
            for name, param in sig.parameters.items():
                fmt = name
                if (ty := param.annotation) is not param.empty and types:
                    fmt = f"{fmt}: {ty.__name__}"
                if (val := param.default) is not param.empty and defaults:
                    fmt = f"{fmt}={val}"
                fmts.append(fmt)

            sig_fmt = ','.join(fmts)
            return sig_fmt

        def infer_annotations(func):
            sig = inspect.signature(func)
            dct = {k:v.annotation for k,v in sig.parameters.items()}
            dct = {k:v if v is not inspect._empty else None for k,v in dct.items()}
            ret = func.__annotations__.get('return')
            dct['return'] = ret
            return dct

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

                return function(func)

            else:
                def onearg(arg):
                    def inner(*args):
                        bound = inner.__signature__.bind(*args)
                        bound_arguments = bound.arguments
                        return func(arg, **bound_arguments)
                    inner = do_curry(inner)
                    inner.__annotations__ = infer_annotations(inner)
                    inner.__annotations__['return'] = self.__annotations__.get('return')
                    inner.__signature__ = sig_rest.replace(
                        return_annotation=self.__annotations__.get('return')
                    )
                    inner.__name__ = self.__name__
                    inner.__qualname__ = f'{self.__name__}({fmt_sig_this}={arg})'
                    return inner

                onearg.__annotations__ = infer_annotations(onearg)
                ### begin dummy hack
                # 1. this was originally:
                # onearg.__annotations__['return'] = sig_rest
                # 2. then it was:
                # onearg.__annotations__['return'] = function._repr_sig(onearg, sig_rest)
                # 3. then finally this
                def dummy(): pass
                dummy.__signature__ = sig_rest
                onearg.__annotations__['return'] = function(dummy)
                # This lets us avoid subclassing signature to override the repr so we can
                # show function reprs for the type that curried functions return.
                # As I learn more about function signatures, I'll probably find
                # a better way to do this.
                ### end of dummy hack
                onearg.__signature__ = sig_this.replace(
                    return_annotation = onearg.__annotations__['return']
                )
                onearg.__name__ = self.__name__
                onearg.__qualname__ = f'{self.__name__}'
                return function(onearg)


        import inspect
        import functools

        result = do_curry(self)
        self.__curried__ = function(result)
        return self.__curried__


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



if __name__ == '__main__':

    def func0(base:float, power:int) -> float:
        return base**power

    @function
    def func1(base:float, power:int) -> float:
        return base**power

    @typed
    def func2(base:float, power:int) -> float:
        return base**power

    @typed
    def func3(base:int, power:int) -> int:
        return base**power

    @typed
    def func4(base:int, power:int) -> float:
        return base**power

    # tests
    assert func0(2, 3) == 8
    assert func1(2, 3) == 8
    assert func2(2.0, 3) == 8
    func2.assert_raises(TypeError)(2, 3)
    assert func3(2, 3) == 8
    func3.assert_raises(TypeError)(2.0, 3)
    func4.assert_raises(TypeError)(2, 3)

    @function
    def f(x:float) -> int:
        return int(2*x)

    @function
    def g(x:int) -> str:
        return hex(x)

    h = f | g

    # This is BEAUTIFUL
    print(func1)
    print(func1.curry)
    print(func1.curry(2))
    assert isinstance(func1, function)
    assert isinstance(func1.curry, function)
    assert func1.curry.takes() is float
    assert func1.curry.gives() is function
    assert func1.curry(2).takes() is int
    assert func1.curry(2).gives() is float
    assert func1.curry(2)(3) == 8

    def square(x):
        return x**2

    func = function(square).make_typed(float, float)
    print(func)

