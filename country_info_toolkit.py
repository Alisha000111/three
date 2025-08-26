def get_capital(country):
    """Get the capital of a country"""
    capitals = {
        "pakistan": "Islamabad",
        "india": "New Delhi",
        "united states": "Washington D.C.",
        "united kingdom": "London",
        "france": "Paris",
        "germany": "Berlin",
        "japan": "Tokyo",
        "china": "Beijing",
        "australia": "Canberra",
        "canada": "Ottawa",
        "brazil": "Brasilia",
        "russia": "Moscow",
        "turkey": "Ankara",
        "iran": "Tehran",
        "saudi arabia": "Riyadh",
        "egypt": "Cairo",
        "south africa": "Pretoria",
        "spain": "Madrid",
        "italy": "Rome"
    }
    return capitals.get(country.lower(), "Capital not found in database")
def get_language(country):
    """Get the language of a country"""
    languages = {
        "pakistan": "Urdu",
        "india": "Hindi, English",
        "united states": "English",
        "united kingdom": "English",
        "france": "French",
        "germany": "German",
        "japan": "Japanese",
        "china": "Mandarin",
        "australia": "English",
        "canada": "English, French",
        "brazil": "Portuguese",
        "russia": "Russian",
        "turkey": "Turkish",
        "iran": "Persian",
        "saudi arabia": "Arabic",
        "egypt": "Arabic",
        "south africa": "English, Afrikaans, Zulu, Xhosa",
        "spain": "Spanish",
        "italy": "Italian"
    }
    return languages.get(country.lower(), "Language not found in database")
def get_population(country):
    """Get the population of a country"""
    populations = {
        "pakistan": "242 million",
        "india": "1.4 billion",
        "united states": "332 million",
        "united kingdom": "67 million",
        "france": "68 million",
        "germany": "83 million",
        "japan": "125 million",
        "china": "1.4 billion",
        "australia": "26 million",
        "canada": "38 million",
        "brazil": "214 million",
        "russia": "144 million",
        "turkey": "85 million",
        "iran": "87 million",
        "saudi arabia": "35 million",
        "egypt": "109 million",
        "south africa": "60 million",
        "spain": "47 million",
        "italy": "59 million"
    }
    return populations.get(country.lower(), "Population data not available")
def get_country_info(country):
    """Orchestrator function that uses all three tools"""
    capital = get_capital(country)
    language = get_language(country)
    population = get_population(country)
    info = f"Country: {country.title()}\n"
    info += f"Capital: {capital}\n"
    info += f"Official Language(s): {language}\n"
    info += f"Population: {population}\n"
    return info
def main():
    print("Country Info Bot - Get information about any country!")
    print("Enter a country name or 'quit' to exit.")
    while True:
        country = input("\nEnter country name: ").strip()
        if country.lower() == 'quit':
            break
        if country:
            print(f"\nGetting information about {country}...")
            try:
                info = get_country_info(country)
                print(f"\n{info}")
            except Exception as e:
                print(f"Error: {e}")
        else:
            print("Please enter a valid country name.")
if __name__ == "__main__":
    main()