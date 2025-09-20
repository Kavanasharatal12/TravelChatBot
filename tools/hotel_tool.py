import sqlite3

def get_hotels(location: str) -> str:
    conn = sqlite3.connect("data/travel_data.db")
    c = conn.cursor()
    c.execute("SELECT name, rating FROM hotels WHERE location=?", (location.lower(),))
    rows = c.fetchall()
    conn.close()

    if not rows:
        return "No hotel data available."
    return "🏨 Top Hotels:\n" + "\n".join([f"- {name} ({rating}⭐)" for name, rating in rows])
