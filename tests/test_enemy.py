"""Tests for the Enemy class."""

import pytest
from dndgame.enemy import Enemy, create_goblin


class TestEnemyCreation:
    """Test enemy creation."""
    
    def test_enemy_with_name(self):
        """Test creating an enemy with a name."""
        enemy = Enemy("Orc")
        assert enemy.name == "Orc"
        assert enemy.hp == 0
        assert enemy.max_hp == 0
        assert enemy.armor_class == 10
        assert enemy.level == 1
    
    def test_enemy_stats_empty_initially(self):
        """Test that stats are empty on creation."""
        enemy = Enemy("Orc")
        assert enemy.stats == {}


class TestSetStats:
    """Test setting enemy stats."""
    
    def test_set_stats(self):
        """Test setting enemy ability scores."""
        enemy = Enemy("Orc")
        stats = {"STR": 16, "DEX": 12, "CON": 14, "INT": 8, "WIS": 10, "CHA": 8}
        enemy.set_stats(stats)
        
        assert enemy.stats == stats
        assert enemy.stats["STR"] == 16
        assert enemy.stats["DEX"] == 12
    
    def test_set_stats_overwrites_existing(self):
        """Test that set_stats overwrites existing stats."""
        enemy = Enemy("Orc")
        enemy.set_stats({"STR": 10})
        enemy.set_stats({"STR": 16, "DEX": 12})
        
        assert enemy.stats == {"STR": 16, "DEX": 12}


class TestSetHP:
    """Test setting enemy HP."""
    
    def test_set_hp(self):
        """Test that set_hp sets both current and max HP."""
        enemy = Enemy("Orc")
        enemy.set_hp(15)
        
        assert enemy.hp == 15
        assert enemy.max_hp == 15
    
    def test_set_hp_multiple_times(self):
        """Test setting HP multiple times."""
        enemy = Enemy("Orc")
        enemy.set_hp(10)
        assert enemy.hp == 10
        
        enemy.set_hp(20)
        assert enemy.hp == 20
        assert enemy.max_hp == 20


class TestEnemyInheritance:
    """Test that Enemy properly inherits from Entity."""
    
    def test_enemy_can_take_damage(self):
        """Test that enemy can use Entity's take_damage method."""
        enemy = Enemy("Orc")
        enemy.set_hp(20)
        
        enemy.take_damage(5)
        assert enemy.hp == 15
        assert enemy.max_hp == 20
    
    def test_enemy_can_heal(self):
        """Test that enemy can use Entity's heal method."""
        enemy = Enemy("Orc")
        enemy.set_hp(20)
        enemy.take_damage(10)
        
        enemy.heal(5)
        assert enemy.hp == 15
    
    def test_enemy_is_alive(self):
        """Test that enemy can use Entity's is_alive method."""
        enemy = Enemy("Orc")
        enemy.set_hp(10)
        
        assert enemy.is_alive() is True
        
        enemy.take_damage(10)
        assert enemy.is_alive() is False
    
    def test_enemy_get_modifier(self):
        """Test that enemy can use Entity's get_modifier method."""
        enemy = Enemy("Orc")
        enemy.set_stats({"STR": 16, "DEX": 12})
        
        assert enemy.get_modifier("STR") == 3
        assert enemy.get_modifier("DEX") == 1


class TestEnemyString:
    """Test string representation."""
    
    def test_enemy_str(self):
        """Test __str__ method."""
        enemy = Enemy("Orc")
        enemy.set_hp(20)
        enemy.armor_class = 13
        
        str_repr = str(enemy)
        assert "Orc" in str_repr
        assert "20/20" in str_repr
        assert "13" in str_repr


class TestCreateGoblin:
    """Test the goblin factory function."""
    
    def test_create_goblin_name(self):
        """Test that created goblin has correct name."""
        goblin = create_goblin()
        assert goblin.name == "Goblin"
    
    def test_create_goblin_hp(self):
        """Test that created goblin has correct HP."""
        goblin = create_goblin()
        assert goblin.hp == 7
        assert goblin.max_hp == 7
    
    def test_create_goblin_stats(self):
        """Test that created goblin has correct stats."""
        goblin = create_goblin()
        assert goblin.stats["STR"] == 8
        assert goblin.stats["DEX"] == 14
        assert goblin.stats["CON"] == 10
        assert goblin.stats["INT"] == 10
        assert goblin.stats["WIS"] == 8
        assert goblin.stats["CHA"] == 8
    
    def test_create_goblin_ac(self):
        """Test that created goblin has correct armor class."""
        goblin = create_goblin()
        assert goblin.armor_class == 15
    
    def test_create_goblin_is_alive(self):
        """Test that newly created goblin is alive."""
        goblin = create_goblin()
        assert goblin.is_alive() is True