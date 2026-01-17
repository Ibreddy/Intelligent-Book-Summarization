
import sqlite3, hashlib
from db import get_conn

def hash_pw(p): return hashlib.sha256(p.encode()).hexdigest()

def register(u, p):
    try:
        conn = get_conn()
        conn.execute("INSERT INTO users VALUES (NULL,?,?)",(u,hash_pw(p)))
        conn.commit(); conn.close()
        return True
    except:
        return False

def login(u, p):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username=? AND password=?",(u,hash_pw(p)))
    res = cur.fetchone()
    conn.close()
    return res is not None
