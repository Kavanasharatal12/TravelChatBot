def get_sightseeing(location: str) -> str:
    sights = {
        "kashmir": [
            "Dal Lake (shikara ride & floating gardens)",
            "Gulmarg (snow & gondola ride)",
            "Sonamarg (golden meadows & trekking)",
            "Pahalgam (lush valleys & Lidder River)",
            "Betaab Valley (Bollywood famous spot)",
            "Aru Valley (quiet mountain retreat)"
        ]
    }
    items = sights.get(location.lower(), [])
    if not items:
        return "Sorry, I don’t have sightseeing info for that location."
    return "📸 Must-See Places:\n" + "\n".join(f"- {spot}" for spot in items)
