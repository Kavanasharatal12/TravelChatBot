import sqlite3

def get_routes(location: str) -> str:
    conn = sqlite3.connect("data/travel_data.db")
    c = conn.cursor()
    c.execute("SELECT mode, name, timing, fare FROM routes WHERE location=?", (location.lower(),))
    rows = c.fetchall()
    conn.close()

    if not rows:
        return "No travel routes available."

    lines = []
    for mode, name, time, fare in rows:
        icon = "✈️" if mode == "flight" else "🚆"
        lines.append(f"{icon} {mode.title()}: {name} at {time} – {fare}")
    return "🚍 Travel Options:\n" + "\n".join(lines)
