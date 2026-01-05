#!/usr/bin/env python3

import datetime
from dataclasses import asdict, astuple, dataclass, fields, field, replace, inspect

@dataclass(frozen=True)
class Person:
    name: str
    age: int
    birthday: datetime.date

a = Person(name='Mei', age=25, birthday=datetime.date(1992, 4, 11))
