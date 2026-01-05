#!/usr/bin/python3

import os, sys, sqlite3

# To get the sqlite version
# sqlite3.version == '2.6.0'
# sqlite3.sqlite_version == '3.8.6'

# To open a sqlite shell
# os.system('sqlite3 test.db')
# .tables
# .exit


# A basic sqlite operation
con = None
try:
    con = sqlite3.connect('test.db') # Makes test.db if it doesn't exist
    cur = con.cursor()
    cur.execute('SELECT SQLITE_VERSION()')
    data = cur.fetchone()   # data == ('3.8.6',)
    print("SQLite version: %s" % data)

except sqlite3.Error as e:
    print("Error %s:" % e.args[0])
    sys.exit(1)

finally:
    if con:
        con.close()


# Same thing, using the with keyword
with sqlite3.connect('test.db') as con:
    cur = con.cursor()    
    cur.execute('SELECT SQLITE_VERSION()')
    data = cur.fetchone()
    print("SQLite version: %s" % data)

# Create a table named Cars, and insert 8 rows into it
with sqlite3.connect('test.db') as con:
    cur = con.cursor()
    cur.execute("CREATE TABLE Cars(Id INT, Name TEXT, Price INT)")
    cur.execute("INSERT INTO Cars VALUES(1,'Audi',52642)")
    cur.execute("INSERT INTO Cars VALUES(2,'Mercedes',57127)")
    cur.execute("INSERT INTO Cars VALUES(3,'Skoda',9000)")
    cur.execute("INSERT INTO Cars VALUES(4,'Volvo',29000)")
    cur.execute("INSERT INTO Cars VALUES(5,'Bentley',350000)")
    cur.execute("INSERT INTO Cars VALUES(6,'Citroen',21000)")
    cur.execute("INSERT INTO Cars VALUES(7,'Hummer',41400)")
    cur.execute("INSERT INTO Cars VALUES(8,'Volkswagen',21600)")

# To check that everything worked
# os.system('sqlite3 test.db')
# .mode column 
# .headers on
# SELECT * FROM Cars;

# Get everything as a list of tuples :D
con = sqlite3.connect('test.db')
cur = con.cursor()
cur.execute("SELECT * FROM Cars")
data = cur.fetchall()
con.close()

# All at once
def getcars(db = 'test.db'):
    try: return sqlite3.connect(db).cursor().execute(
         "SELECT * FROM Cars").fetchall()
    except sqlite3.OperationalError: return None

getcars()

# Same thing, using the executemany method
cars = (
    (1, 'Audi', 52642),
    (2, 'Mercedes', 57127),
    (3, 'Skoda', 9000),
    (4, 'Volvo', 29000),
    (5, 'Bentley', 350000),
    (6, 'Hummer', 41400),
    (7, 'Volkswagen', 21600)
)

with sqlite3.connect('test.db') as con:
    cur = con.cursor()    
    cur.execute("DROP TABLE IF EXISTS Cars")
    cur.execute("CREATE TABLE Cars(Id INT, Name TEXT, Price INT)")
    cur.executemany("INSERT INTO Cars VALUES(?, ?, ?)", cars)

getcars()


# Same thing, but being retarded, for fun
rand = lambda: __import__("random").randint(1e4,1e5)
cars = lambda: (
    (1, 'Audi',     rand()),
    (2, 'Mercedes', rand()),
    (3, 'Pussy',    rand()),
    (4, 'Volvo',    rand()),
    (5, 'Bentley',  rand()),
    (6, 'Hummer',   rand()),
    (7, 'Pinto',    rand())
)

with sqlite3.connect('test.db') as con:
    cur = con.cursor()    
    cur.execute("DROP TABLE IF EXISTS Cars")
    cur.execute("CREATE TABLE Cars(Id INT, Name TEXT, Price INT)")
    cur.executemany("INSERT INTO Cars VALUES(?, ?, ?)", cars())

getcars()



# Another way: Commit changes manually, & provide our own error handling
con = None
try:
    con = sqlite3.connect('test.db')
    cur = con.cursor()  
    cur.executescript("""
        DROP TABLE IF EXISTS Cars;
        CREATE TABLE Cars(Id INT, Name TEXT, Price INT);
        INSERT INTO Cars VALUES(1,'Audi',52642);
        INSERT INTO Cars VALUES(2,'Mercedes',57127);
        INSERT INTO Cars VALUES(3,'Skoda',9000);
        INSERT INTO Cars VALUES(4,'Volvo',29000);
        INSERT INTO Cars VALUES(5,'Bentley',350000);
        INSERT INTO Cars VALUES(6,'Citroen',21000);
        INSERT INTO Cars VALUES(7,'Hummer',41400);
        INSERT INTO Cars VALUES(8,'Volkswagen',21600);
        """)
    con.commit()    # W/o the "with" keyword, need to commit manually

except sqlite3.Error as e:
    if con: con.rollback()
    print("Error %s:" % e.args[0])
    sys.exit(1)
    
finally:
    if con: con.close()



# Sometimes, we need to determine the id of the last inserted row. 
# In Python SQLite, we use the lastrowid attribute of the cursor object.

# Using ':memory:' as our database, we can avoid changing the db.
with sqlite3.connect(':memory:') as con:
    cur = con.cursor()    
    cur.execute("CREATE TABLE Bros(Id INTEGER PRIMARY KEY, Name TEXT);")
    cur.execute("INSERT INTO Bros(Name) VALUES ('Dude');")
    cur.execute("INSERT INTO Bros(Name) VALUES ('Dude!');")
    cur.execute("INSERT INTO Bros(Name) VALUES ('Fuck');")
    cur.execute("INSERT INTO Bros(Name) VALUES ('You');")
    print("The last Id of the inserted row is %d" % cur.lastrowid)

# Or we can thre them in the database
with sqlite3.connect('test.db') as con:
    cur = con.cursor()    
    cur.execute("CREATE TABLE Bros(Id INTEGER PRIMARY KEY, Name TEXT);")
    cur.execute("INSERT INTO Bros(Name) VALUES ('Dude');")
    cur.execute("INSERT INTO Bros(Name) VALUES ('Dude!');")
    cur.execute("INSERT INTO Bros(Name) VALUES ('Fuck');")
    cur.execute("INSERT INTO Bros(Name) VALUES ('You');")
    print("The last Id of the inserted row is %d" % cur.lastrowid)


with sqlite3.connect('test.db') as con:
    cur = con.cursor()
    cur.execute("SELECT * FROM Cars")
    while True:
        row = cur.fetchone()
        if not row: break
        else: print(*row)

with sqlite3.connect('test.db') as con:
    cur = con.cursor()
    cur.execute("SELECT * FROM Bros")
    while True:
        row = cur.fetchone()
        if not row: break
        else: print(*row)


# We can also use the dictionary cursor, so data is returned 
# as a list of dictionaries instead of a list of tuples
with sqlite3.connect('test.db') as con:
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    cur.execute("SELECT * FROM Cars")
    rows = cur.fetchall()   # Returns a list of dicts: rows[0]["Name"]
    for row in rows:
        print("%s %s %s" % (row["Id"], row["Name"], row["Price"]))


# Parameterized queries. 
# When we use parameterized queries, we use placeholders instead of 
# directly writing the values into the statements. 
# Parameterized queries increase security and performance.

# The Python sqlite3 module supports two types of placeholders: 
# Question marks and named placeholders.

with sqlite3.connect('test.db') as con:
    cur = con.cursor()    
    cur.execute("UPDATE Cars SET Price=? WHERE Id=?", (66666, 1))
    cur.execute("UPDATE Cars SET Price=? WHERE Id=?", (69690, 8))
    con.commit()


# The 2nd example uses parameterized statements with named placeholders.
with sqlite3.connect('test.db') as con:
    cur = con.cursor()
    cur.execute("SELECT Name, Price FROM Cars WHERE Id=:yo", {"yo":4})
    con.commit()
    row = cur.fetchone()
    print(row[0], row[1])


with sqlite3.connect('test.db') as con:
    cur = con.cursor()
    cur.execute("SELECT Name, Price FROM Cars WHERE Id=:xx", {"xx":1})
    con.commit()
    rows = cur.fetchall()   # Just one, so could use fetchone
    [print(row[0], row[1]) for row in rows]


# Images in databases!
# In this section, we are going to insert an image to the SQLite 
# database. Note that some people argue against putting images into
# databases. Here we only show how to do it. We do not dwell into
# technical issues of whether to save images in databases or not.


# Writing images to the database
def readImage():
    try: return open("les.jpg", "rb").read()
    except IOError as e: (print("Error: You is gay"), sys.exit(1))

with sqlite3.connect('test.db') as con:
    cur = con.cursor()
    data = readImage()
    binary = sqlite3.Binary(data)
    cur.execute("CREATE TABLE Pics(Id INTEGER PRIMARY KEY, Data BLOB);")
    cur.execute("INSERT INTO Pics(Data) VALUES (?)", (binary,))
    con.commit()


# Reading images from the database
def writeImage(data):
    fp = open('image.jpg','wb')
    fp.write(data)
    fp.close()

with sqlite3.connect('test.db') as con:
    cur = con.cursor()
    cur.execute("SELECT Data FROM Pics LIMIT 1")
    data = cur.fetchone()[0]
    writeImage(data)

