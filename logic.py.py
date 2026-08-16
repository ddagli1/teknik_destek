import sqlite3

DB_NAME = "destek.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS destek_talepleri (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            kullanici TEXT,
            departman TEXT,
            mesaj TEXT
        )
    ''')
    conn.commit()
    conn.close()

def talep_ekle(kullanici, departman, mesaj):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO destek_talepleri (kullanici, departman, mesaj) VALUES (?, ?, ?)',
        (kullanici, departman, mesaj)
    )
    conn.commit()
    conn.close()

def talepleri_getir():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM destek_talepleri')
    veriler = cursor.fetchall()
    conn.close()
    return veriler