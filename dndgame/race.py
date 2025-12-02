"""Race system for D&D characters.

This module defines the base Race class and specific race implementations
with their unique stat bonuses and characteristics.
"""

from abc import ABC, abstractmethod


class Race(ABC):
    """Abstract base class for character races.
    
    All races must implement methods to provide their name and stat bonuses.
    This makes adding new races easy - just create a new subclass!
    """
    
    @property
    @abstractmethod
    def name(self) -> str:
        """Return the race name."""
        pass
    
    @abstractmethod
    def get_stat_bonuses(self) -> dict[str, int]:
        """Return stat bonuses for this race.
        
        Returns:
            Dictionary mapping stat names to bonus values.
            Example: {"STR": 2, "CON": 1}
        """
        pass
    
    @property
    def description(self) -> str:
        """Return a description of the race."""
        return f"A member of the {self.name} race."


class Human(Race):
    """Humans are versatile and adaptable.
    
    Stat Bonuses: +1 to all stats
    """
    
    @property
    def name(self) -> str:
        return "Human"
    
    def get_stat_bonuses(self) -> dict[str, int]:
        """Humans get +1 to all ability scores."""
        return {
            "STR": 1,
            "DEX": 1,
            "CON": 1,
            "INT": 1,
            "WIS": 1,
            "CHA": 1
        }
    
    @property
    def description(self) -> str:
        return "Humans are versatile and ambitious, excelling in any path they choose."


class Elf(Race):
    """Elves are graceful and perceptive.
    
    Stat Bonuses: +2 DEX
    """
    
    @property
    def name(self) -> str:
        return "Elf"
    
    def get_stat_bonuses(self) -> dict[str, int]:
        """Elves get +2 to Dexterity."""
        return {"DEX": 2}
    
    @property
    def description(self) -> str:
        return "Elves are graceful and perceptive, with keen senses and an affinity for nature."


class Dwarf(Race):
    """Dwarves are hardy and resilient.
    
    Stat Bonuses: +2 CON
    """
    
    @property
    def name(self) -> str:
        return "Dwarf"
    
    def get_stat_bonuses(self) -> dict[str, int]:
        """Dwarves get +2 to Constitution."""
        return {"CON": 2}
    
    @property
    def description(self) -> str:
        return "Dwarves are stout and hardy, known for their resilience and craftsmanship."


class Halfling(Race):
    """Halflings are lucky and nimble.
    
    Stat Bonuses: +2 DEX
    """
    
    @property
    def name(self) -> str:
        return "Halfling"
    
    def get_stat_bonuses(self) -> dict[str, int]:
        """Halflings get +2 to Dexterity."""
        return {"DEX": 2}
    
    @property
    def description(self) -> str:
        return "Halflings are small, nimble folk known for their luck and courage."


# Dictionary to easily create races by name
AVAILABLE_RACES: dict[str, type[Race]] = {
    "human": Human,
    "elf": Elf,
    "dwarf": Dwarf,
    "halfling": Halfling,
}


def create_race(race_name: str) -> Race:
    """Factory function to create a race instance by name.
    
    Args:
        race_name: Name of the race (case-insensitive).
    
    Returns:
        An instance of the requested race.
    
    Raises:
        ValueError: If the race name is not recognized.
    
    Examples:
        >>> race = create_race("elf")
        >>> print(race.name)
        Elf
        >>> print(race.get_stat_bonuses())
        {'DEX': 2}
    """
    race_name_lower = race_name.lower()
    if race_name_lower not in AVAILABLE_RACES:
        available = ", ".join(AVAILABLE_RACES.keys())
        raise ValueError(
            f"Unknown race: {race_name}. Available races: {available}"
        )
    return AVAILABLE_RACES[race_name_lower]()