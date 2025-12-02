"""Dice rolling utilities for D&D combat system.

This module provides functions for rolling dice with various mechanics
including standard rolls, advantage, and disadvantage.
"""

import random


def roll(dice_type: int, number_of_dice: int) -> int:
    """Roll dice and return the sum of all rolls.
    
    Args:
        dice_type: The type of dice to roll (e.g., 6 for d6, 20 for d20).
        number_of_dice: The number of dice to roll.
    
    Returns:
        The sum of all dice rolls.
    
    Examples:
        >>> roll(6, 3)  # Roll 3d6
        Rolling 3d6: [4, 2, 5] = 11
        11
    """
    rolls: list[int] = []
    total: int = 0
    for _ in range(number_of_dice):
        roll_result: int = random.randint(1, dice_type)
        rolls.append(roll_result)
        total += roll_result
    print(f"Rolling {number_of_dice}d{dice_type}: {rolls} = {total}")
    return total


def roll_with_advantage(dice_type: int) -> int:
    """Roll with advantage (roll twice, take highest).
    
    Advantage represents favorable conditions in D&D. When rolling with
    advantage, you roll the die twice and use the higher result.
    
    Args:
        dice_type: The type of dice to roll (e.g., 20 for d20).
    
    Returns:
        The higher of two dice rolls.
    
    Examples:
        >>> roll_with_advantage(20)
        Rolling 1d20: [15] = 15
        Rolling 1d20: [8] = 8
        15
    """
    roll1: int = roll(dice_type, 1)
    roll2: int = roll(dice_type, 1)
    return max(roll1, roll2)


def roll_with_disadvantage(dice_type: int) -> int:
    """Roll with disadvantage (roll twice, take lowest).
    
    Disadvantage represents unfavorable conditions in D&D. When rolling with
    disadvantage, you roll the die twice and use the lower result.
    
    Args:
        dice_type: The type of dice to roll (e.g., 20 for d20).
    
    Returns:
        The lower of two dice rolls.
    
    Examples:
        >>> roll_with_disadvantage(20)
        Rolling 1d20: [15] = 15
        Rolling 1d20: [8] = 8
        8
    """
    roll1: int = roll(dice_type, 1)
    roll2: int = roll(dice_type, 1)
    return min(roll1, roll2)