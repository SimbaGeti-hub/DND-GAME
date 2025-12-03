"""Tests for the Character class."""

import pytest
from unittest.mock import patch
from dndgame.character import Character


class TestCharacterCreation:
    """Test character creation."""
    
    def test_character_with_human_race(self):
        """Test creating a human character."""
        char = Character("TestHero", "human", base_hp=10)
        assert char.name == "TestHero"
        assert char.race.name == "Human"
        assert char.base_hp == 10
        assert char.level == 1
        assert char.armor_class == 10
    
    def test_character_with_elf_race(self):
        """Test creating an elf character."""
        char = Character("Legolas", "elf", base_hp=10)
        assert char.name == "Legolas"
        assert char.race.name == "Elf"
    
    def test_character_with_dwarf_race(self):
        """Test creating a dwarf character."""
        char = Character("Gimli", "dwarf", base_hp=10)
        assert char.name == "Gimli"
        assert char.race.name == "Dwarf"
    
    def test_character_with_halfling_race(self):
        """Test creating a halfling character."""
        char = Character("Bilbo", "halfling", base_hp=10)
        assert char.name == "Bilbo"
        assert char.race.name == "Halfling"
    
    def test_character_with_invalid_race(self):
        """Test that invalid race raises ValueError."""
        with pytest.raises(ValueError):
            Character("BadChar", "orc", base_hp=10)


class TestRollStats:
    """Test stat rolling."""
    
    @patch('dndgame.character.roll')
    def test_roll_stats_sets_all_stats(self, mock_roll):
        """Test that roll_stats sets all six ability scores."""
        mock_roll.return_value = 12  # All rolls return 12
        
        char = Character("Test", "human", base_hp=10)
        char.roll_stats()
        
        assert "STR" in char.stats
        assert "DEX" in char.stats
        assert "CON" in char.stats
        assert "INT" in char.stats
        assert "WIS" in char.stats
        assert "CHA" in char.stats
        assert len(char.stats) == 6
    
    @patch('dndgame.character.roll')
    def test_roll_stats_calculates_hp(self, mock_roll):
        """Test that roll_stats calculates HP based on CON."""
        mock_roll.return_value = 14  # CON of 14 gives +2 modifier
        
        char = Character("Test", "human", base_hp=10)
        char.roll_stats()
        
        # base_hp (10) + CON modifier (+2) = 12
        assert char.max_hp == 12
        assert char.hp == 12
    
    @patch('dndgame.character.roll')
    def test_roll_stats_with_low_con(self, mock_roll):
        """Test HP calculation with low CON."""
        mock_roll.return_value = 8  # CON of 8 gives -1 modifier
        
        char = Character("Test", "human", base_hp=10)
        char.roll_stats()
        
        # base_hp (10) + CON modifier (-1) = 9
        assert char.max_hp == 9
        assert char.hp == 9


class TestApplyRacialBonuses:
    """Test racial bonus application."""
    
    @patch('dndgame.character.roll')
    def test_human_racial_bonuses(self, mock_roll):
        """Test that humans get +1 to all stats."""
        mock_roll.return_value = 10
        
        char = Character("TestHuman", "human", base_hp=10)
        char.roll_stats()
        char.apply_racial_bonuses()
        
        # All stats should be 11 (10 + 1)
        for stat in ["STR", "DEX", "CON", "INT", "WIS", "CHA"]:
            assert char.stats[stat] == 11
    
    @patch('dndgame.character.roll')
    def test_elf_racial_bonuses(self, mock_roll):
        """Test that elves get +2 DEX."""
        mock_roll.return_value = 10
        
        char = Character("TestElf", "elf", base_hp=10)
        char.roll_stats()
        char.apply_racial_bonuses()
        
        assert char.stats["DEX"] == 12  # 10 + 2
        assert char.stats["STR"] == 10  # No bonus
    
    @patch('dndgame.character.roll')
    def test_dwarf_racial_bonuses(self, mock_roll):
        """Test that dwarves get +2 CON."""
        mock_roll.return_value = 10
        
        char = Character("TestDwarf", "dwarf", base_hp=10)
        char.roll_stats()
        char.apply_racial_bonuses()
        
        assert char.stats["CON"] == 12  # 10 + 2
        assert char.stats["STR"] == 10  # No bonus
        # CON bonus affects HP: base_hp (10) + new CON modifier (+1) = 11
        assert char.max_hp == 11
    
    @patch('dndgame.character.roll')
    def test_halfling_racial_bonuses(self, mock_roll):
        """Test that halflings get +2 DEX."""
        mock_roll.return_value = 10
        
        char = Character("TestHalfling", "halfling", base_hp=10)
        char.roll_stats()
        char.apply_racial_bonuses()
        
        assert char.stats["DEX"] == 12  # 10 + 2
        assert char.stats["STR"] == 10  # No bonus


class TestCharacterInheritance:
    """Test that Character properly inherits from Entity."""
    
    @patch('dndgame.character.roll')
    def test_character_can_take_damage(self, mock_roll):
        """Test that character can use Entity's take_damage method."""
        mock_roll.return_value = 12
        
        char = Character("Test", "human", base_hp=10)
        char.roll_stats()
        initial_hp = char.hp
        
        char.take_damage(5)
        assert char.hp == initial_hp - 5
    
    @patch('dndgame.character.roll')
    def test_character_can_heal(self, mock_roll):
        """Test that character can use Entity's heal method."""
        mock_roll.return_value = 12
        
        char = Character("Test", "human", base_hp=10)
        char.roll_stats()
        char.take_damage(5)
        
        char.heal(3)
        assert char.hp == char.max_hp - 2
    
    @patch('dndgame.character.roll')
    def test_character_is_alive(self, mock_roll):
        """Test that character can use Entity's is_alive method."""
        mock_roll.return_value = 12
        
        char = Character("Test", "human", base_hp=10)
        char.roll_stats()
        
        assert char.is_alive() is True
        
        char.take_damage(100)
        assert char.is_alive() is False


class TestCharacterString:
    """Test string representation."""
    
    @patch('dndgame.character.roll')
    def test_character_str(self, mock_roll):
        """Test __str__ method."""
        mock_roll.return_value = 12
        
        char = Character("Aragorn", "human", base_hp=10)
        char.roll_stats()
        
        str_repr = str(char)
        assert "Aragorn" in str_repr
        assert "Human" in str_repr
        assert "Level 1" in str_repr