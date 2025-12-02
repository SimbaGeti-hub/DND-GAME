"""Combat system for D&D encounters.

This module manages combat encounters between entities (players and enemies),
including initiative rolling, attack resolution, and turn management.
"""

from dndgame.dice import roll
from dndgame.entity import Entity


class Combat:
    """Manages combat between two entities.
    
    Attributes:
        entity1: The first combatant (usually the player).
        entity2: The second combatant (usually an enemy).
        round: Current combat round number.
        initiative_order: List determining turn order.
    
    Examples:
        >>> from dndgame.character import Character
        >>> from dndgame.enemy import create_goblin
        >>> player = Character("Hero", "Human", 10)
        >>> goblin = create_goblin()
        >>> combat = Combat(player, goblin)
        >>> combat.roll_initiative()
        [player, goblin]
    """
    
    def __init__(self, entity1: Entity, entity2: Entity) -> None:
        """Initialize a combat encounter.
        
        Args:
            entity1: The first combatant.
            entity2: The second combatant.
        """
        self.entity1: Entity = entity1
        self.entity2: Entity = entity2
        self.round: int = 0
        self.initiative_order: list[Entity] = []

    def roll_initiative(self) -> list[Entity]:
        """Roll initiative to determine combat turn order.
        
        Both combatants roll d20 + DEX modifier.
        The higher roll goes first. Ties go to entity1.
        
        Returns:
            List of combatants in turn order.
        
        Examples:
            >>> combat = Combat(player, enemy)
            >>> order = combat.roll_initiative()
            >>> print(f"{order[0].name} goes first!")
            Hero goes first!
        """
        init1: int = roll(20, 1) + self.entity1.get_modifier("DEX")
        init2: int = roll(20, 1) + self.entity2.get_modifier("DEX")

        if init1 >= init2:
            self.initiative_order = [self.entity1, self.entity2]
        else:
            self.initiative_order = [self.entity2, self.entity1]

        return self.initiative_order

    def attack(self, attacker: Entity, defender: Entity) -> int:
        """Resolve an attack from attacker to defender.
        
        The attacker rolls d20 + STR modifier to hit.
        If the roll meets or exceeds the defender's AC, roll weapon damage.
        Weapon damage is currently hardcoded to 1d6.
        
        Args:
            attacker: The attacking entity.
            defender: The defending entity.
        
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
            defender.take_damage(damage)
            return damage
        return 0
    
    def run_round(self) -> None:
        """Execute one round of combat.
        
        Each combatant takes their turn in initiative order.
        Prints combat messages and updates HP.
        """
        self.round += 1
        print(f"\n--- Round {self.round} ---")
        
        for attacker in self.initiative_order:
            # Determine defender
            defender = self.entity2 if attacker == self.entity1 else self.entity1
            
            # Check if defender is still alive
            if not defender.is_alive():
                break
            
            # Perform attack
            print(f"{attacker.name} attacks {defender.name}!")
            damage = self.attack(attacker, defender)
            
            if damage > 0:
                print(f"Hit! {defender.name} takes {damage} damage. ({defender.hp} HP remaining)")
            else:
                print("Miss!")
            
            # Check if defender was defeated
            if not defender.is_alive():
                print(f"\n{defender.name} has been defeated!")
                break
    
    def run_combat(self) -> Entity:
        """Run the complete combat encounter.
        
        Continues until one combatant is defeated.
        
        Returns:
            The winning entity.
        
        Examples:
            >>> winner = combat.run_combat()
            >>> if winner == player:
            ...     print("Victory!")
            Victory!
        """
        print(f"\n{'='*50}")
        print(f"COMBAT: {self.entity1.name} vs {self.entity2.name}")
        print(f"{'='*50}\n")
        
        self.roll_initiative()
        print(f"Initiative order: {', '.join([e.name for e in self.initiative_order])}\n")
        
        while self.entity1.is_alive() and self.entity2.is_alive():
            self.run_round()
        
        # Return the winner
        if self.entity1.is_alive():
            return self.entity1
        else:
            return self.entity2