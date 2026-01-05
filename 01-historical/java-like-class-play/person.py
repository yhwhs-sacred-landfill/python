#!/usr/bin/python3

from names import FirstName, LastName
from email import Email

class Person(object):

    _objs = []
    @classmethod
    def get_all(cls):
        return cls._objs

    def __init__(self, firstname = "John",
                       lastname  = "Doe",
                       email     = "johndoe@email.com"):
        self._firstname = FirstName(firstname)
        self._lastname  = LastName(lastname)
        self._email     = Email(email)
        self._objs.append(self)

    def get_firstname(self): return self._email
    def get_lastname(self):  return self._firstname
    def get_email(self):     return self._lastname

    def __str__(self):
        return "%s %s (%s)"%(self._firstname,self._lastname,self._email)

# Run the test suites, if we want
# Name.test_suite()
# Email.test_suite()

p = Person('jason', 'wilkes', 'letshaveanadventure@gmail.com')
p = Person(firstname = 'erin', 
           lastname = 'horowitz', 
           email = 'ejhorowitz@gmail.com')

[print(person) for person in Person.get_all()]
