import sqlite3, os

os.makedirs("data", exist_ok=True)
conn = sqlite3.connect("data/travel_data.db")
c = conn.cursor()

# Hotels
c.execute('''CREATE TABLE IF NOT EXISTS hotels (
    location TEXT,
    name TEXT,
    rating REAL
)''')

# Routes
c.execute('''CREATE TABLE IF NOT EXISTS routes (
    location TEXT,
    mode TEXT,
    name TEXT,
    timing TEXT,
    fare TEXT
)''')

hotels = [
    ("kashmir", "Kashmir Paradise", 4.5),
    ("kashmir", "Snowland Hotel", 4.3),
    ("kashmir", "Heritage View Resort", 4.6)
]

routes = [
    ("kashmir", "train", "Kashmir Express", "8:00 AM", "₹1200"),
    ("kashmir", "flight", "IndiGo 6E-105", "2:30 PM", "₹4500")
]

c.executemany("INSERT INTO hotels VALUES (?, ?, ?)", hotels)
c.executemany("INSERT INTO routes VALUES (?, ?, ?, ?, ?)", routes)

conn.commit()
conn.close()
