"""Main entry point for the D&D Adventure game.

This is the main.py file with updates to support the new Halfling race.
Look for the comments that say "UPDATED" to see what changed.
"""

from dndgame.character import Character
from dndgame.combat import Combat


def create_character():
    """Create a player character through user input."""
    name = input("Enter your character's name: ")
    
    # UPDATED: Added "halfling" to the options
    print("\nChoose your race:")
    print("1. Human (+1 to all stats)")
    print("2. Elf (+2 DEX)")
    print("3. Dwarf (+2 CON)")
    print("4. Halfling (+2 DEX)")  # NEW!
    
    # UPDATED: Accept "4" as a valid choice
    race_choice = input("Enter 1, 2, 3, or 4: ")
    
    race_map = {
        "1": "human",
        "2": "elf",
        "3": "dwarf",
        "4": "halfling"  # NEW!
    }
    
    race = race_map.get(race_choice, "human")
    
    character = Character(name, race, base_hp=10)
    character.roll_stats()
    character.apply_racial_bonuses()
    
    print(f"\n{character.name} the {character.race.name} has been created!")
    print(f"HP: {character.hp}/{character.max_hp}")
    print("Stats:", character.stats)
    
    return character


def simple_combat(player, enemy):
    """Run a simple combat encounter."""
    print(f"\n{'='*50}")
    print(f"COMBAT: {player.name} vs {enemy.name}")
    print(f"{'='*50}\n")
    
    combat = Combat(player, enemy)
    combat.roll_initiative()
    
    print(f"Initiative order: {', '.join([c.name for c in combat.initiative_order])}\n")
    
    round_num = 1
    while player.hp > 0 and enemy.hp > 0:
        print(f"--- Round {round_num} ---")
        
        # Player attacks
        print(f"{player.name} attacks!")
        damage = combat.attack(player, enemy)
        if damage > 0:
            print(f"Hit! {enemy.name} takes {damage} damage. ({enemy.hp} HP remaining)")
        else:
            print(f"Miss!")
        
        if enemy.hp <= 0:
            print(f"\n{enemy.name} has been defeated!")
            break
        
        print()
        round_num += 1
    
    if player.hp <= 0:
        print(f"\n{player.name} has been defeated!")
        return False
    return True


def main():
    """Main game loop."""
    print("Welcome to D&D Adventure!")
    print("="*50)
    
    player = create_character()
    
    # Create a goblin enemy (temporarily using "human" race)
    # TODO: Replace with proper Enemy class later
    goblin = Character("Goblin", "human", base_hp=7)
    goblin.stats = {"STR": 8, "DEX": 14, "CON": 10, "INT": 10, "WIS": 8, "CHA": 8}
    goblin.hp = 7
    goblin.max_hp = 7
    goblin.armor_class = 15
    
    # Run combat
    victory = simple_combat(player, goblin)
    
    if victory:
        print("\n🎉 Victory! You have defeated the goblin!")
    else:
        print("\n💀 Defeat! Better luck next time!")


if __name__ == "__main__":
    main()