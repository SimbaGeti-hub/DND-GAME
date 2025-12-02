"""Enemy entities for D&D combat encounters.

This module defines the Enemy class for creating monsters and NPCs
that the player can fight.
"""

from dndgame.entity import Entity


class Enemy(Entity):
    """Represents an enemy creature in the D&D game.
    
    Enemies are simpler than player characters - they have stats and HP
    but no race or class system.
    
    Attributes:
        name: The enemy's name (e.g., "Goblin", "Dragon").
        stats: Dictionary of ability scores.
        hp: Current hit points.
        max_hp: Maximum hit points.
        armor_class: AC for defense.
        level: Enemy level/challenge rating.
    
    Examples:
        >>> goblin = Enemy("Goblin")
        >>> goblin.set_stats({"STR": 8, "DEX": 14, "CON": 10, "INT": 10, "WIS": 8, "CHA": 8})
        >>> goblin.set_hp(7)
        >>> goblin.armor_class = 15
        >>> print(goblin)
        Goblin (HP: 7/7, AC: 15)
    """
    
    def __init__(self, name: str) -> None:
        """Initialize an enemy with a name.
        
        Args:
            name: The enemy's name.
        """
        super().__init__(name)
    
    def set_stats(self, stats: dict[str, int]) -> None:
        """Set the enemy's ability scores.
        
        Args:
            stats: Dictionary mapping stat names to values.
        
        Examples:
            >>> goblin = Enemy("Goblin")
            >>> goblin.set_stats({"STR": 8, "DEX": 14, "CON": 10, "INT": 10, "WIS": 8, "CHA": 8})
        """
        self.stats = stats
    
    def set_hp(self, hp: int) -> None:
        """Set the enemy's hit points.
        
        Args:
            hp: Hit points value (sets both current and max HP).
        
        Examples:
            >>> goblin = Enemy("Goblin")
            >>> goblin.set_hp(7)
            >>> print(goblin.hp, goblin.max_hp)
            7 7
        """
        self.hp = hp
        self.max_hp = hp
    
    def __str__(self) -> str:
        """Return a string representation of the enemy.
        
        Returns:
            String showing name, HP, and AC.
        
        Examples:
            >>> goblin = Enemy("Goblin")
            >>> goblin.set_hp(7)
            >>> goblin.armor_class = 15
            >>> print(goblin)
            Goblin (HP: 7/7, AC: 15)
        """
        return f"{self.name} (HP: {self.hp}/{self.max_hp}, AC: {self.armor_class})"


def create_goblin() -> Enemy:
    """Factory function to create a standard goblin enemy.
    
    Returns:
        A fully initialized goblin enemy.
    
    Examples:
        >>> goblin = create_goblin()
        >>> print(goblin.name)
        Goblin
        >>> print(goblin.hp)
        7
    """
    goblin = Enemy("Goblin")
    goblin.set_stats({
        "STR": 8,
        "DEX": 14,
        "CON": 10,
        "INT": 10,
        "WIS": 8,
        "CHA": 8
    })
    goblin.set_hp(7)
    goblin.armor_class = 15
    return goblin