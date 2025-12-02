"""Main entry point for the D&D Adventure game.

This module handles the game flow, character creation, and combat encounters.
"""

from dndgame.character import Character
from dndgame.combat import Combat
from dndgame.enemy import create_goblin
from dndgame.utils import get_valid_choice, get_non_empty_string


def create_character() -> Character:
    """Create a player character through user input.
    
    Returns:
        A fully initialized Character with rolled stats and racial bonuses.
    """
    # Get character name with validation
    name = get_non_empty_string(
        "Enter your character's name: ",
        min_length=1,
        max_length=50,
        error_message="Name must be between 1 and 50 characters."
    )
    
    # Display race options
    print("\nChoose your race:")
    print("1. Human (+1 to all stats)")
    print("2. Elf (+2 DEX)")
    print("3. Dwarf (+2 CON)")
    print("4. Halfling (+2 DEX)")
    
    # Get race choice with validation
    race_choice = get_valid_choice(
        "Enter 1, 2, 3, or 4: ",
        valid_choices=["1", "2", "3", "4"],
        error_message="Please enter 1, 2, 3, or 4."
    )
    
    race_map = {
        "1": "human",
        "2": "elf",
        "3": "dwarf",
        "4": "halfling"
    }
    
    race = race_map[race_choice]
    
    # Create and initialize character
    character = Character(name, race, base_hp=10)
    character.roll_stats()
    character.apply_racial_bonuses()
    
    print(f"\n{character}")
    print(f"Stats: {character.stats}")
    
    return character


def main() -> None:
    """Main game loop."""
    print("Welcome to D&D Adventure!")
    print("="*50)
    
    # Create player character
    player = create_character()
    
    # Create goblin enemy using the factory function
    goblin = create_goblin()
    
    # Run combat using the Combat class
    combat = Combat(player, goblin)
    winner = combat.run_combat()
    
    # Display result
    if winner == player:
        print("\n🎉 Victory! You have defeated the goblin!")
    else:
        print("\n💀 Defeat! Better luck next time!")
        print("The goblin has slain you!")


if __name__ == "__main__":
    main()