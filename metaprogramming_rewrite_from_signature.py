#!/usr/bin/python3

def _rewrite_operation_from_signature(operation, initial_value):
    import inspect
    signature = inspect.signature(operation)
    if len(signature.parameters) != 2:
        raise TypeError(f"Require binary operation.")
    x_name, y_name = list(signature.parameters)
    x = signature.parameters[x_name]
    y = signature.parameters[y_name]
    if (y.default == inspect._empty):
        if (initial_value is None):
            raise TypeError(f"Operation has neither a 2nd argument default "
                            f"nor an initial value. Cannot compute fold.")
        else:
            return operation
    else:
        def new_operation(x, y):
            if y is None:
                return operation(x)
            else:
                return operation(x, y)
        return new_operation

def fold_left(operation, iterable, initial_value = None):
    if len(iterable) == 0:
        return []
    else:
        first, *others = iterable
        next_value = operation(first, initial_value)
        return [next_value] + fold_left(operation, others, next_value)

def fold_right(operation, iterable, initial_value = None):
    if len(iterable) == 0:
        return []
    else:
        *others, last = iterable
        next_value = operation(last, initial_value)
        return [next_value] + fold_right(operation, others, next_value)

def fold(operation, iterable, initial_value = None, direction = 'left'):
    op = _rewrite_operation_from_signature(operation, initial_value)
    if direction is 'left':
        return fold_left(op, iterable, initial_value)
    elif direction is 'right':
        return fold_right(op, iterable, initial_value)
    else:
        raise ValueError(f"Unknown direction: {direction}")

fold(lambda x,y: x+y, [7,8,4,5,6], 0)
fold(lambda x,y=-1: x+y, [7,8,4,5,6])

