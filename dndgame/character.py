"""Character creation and management for D&D combat system.

This module handles player character creation, stat rolling,
racial bonuses, and character attributes.
"""

from dndgame.dice import roll
from dndgame.race import Race, create_race
from dndgame.entity import Entity


class Character(Entity):
    """Represents a player character in the D&D game.
    
    Characters are entities with additional features like races and stat rolling.
    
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
        super().__init__(name)
        self.race: Race = create_race(race)
        self.base_hp: int = base_hp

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
        
        Also recalculates max HP in case CON changed.
        """
        bonuses = self.race.get_stat_bonuses()
        for stat, bonus in bonuses.items():
            if stat in self.stats:
                self.stats[stat] += bonus
                print(f"{self.race.name} racial bonus: +{bonus} {stat}")
        
        # Recalculate HP in case CON bonus changed it
        self.max_hp = self.base_hp + self.get_modifier("CON")
        self.hp = self.max_hp
    
    def __str__(self) -> str:
        """Return a string representation of the character.
        
        Returns:
            String showing name, race, HP, and level.
        
        Examples:
            >>> char = Character("Thorin", "Dwarf", 10)
            >>> char.hp = 12
            >>> char.max_hp = 12
            >>> print(char)
            Thorin the Dwarf (Level 1, HP: 12/12)
        """
        return f"{self.name} the {self.race.name} (Level {self.level}, HP: {self.hp}/{self.max_hp})"