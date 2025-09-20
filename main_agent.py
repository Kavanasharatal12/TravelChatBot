from tools.weather_tool import get_weather
from tools.sightseeing_tool import get_sightseeing
from tools.hotel_tool import get_hotels
from tools.route_tool import get_routes

def estimate_budget(days: int) -> str:
    total = 3200 * days
    return f"💰 For a {days}-day trip, an average budget would be ₹{total} (excluding flights)."

def get_local_greeting(location: str) -> str:
    greetings = {
        "kashmir": "Khus amadeed! (Welcome in Kashmiri)"
    }
    return greetings.get(location.lower(), "Welcome!")

def chatbot():
    print("🤖 Hello! I'm your AI-powered Travel Planner.")
    print("🌍 I’ll help you plan a complete trip including routes, hotels, sightseeing, and more!")
    print("✏️ To start, type something like: 'I want to go to Kashmir for 3 days'. Type 'exit' to quit.\n")

    destination = ""
    days = 0
    answered = {k: False for k in ["travel", "hotel", "sightseeing", "weather", "budget"]}

    while True:
        user_input = input("You: ").strip().lower()
        if user_input in ["exit", "quit"]:
            print("👋 Thank you for using Travel Planner Agent! Bon voyage!")
            break

        if not destination:
            if "to" in user_input and "day" in user_input:
                destination = user_input.split("to")[-1].split("for")[0].strip()
                try:
                    days = int(user_input.split("for")[1].split()[0])
                except:
                    days = 3
                print(f"\n🤖 Great! Planning {days} days in {destination.title()}. {get_local_greeting(destination)} 🇮🇳")
                print("🧭 What would you like to know first? (travel, hotel, sightseeing, weather, budget)")
            else:
                print("🤖 Please tell me your plan like: 'I want to go to any place for number of days days.'")
            continue

        if "travel" in user_input:
            print(get_routes(destination) + "\n")
            answered["travel"] = True
        elif "hotel" in user_input or "stay" in user_input:
            print(get_hotels(destination) + "\n")
            answered["hotel"] = True
        elif "sightseeing" in user_input or "see" in user_input:
            print(get_sightseeing(destination) + "\n")
            answered["sightseeing"] = True
        elif "weather" in user_input:
            print(get_weather(destination) + "\n")
            answered["weather"] = True
        elif "budget" in user_input or "cost" in user_input:
            print(estimate_budget(days) + "\n")
            answered["budget"] = True
        elif "package" in user_input or "plan" in user_input or "summary" in user_input:
            print("🤖 What would you like included in your plan? (say 'everything' or list: travel, hotel...)")
        elif any(word in user_input for word in ["yes", "everything", "generate", "show all", "final"]):
            print("\n🎁 Your Personalized Travel Package:\n")
            print(f"📍 Destination: {destination.title()} ({days} days)")
            if answered["travel"]:
                print(get_routes(destination) + "\n")
            if answered["hotel"]:
                print(get_hotels(destination) + "\n")
            if answered["sightseeing"]:
                print(get_sightseeing(destination) + "\n")
            if answered["weather"]:
                print(get_weather(destination) + "\n")
            if answered["budget"]:
                print(estimate_budget(days) + "\n")
            print("✅ Your itinerary is ready! Let me know if you'd like to change anything.")
        else:
            print("🤖 I can help with: travel, hotel, sightseeing, weather, budget. Or say 'show package'.")
if __name__ == "__main__":
    chatbot()
