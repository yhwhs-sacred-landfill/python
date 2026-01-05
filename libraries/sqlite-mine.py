#!/usr/bin/python3

import os, sys, sqlite3


class DataBase:

    def __init__(self, name = 'test.db'):
        self.name   = name

    def maketable(self, table="Things", fields="(Id INT, Name TEXT)"):
        print('[*] Trying to make table "%s"' % table)
        with sqlite3.connect(self.name) as con:
            cur = con.cursor()
            try:
                cur.execute("CREATE TABLE %s%s" % (table, fields))
            except sqlite3.OperationalError:
                print('[*] Table "%s" exists' % table)

    def droptable(self, table="Things"):
        print('[*] Removing table "%s"' % table)
        with sqlite3.connect(self.name) as con:
            cur = con.cursor()
            cur.execute("DROP TABLE IF EXISTS %s" % table)

    def addrow(self, table="Things", values="(0,'ThingOne')"):
        print('[*] Adding row %s to table "%s"' % (values, table))
        with sqlite3.connect(self.name) as con:
            cur = con.cursor()
            cur.execute("INSERT INTO %s VALUES%s" % (table, values))

    def gettable(self, table="Things"):
        print('[*] Getting table "%s"' % (table))
        with sqlite3.connect(self.name) as con:
            cur = con.cursor()
            cur.execute("SELECT * FROM %s" % table)
            data = cur.fetchall()
        return data

db = DataBase()
db.maketable(table="Lame", fields="(Id INT, Name TEXT)")
db.droptable(table="Lame")
db.droptable(table="Cars")
db.maketable(table="Cars", fields="(Id INT, Name TEXT, Price INT)")
db.addrow(table="Cars", values="(1,'Audi',52642)")
db.addrow(table="Cars", values="(2,'Ford',57127)")
db.addrow(table="Cars", values="(3,'Vagina',69690)")
db.addrow(table="Cars", values="(4,'Hitler',66660)")
[db.addrow(
    table="Cars",
    values="(%s,'AutoCar-%s',%s)" % (x, x, 1e3*x**2))
    for x in range(5,10)]

cars = db.gettable("Cars")

print("\nHere's the table:")
[print(row) for row in cars]

