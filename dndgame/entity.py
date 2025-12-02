"""Base entity class for all combatants in the D&D game.

This module defines the Entity base class that both Characters and Enemies inherit from,
providing common functionality for combat, HP management, and ability scores.
"""

from abc import ABC, abstractmethod


class Entity(ABC):
    """Abstract base class for all entities that can participate in combat.
    
    This class provides common functionality for both player characters and enemies,
    including hit points, ability scores, armor class, and combat methods.
    
    Attributes:
        name: The entity's name.
        stats: Dictionary mapping stat names to values (STR, DEX, CON, INT, WIS, CHA).
        hp: Current hit points.
        max_hp: Maximum hit points.
        armor_class: The AC value that attacks must meet or exceed to hit.
        level: Entity level (for future expansion).
    """
    
    def __init__(self, name: str) -> None:
        """Initialize an entity with a name.
        
        Subclasses should call this and then set up stats, HP, etc.
        
        Args:
            name: The entity's name.
        """
        self.name: str = name
        self.stats: dict[str, int] = {}
        self.hp: int = 0
        self.max_hp: int = 0
        self.armor_class: int = 10
        self.level: int = 1
    
    def get_modifier(self, stat: str) -> int:
        """Calculate ability modifier from a stat value.
        
        In D&D, ability modifiers are calculated as (stat - 10) // 2.
        For example, a stat of 16 gives a modifier of +3.
        
        Args:
            stat: The stat name (e.g., "STR", "DEX", "CON").
        
        Returns:
            The ability modifier for the given stat.
        
        Examples:
            >>> entity = SomeEntity("Test")
            >>> entity.stats["STR"] = 16
            >>> entity.get_modifier("STR")
            3
        """
        return (self.stats[stat] - 10) // 2
    
    def take_damage(self, amount: int) -> None:
        """Reduce HP by the given amount.
        
        HP cannot go below 0.
        
        Args:
            amount: The amount of damage to take.
        
        Examples:
            >>> entity = SomeEntity("Test")
            >>> entity.hp = 10
            >>> entity.take_damage(5)
            >>> print(entity.hp)
            5
        """
        self.hp = max(0, self.hp - amount)
    
    def heal(self, amount: int) -> None:
        """Restore HP by the given amount.
        
        HP cannot exceed max_hp.
        
        Args:
            amount: The amount of HP to restore.
        
        Examples:
            >>> entity = SomeEntity("Test")
            >>> entity.hp = 5
            >>> entity.max_hp = 10
            >>> entity.heal(3)
            >>> print(entity.hp)
            8
        """
        self.hp = min(self.max_hp, self.hp + amount)
    
    def is_alive(self) -> bool:
        """Check if the entity is still alive.
        
        Returns:
            True if HP > 0, False otherwise.
        
        Examples:
            >>> entity = SomeEntity("Test")
            >>> entity.hp = 5
            >>> entity.is_alive()
            True
            >>> entity.hp = 0
            >>> entity.is_alive()
            False
        """
        return self.hp > 0
    
    @abstractmethod
    def __str__(self) -> str:
        """Return a string representation of the entity.
        
        Subclasses must implement this to provide entity-specific information.
        """
        pass