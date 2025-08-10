import requests
import json

def get_pokemon_data(pokemon_identifier):
    url = f'https://pokeapi.co/api/v2/pokemon/{pokemon_identifier}'

    try:
        response = requests.get(url, verify=False)
        if response.status_code == 200:
            data = response.json()
            pokemon = {
                'name': data['name'],
                'pokemon_id': data['id'],
                'hp': data['stats'][0]['base_stat'],
                'attack': data['stats'][1]['base_stat'],
                'sprite_url': data['sprites']['other']['dream_world']['front_default'],
                'pokemon_type': data['types'][0]['type']['name']
            } 
            return pokemon
        else: 
            print(f"Failed to catch {pokemon_identifier}")
            return None
    except requests.exceptions.SSLError:
        print("SSL connection failed. Using backup data.")
        return None
    except Exception as e:
        print(f"Error fetching Pokemon data: {e}")
        return None
    
        backup_pokemon = {
            'bulbasaur': {
                'name': 'bulbasaur',
                'pokemon_id': 1,
                'hp': 45,
                'attack': 49,
                'sprite_url': 'https://pokeapi.co/media/sprites/pokemon/other/dream-world/1.svg',
                'pokemon_type': 'grass'
            },
            'charmander': {
                'name': 'charmander',
                'pokemon_id': 4,
                'hp': 39,
                'attack': 52,
                'sprite_url': 'https://pokeapi.co/media/sprites/pokemon/other/dream-world/4.svg',
                'pokemon_type': 'fire'
            },
            'squirtle': {
                'name': 'squirtle',
                'pokemon_id': 7,
                'hp': 44,
                'attack': 48,
                'sprite_url': 'https://pokeapi.co/media/sprites/pokemon/other/dream-world/7.svg',
                'pokemon_type': 'water'
            }
        }
        return backup_pokemon.get(str(pokemon_identifier).lower())
    except Exception as e:
        print(f"Error fetching Pokemon data: {e}")
        return None