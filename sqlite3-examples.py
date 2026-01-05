#!/usr/bin/env python3

def getmode(path):
    return os.popen(f"stat -c %A {path!r}").read().strip()

def getdate(path):
    stat = os.stat(path)
    return datetime.datetime.fromtimestamp(stat.st_mtime)

import sqlite3
con = sqlite3.connect("python.db")
cur = con.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS files(path, date)")
pipe = os.popen(f"""find avlab-work/ -type f -name "*.py";""")

while line := pipe.readline():
    path = line.strip()
    date = getdate(path)
    cur.execute("INSERT INTO files VALUES(:path, :date)", {'path': path, 'date': date})
    print(path)

con.commit()

cur = cur.execute("SELECT * FROM files ORDER BY date")
res = cur.fetchall()


import sqlite3
con = sqlite3.connect(":memory:")
cur = con.cursor()
cur.execute("CREATE TABLE t1(a, b, c)")
data = [
    (1, 'A', 'one'  ),
    (2, 'B', 'two'  ),
    (3, 'C', 'three'),
    (4, 'D', 'one'  ),
    (5, 'E', 'two'  ),
    (6, 'F', 'three'),
    (7, 'G', 'one'  ),
]
cur.executemany("INSERT INTO t1 VALUES(?, ?, ?)", data)
res = cur.execute("SELECT * FROM t1").fetchall()

cur.execute("""
SELECT a, b, c, group_concat(b, '.') OVER (
    ORDER BY c ROWS BETWEEN 1 PRECEDING AND 1 FOLLOWING
) FROM t1;
""").fetchall()

cur.execute("""
SELECT a, b, group_concat(b, '+') OVER (
    PARTITION BY c ORDER BY a
) AS group_concat FROM t1;
""").fetchall()

