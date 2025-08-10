
import requests
import random
from inclass import get_pokemon_data



class Pokemon:
    """ Represent a simple Pokemon object, instead of a dictionary"""

    def __init__ (self, name, pokemon_id, hp, attack, sprite_url, pokemon_type):  
        self.name = name
        self.pokemon_id = pokemon_id
        self.hp = hp
        self.attack = attack
        self.sprite_url = sprite_url
        self.pokemon_type = pokemon_type

    def info(self):
        print(f"======================={self.name.title()}'s Info=======================")
        print(f"ID {self.pokemon_id}")
        print(f"Stats: HP- {self.hp} Attack- {self.attack}")
        print(f"Type: {self.pokemon_type}")
        print(f"Sprite: {self.sprite_url}")


class Player:

    def __init__(self, name):
        self.name = name 
        self.team = []

    def add_pokemon(self, pokemon):
        """Takes in a pokemon object, and adds it to the team if theres any room"""

        if len(self.team) < 6: 
            self.team.append(pokemon)
            print(f"{pokemon.name.title()} has been added to the squad! ")
            return True
        else: 
            print("The Team is full, remove a pokemon to make space.")
            return False
        
    def remove_pokemon(self, index):
        if len(self.team) > 0 and index < len(self.team):
            pokemon = self.team.pop(index)
            print(f"{pokemon.name} has succesfully be removed")
            return
        else:
            print("Invalid index")

    def show_collection(self):
        if not self.team:
            print("You have no Pokemon in your collection!")
            return
        
        print(f"\n{self.name}'s Pokemon Collection:")
        for i, pokemon in enumerate(self.team, 1):
            print(f"{i}. {pokemon.name.title()}")


class PokemonGame:
    def __init__(self):
        self.player = None 
        self.wild_pokemon = None 

    def start_game(self):
        """Starting Game, Creating and Storing our player"""
        print("Welcome to Pokemon CLI")
        name = input("Whats your name adventurer ")
        self.player = Player(name)

        print(f"Welcome {self.player.name}!")
        self.choose_starter()

    def choose_starter(self):
        
        while True:
            print("Choose your starting Pokemon")
            print("1. Bulbasaur")
            print("2. Charmander")
            print("3. Squirtle")
            poke_name = input("Enter your pokemon's name: ")
            poke_dict = get_pokemon_data(poke_name) 
            if poke_dict:
                pokemon = Pokemon(**poke_dict) 
                self.player.add_pokemon(pokemon)
                break
            else: 
                print("Invalid Pokename, TRY AGAIN!")

        self.main_game_loop()

    def main_game_loop(self):
        """Main Game loop menu"""
        while True:
            print("""
============= Menu ============
1.) Search for pokemon
2.) View Collection
3.) Remove Pokemon from collection
4.) Quit Game
""")
            choice = input("(1-4): ")
            if choice == '1':
                self.go_hunting()
            elif choice == '2':
                self.player.show_collection()
            elif choice == '3': 
                self.remove_ppkemon_menyu()
            elif choice == '4':
                print("Thanks for playing!")
                return 
        
    def go_hunting(self):

        print("\nGoing hunting for Pokemon")

        pokemon_id = random.randint(1, 151)
        poke_dict = get_pokemon_data(pokemon_id)

        if not poke_dict:
            print("No Pokemon found. Try again!")
            return

        self.wild_pokemon = Pokemon(**poke_dict)

        print(f"\n A wild {self.wild_pokemon.name.title()} appeared! ") 

        while True:
            print("\n 1. Try to catch")
            print("2. Flee")

            choice = input("\nWhat would you  like to do?")

            if choice == "1":
                self.try_catch_pokemon()
                break
            elif choice == '2':
                print("You fled from the wild Pokemon!")
                self.wild_pokemon = None 
                break
            else:
                print("Invalid choice. Enter 1 oe 2.")

    def try_catch_pokemon(self):

        if not self.wild_pokemon:
            print("No wild Pokemon to catch!")
            return 
        
        print("\nYou throw a Pokeball...")

        catch_rate = 0.25
        random_chance = random.random()

        print(f"Catch rate: {catch_rate * 100}%")

        if random_chance < catch_rate:
            if self.player.add_pokemon(self.wild_pokemon):
                print(f"Gotcha! {self.wild_pokemon.name.title()} was caught!")
            self.wild_pokemon = None
        else:
            print(f"Oh no! {self.wild_pokemon.name.title()} broke free!")
            print("The wild Pokemon got away!")
            self.wild_pokemon = None
    
    def remove_ppkemon_menyu(self):
        
        if not self.player.team:
            print("You have no Pokemon to remove!")
            return
        
        self.player.show_collection()

        try:
            choice = input("\nEnter the number of the Pokemon to remove (or 0 to cancel): ")
            choice = int(choice)

            if choice == 0:
                print("Cancelled.")
                return 

            index = choice - 1
            self.player.remove_pokemon(index)

        except ValueError:
            print("Invalid input. enter another number")
        except:
            print("An error occurred. Please try again.")           

if __name__ == "__main__":
    new_game = PokemonGame()

    new_game.start_game()