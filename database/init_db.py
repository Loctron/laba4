import sqlite3
import os
import json

from rule_generator import RuleGenerator

DB_PATH = "data/fuzzy.db"


def init_db():

    os.makedirs("data", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("DROP TABLE IF EXISTS variables")
    cur.execute("DROP TABLE IF EXISTS terms")
    cur.execute("DROP TABLE IF EXISTS rules")

    cur.execute("""
        CREATE TABLE variables(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            variable_type TEXT,
            min_value REAL,
            max_value REAL
        )
    """)

    cur.execute("""
        CREATE TABLE terms(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            variable_id INTEGER,
            name TEXT,
            mf_type TEXT,
            p1 REAL,
            p2 REAL,
            p3 REAL,
            p4 REAL
        )
    """)

    cur.execute("""
        CREATE TABLE rules(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            condition TEXT,
            conclusion TEXT
        )
    """)

    conn.commit()

    vars_ = [
        ("НАДЁЖНОСТЬ", "input"),
        ("ВРЕД", "input"),
        ("РИСК", "output")
    ]

    ids = {}

    for n, t in vars_:
        cur.execute(
            "INSERT INTO variables(name, variable_type, min_value, max_value) VALUES(?,?,0,100)",
            (n, t)
        )
        ids[n] = cur.lastrowid

    terms = [
        ("ОЧЕНЬ НИЗКАЯ", 0, 0, 15, 30),
        ("НИЗКАЯ", 15, 30, 40, 55),
        ("СРЕДНЯЯ", 40, 50, 60, 70),
        ("ВЫСОКАЯ", 60, 75, 85, 90),
        ("ОЧЕНЬ ВЫСОКАЯ", 80, 90, 100, 100)
    ]

    for var in ids.values():
        for name, a, b, c, d in terms:
            cur.execute("""
                INSERT INTO terms(variable_id,name,mf_type,p1,p2,p3,p4)
                VALUES(?,?,?,?,?,?,?)
            """, (var, name, "trapezoidal", a, b, c, d))

    rules = RuleGenerator().generate()

    for r in rules:
        cond = [
            {"variable": "НАДЁЖНОСТЬ", "term": r[0]},
            {"variable": "ВРЕД", "term": r[1]}
        ]
        concl = {"variable": "РИСК", "term": r[2]}

        cur.execute(
            "INSERT INTO rules(condition,conclusion) VALUES(?,?)",
            (json.dumps(cond, ensure_ascii=False),
             json.dumps(concl, ensure_ascii=False))
        )

    conn.commit()
    conn.close()