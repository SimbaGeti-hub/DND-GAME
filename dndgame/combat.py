"""Combat system for D&D encounters.

This module manages combat encounters between the player and enemies,
including initiative rolling and attack resolution.
"""

from typing import Any
from dndgame.dice import roll


class Combat:
    """Manages combat between player and enemy.
    
    Attributes:
        player: The player character.
        enemy: The enemy character.
        round: Current combat round number.
        initiative_order: List determining turn order.
    
    Examples:
        >>> player = Character("Hero", "Human", 10)
        >>> enemy = Character("Goblin", "Goblin", 7)
        >>> combat = Combat(player, enemy)
        >>> combat.roll_initiative()
        [player, enemy]
    """
    
    def __init__(self, player: Any, enemy: Any) -> None:
        """Initialize a combat encounter.
        
        Args:
            player: The player character.
            enemy: The enemy to fight.
        """
        self.player: Any = player
        self.enemy: Any = enemy
        self.round: int = 0
        self.initiative_order: list[Any] = []

    def roll_initiative(self) -> list[Any]:
        """Roll initiative to determine combat turn order.
        
        Both the player and enemy roll d20 + DEX modifier.
        The higher roll goes first. Ties go to the player.
        
        Returns:
            List of combatants in turn order.
        
        Examples:
            >>> combat = Combat(player, enemy)
            >>> order = combat.roll_initiative()
            >>> print(f"{order[0].name} goes first!")
            Hero goes first!
        """
        player_init: int = roll(20, 1) + self.player.get_modifier("DEX")
        enemy_init: int = roll(20, 1) + self.enemy.get_modifier("DEX")

        if player_init >= enemy_init:
            self.initiative_order = [self.player, self.enemy]
        else:
            self.initiative_order = [self.enemy, self.player]

        return self.initiative_order

    def attack(self, attacker: Any, defender: Any) -> int:
        """Resolve an attack from attacker to defender.
        
        The attacker rolls d20 + STR modifier to hit.
        If the roll meets or exceeds the defender's AC, roll weapon damage.
        Weapon damage is currently hardcoded to 1d6.
        
        Args:
            attacker: The attacking combatant.
            defender: The defending combatant.
        
        Returns:
            The damage dealt (0 if the attack missed).
        
        Examples:
            >>> damage = combat.attack(player, enemy)
            >>> if damage > 0:
            ...     print(f"Hit for {damage} damage!")
            ... else:
            ...     print("Miss!")
            Hit for 4 damage!
        """
        attack_roll: int = roll(20, 1) + attacker.get_modifier("STR")
        weapon_max_damage: int = 6
        if attack_roll >= defender.armor_class:
            damage: int = roll(weapon_max_damage, 1)
            defender.hp -= damage
            return damage
        return 0
    