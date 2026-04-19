import requests

def get_pokemon(name):
    url = f"https://pokeapi.co/api/v2/pokemon/{name.lower()}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        print(f"\nName: {data['name'].title()}")
        print(f"ID: {data['id']}")
        print(f"Height: {data['height']}")
        print(f"Weight: {data['weight']}")
        print("Types:")
        for t in data['types']:
            print(" -", t['type']['name'])
        print("\nBase Stats:")
        for stat in data['stats']:
            stat_name = stat['stat']['name']
            stat_value = stat['base_stat']
            print(f" - {stat_name.title()}: {stat_value}")

        artwork_url = data['sprites']['other']['official-artwork']['front_default']
        print(f"\nArtwork URL: {artwork_url}")

        data['abilities']


    else:
        print("Pokémon not found. Check the name and try again.")

while True:
    pokemon_name = input("\nEnter a Pokémon name (or 'quit' to exit): ")

    if pokemon_name.lower() == "quit":
        print("Goodbye!")
        break

    get_pokemon(pokemon_name)

