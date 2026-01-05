#!/usr/bin/env python3.10


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __repr__(self):
        clsname = self.__class__.__name__
        return f"{clsname}(name={self.name}, age={self.age})"

    __match_args__ = ('name', 'age')


class PrivatePerson:
    def __init__(self):
        self.name = "Gandalf"
        self.age = float('inf')


def parse(obj):

    match obj:

        case {'name': name, 'age': age}:
            print(f"Parsed dict with name={name} and age={age}.")

        case [('name', name), ('age', age), *rest]:
            print(f"Parsed list of tuples with name={name} and age={age}.")

        case Person(name, age):
            print(f"Parsed Person object with name={name} and age={age}.")

        case PrivatePerson() as p:
            print(f"Parsed PrivatePerson object with name={p.name} and age={p.age}.")
            name, age = p.name, p.age

        case _:
            preimages = [dict, list]
            for cls in preimages:
                try:
                    p = parse(cls(obj))
                except:
                    return None
                else:
                    print(f" * Obtained {cls.__name__} via cast from {obj.__class__.__name__}.")
                    return p

    return Person(name, age)


obj1 = {'name': 'Boopy', 'age': 69, 'other_stuff': 'whatever'}
obj2 = Person('Shmoopy', 42)
obj3 = None
obj4 = PrivatePerson()
obj5 = [('name', 'Dingdong'), ('age', 99), ('blah blah', None)]
obj6 = {('im_a_set_of_tuples', True), ('name', 'Gandhi'), ('age', 99)}
obj7 = [('x', 3), ('age', 21), ('y', 6), ('name', 'Dave'), ('z', 9)]
objs = [obj1, obj2, obj3, obj4, obj5, obj6, obj7]

results = []
for obj in objs:
    if (result := parse(obj)) is not None:
        results.append(result)

