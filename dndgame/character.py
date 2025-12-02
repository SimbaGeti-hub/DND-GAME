"""Character creation and management for D&D combat system.

This module handles player character creation, stat rolling,
racial bonuses, and character attributes.
"""

from dndgame.dice import roll
from dndgame.race import Race, create_race


class Character:
    """Represents a player character in the D&D game.
    
    Attributes:
        name: The character's name.
        race: The character's Race object.
        stats: Dictionary mapping stat names to values (STR, DEX, CON, INT, WIS, CHA).
        base_hp: The base hit points before constitution modifier.
        hp: Current hit points.
        max_hp: Maximum hit points.
        level: Character level (currently always 1).
        armor_class: The AC value that attacks must meet or exceed to hit.
    
    Examples:
        >>> char = Character("Thorin", "Dwarf", 10)
        >>> char.roll_stats()
        >>> char.apply_racial_bonuses()
        >>> print(f"{char.name} the {char.race.name} has {char.hp} HP")
        Thorin the Dwarf has 12 HP
    """
    
    def __init__(self, name: str, race: str, base_hp: int) -> None:
        """Initialize a new character.
        
        Args:
            name: The character's name.
            race: The character's race name (e.g., "Human", "Elf", "Dwarf").
            base_hp: Base hit points before modifiers.
        """
        self.name: str = name
        self.race: Race = create_race(race)  # Now a Race object!
        self.stats: dict[str, int] = {}
        self.base_hp: int = base_hp
        self.hp: int = 0
        self.max_hp: int = 0
        self.level: int = 1
        self.armor_class: int = 10

    def get_modifier(self, stat: str) -> int:
        """Calculate ability modifier from a stat value.
        
        In D&D, ability modifiers are calculated as (stat - 10) // 2.
        For example, a stat of 16 gives a modifier of +3.
        
        Args:
            stat: The stat name (e.g., "STR", "DEX", "CON").
        
        Returns:
            The ability modifier for the given stat.
        
        Examples:
            >>> char = Character("Test", "Human", 10)
            >>> char.stats["STR"] = 16
            >>> char.get_modifier("STR")
            3
        """
        return (self.stats[stat] - 10) // 2

    def roll_stats(self) -> None:
        """Roll stats for the character.
        
        Rolls 3d6 for each of the six ability scores:
        STR (Strength), DEX (Dexterity), CON (Constitution),
        INT (Intelligence), WIS (Wisdom), CHA (Charisma).
        
        Also calculates max HP as base_hp + CON modifier.
        """
        print("Rolling stats...\n")
        stats: list[str] = ["STR", "DEX", "CON", "INT", "WIS", "CHA"]
        for stat in stats:
            print(f"Rolling {stat}...")
            self.stats[stat] = roll(6, 3)

        self.max_hp = self.base_hp + self.get_modifier("CON")
        self.hp = self.max_hp

    def apply_racial_bonuses(self) -> None:
        """Apply racial stat bonuses to the character.
        
        Uses the race object to get bonuses. This is much cleaner
        than the old if/elif chain and makes adding new races trivial!
        """
        bonuses = self.race.get_stat_bonuses()
        for stat, bonus in bonuses.items():
            if stat in self.stats:
                self.stats[stat] += bonus
                print(f"{self.race.name} racial bonus: +{bonus} {stat}")