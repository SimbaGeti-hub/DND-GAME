"""Tests for the Entity base class."""

import pytest
from dndgame.entity import Entity


# Create a concrete test class since Entity is abstract
class TestEntity(Entity):
    """Concrete Entity subclass for testing."""
    
    def __str__(self) -> str:
        return f"{self.name} (HP: {self.hp}/{self.max_hp})"


class TestEntityBasics:
    """Test basic Entity functionality."""
    
    def test_entity_creation(self):
        """Test that an entity can be created with a name."""
        entity = TestEntity("TestCreature")
        assert entity.name == "TestCreature"
        assert entity.hp == 0
        assert entity.max_hp == 0
        assert entity.armor_class == 10
        assert entity.level == 1
    
    def test_entity_stats_initialization(self):
        """Test that stats dictionary is initialized empty."""
        entity = TestEntity("TestCreature")
        assert entity.stats == {}
        assert isinstance(entity.stats, dict)


class TestGetModifier:
    """Test ability modifier calculation."""
    
    def test_modifier_with_stat_10(self):
        """Test that stat of 10 gives modifier of 0."""
        entity = TestEntity("Test")
        entity.stats["STR"] = 10
        assert entity.get_modifier("STR") == 0
    
    def test_modifier_with_stat_16(self):
        """Test that stat of 16 gives modifier of +3."""
        entity = TestEntity("Test")
        entity.stats["STR"] = 16
        assert entity.get_modifier("STR") == 3
    
    def test_modifier_with_stat_8(self):
        """Test that stat of 8 gives modifier of -1."""
        entity = TestEntity("Test")
        entity.stats["STR"] = 8
        assert entity.get_modifier("STR") == -1
    
    def test_modifier_with_stat_20(self):
        """Test that stat of 20 gives modifier of +5."""
        entity = TestEntity("Test")
        entity.stats["STR"] = 20
        assert entity.get_modifier("STR") == 5
    
    def test_modifier_with_stat_3(self):
        """Test that stat of 3 gives modifier of -4."""
        entity = TestEntity("Test")
        entity.stats["STR"] = 3
        assert entity.get_modifier("STR") == -4


class TestTakeDamage:
    """Test damage taking functionality."""
    
    def test_take_damage_reduces_hp(self):
        """Test that taking damage reduces HP."""
        entity = TestEntity("Test")
        entity.hp = 10
        entity.take_damage(5)
        assert entity.hp == 5
    
    def test_take_damage_cannot_go_below_zero(self):
        """Test that HP cannot go below 0."""
        entity = TestEntity("Test")
        entity.hp = 5
        entity.take_damage(10)
        assert entity.hp == 0
    
    def test_take_zero_damage(self):
        """Test that taking 0 damage doesn't change HP."""
        entity = TestEntity("Test")
        entity.hp = 10
        entity.take_damage(0)
        assert entity.hp == 10


class TestHeal:
    """Test healing functionality."""
    
    def test_heal_increases_hp(self):
        """Test that healing increases HP."""
        entity = TestEntity("Test")
        entity.hp = 5
        entity.max_hp = 10
        entity.heal(3)
        assert entity.hp == 8
    
    def test_heal_cannot_exceed_max_hp(self):
        """Test that healing cannot exceed max HP."""
        entity = TestEntity("Test")
        entity.hp = 8
        entity.max_hp = 10
        entity.heal(5)
        assert entity.hp == 10
    
    def test_heal_at_full_hp(self):
        """Test that healing at full HP doesn't increase it."""
        entity = TestEntity("Test")
        entity.hp = 10
        entity.max_hp = 10
        entity.heal(5)
        assert entity.hp == 10


class TestIsAlive:
    """Test alive status checking."""
    
    def test_is_alive_with_positive_hp(self):
        """Test that entity with HP > 0 is alive."""
        entity = TestEntity("Test")
        entity.hp = 5
        assert entity.is_alive() is True
    
    def test_is_alive_with_zero_hp(self):
        """Test that entity with 0 HP is not alive."""
        entity = TestEntity("Test")
        entity.hp = 0
        assert entity.is_alive() is False
    
    def test_is_alive_with_full_hp(self):
        """Test that entity at full HP is alive."""
        entity = TestEntity("Test")
        entity.hp = 10
        entity.max_hp = 10
        assert entity.is_alive() is True