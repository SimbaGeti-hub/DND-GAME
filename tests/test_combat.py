"""Tests for the Combat class."""

import pytest
from unittest.mock import patch, MagicMock
from dndgame.combat import Combat
from dndgame.enemy import create_goblin
from dndgame.character import Character


@pytest.fixture
def mock_character():
    """Create a mock character for testing."""
    char = MagicMock()
    char.name = "TestHero"
    char.hp = 10
    char.max_hp = 10
    char.armor_class = 10
    char.stats = {"STR": 10, "DEX": 10, "CON": 10, "INT": 10, "WIS": 10, "CHA": 10}
    char.get_modifier = MagicMock(return_value=0)
    char.take_damage = MagicMock()
    char.is_alive = MagicMock(return_value=True)
    return char


@pytest.fixture
def mock_enemy():
    """Create a mock enemy for testing."""
    enemy = MagicMock()
    enemy.name = "Goblin"
    enemy.hp = 7
    enemy.max_hp = 7
    enemy.armor_class = 15
    enemy.stats = {"STR": 8, "DEX": 14, "CON": 10, "INT": 10, "WIS": 8, "CHA": 8}
    enemy.get_modifier = MagicMock(return_value=2)
    enemy.take_damage = MagicMock()
    enemy.is_alive = MagicMock(return_value=True)
    return enemy


class TestCombatCreation:
    """Test combat initialization."""
    
    def test_combat_creation(self, mock_character, mock_enemy):
        """Test creating a combat encounter."""
        combat = Combat(mock_character, mock_enemy)
        
        assert combat.entity1 == mock_character
        assert combat.entity2 == mock_enemy
        assert combat.round == 0
        assert combat.initiative_order == []


class TestRollInitiative:
    """Test initiative rolling."""
    
    @patch('dndgame.combat.roll')
    def test_roll_initiative_entity1_wins(self, mock_roll, mock_character, mock_enemy):
        """Test initiative when entity1 rolls higher."""
        mock_roll.side_effect = [15, 10]  # entity1 rolls 15, entity2 rolls 10
        mock_character.get_modifier.return_value = 0
        mock_enemy.get_modifier.return_value = 0
        
        combat = Combat(mock_character, mock_enemy)
        order = combat.roll_initiative()
        
        assert order == [mock_character, mock_enemy]
        assert combat.initiative_order == [mock_character, mock_enemy]
    
    @patch('dndgame.combat.roll')
    def test_roll_initiative_entity2_wins(self, mock_roll, mock_character, mock_enemy):
        """Test initiative when entity2 rolls higher."""
        mock_roll.side_effect = [10, 15]  # entity1 rolls 10, entity2 rolls 15
        mock_character.get_modifier.return_value = 0
        mock_enemy.get_modifier.return_value = 0
        
        combat = Combat(mock_character, mock_enemy)
        order = combat.roll_initiative()
        
        assert order == [mock_enemy, mock_character]
        assert combat.initiative_order == [mock_enemy, mock_character]
    
    @patch('dndgame.combat.roll')
    def test_roll_initiative_tie_goes_to_entity1(self, mock_roll, mock_character, mock_enemy):
        """Test that ties in initiative go to entity1."""
        mock_roll.side_effect = [15, 15]  # Both roll 15
        mock_character.get_modifier.return_value = 0
        mock_enemy.get_modifier.return_value = 0
        
        combat = Combat(mock_character, mock_enemy)
        order = combat.roll_initiative()
        
        assert order == [mock_character, mock_enemy]
    
    @patch('dndgame.combat.roll')
    def test_roll_initiative_with_dex_modifiers(self, mock_roll, mock_character, mock_enemy):
        """Test initiative with DEX modifiers."""
        mock_roll.side_effect = [10, 10]  # Same base roll
        mock_character.get_modifier.return_value = 1  # +1 DEX
        mock_enemy.get_modifier.return_value = 3  # +3 DEX
        
        combat = Combat(mock_character, mock_enemy)
        order = combat.roll_initiative()
        
        # entity2 has higher total initiative (10+3=13 vs 10+1=11)
        assert order == [mock_enemy, mock_character]


class TestAttack:
    """Test attack resolution."""
    
    @patch('dndgame.combat.roll')
    def test_attack_hits(self, mock_roll, mock_character, mock_enemy):
        """Test a successful attack."""
        mock_roll.side_effect = [20, 5]  # Attack roll: 20, Damage: 5
        mock_character.get_modifier.return_value = 0
        mock_enemy.armor_class = 10
        
        combat = Combat(mock_character, mock_enemy)
        damage = combat.attack(mock_character, mock_enemy)
        
        assert damage == 5
        mock_enemy.take_damage.assert_called_once_with(5)
    
    @patch('dndgame.combat.roll')
    def test_attack_misses(self, mock_roll, mock_character, mock_enemy):
        """Test a missed attack."""
        mock_roll.return_value = 5  # Attack roll: 5
        mock_character.get_modifier.return_value = 0
        mock_enemy.armor_class = 15
        
        combat = Combat(mock_character, mock_enemy)
        damage = combat.attack(mock_character, mock_enemy)
        
        assert damage == 0
        mock_enemy.take_damage.assert_not_called()
    
    @patch('dndgame.combat.roll')
    def test_attack_with_str_modifier(self, mock_roll, mock_character, mock_enemy):
        """Test attack with strength modifier."""
        mock_roll.side_effect = [15, 4]  # Attack: 15, Damage: 4
        mock_character.get_modifier.return_value = 3  # +3 STR
        mock_enemy.armor_class = 15
        
        combat = Combat(mock_character, mock_enemy)
        damage = combat.attack(mock_character, mock_enemy)
        
        # 15 + 3 = 18, which hits AC 15
        assert damage == 4


class TestRunRound:
    """Test combat round execution."""
    
    @patch('dndgame.combat.roll')
    def test_run_round_increments_counter(self, mock_roll, mock_character, mock_enemy):
        """Test that run_round increments the round counter."""
        mock_roll.side_effect = [10, 10, 5, 5]  # Initiative, then attacks miss
        mock_character.get_modifier.return_value = 0
        mock_enemy.get_modifier.return_value = 0
        
        combat = Combat(mock_character, mock_enemy)
        combat.roll_initiative()
        
        assert combat.round == 0
        combat.run_round()
        assert combat.round == 1
    
    @patch('dndgame.combat.roll')
    def test_run_round_both_attack(self, mock_roll, mock_character, mock_enemy):
        """Test that both entities attack in a round."""
        mock_roll.side_effect = [15, 10, 20, 5, 18, 3]  # Init, attack1, attack2
        mock_character.get_modifier.return_value = 0
        mock_enemy.get_modifier.return_value = 0
        mock_character.armor_class = 10
        mock_enemy.armor_class = 10
        
        combat = Combat(mock_character, mock_enemy)
        combat.roll_initiative()
        combat.run_round()
        
        # Both entities should have taken damage
        mock_character.take_damage.assert_called_once()
        mock_enemy.take_damage.assert_called_once()


class TestRunCombat:
    """Test full combat encounter."""
    
    @patch('dndgame.combat.roll')
    def test_run_combat_returns_winner(self, mock_roll):
        """Test that run_combat returns the winner."""
        # Create real entities for this test
        with patch('dndgame.character.roll', return_value=12):
            char = Character("Hero", "human", base_hp=10)
            char.roll_stats()
        
        goblin = create_goblin()
        
        # Mock rolls to make character win quickly
        mock_roll.side_effect = [
            20, 5,  # Initiative
            20, 10,  # Character kills goblin in one hit
        ]
        
        combat = Combat(char, goblin)
        winner = combat.run_combat()
        
        assert winner == char
        assert goblin.hp <= 0