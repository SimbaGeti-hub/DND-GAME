"""Tests for the Race system."""

import pytest
from dndgame.race import Race, Human, Elf, Dwarf, Halfling, create_race, AVAILABLE_RACES


class TestHumanRace:
    """Test Human race implementation."""
    
    def test_human_name(self):
        """Test that Human has correct name."""
        human = Human()
        assert human.name == "Human"
    
    def test_human_stat_bonuses(self):
        """Test that Humans get +1 to all stats."""
        human = Human()
        bonuses = human.get_stat_bonuses()
        
        assert bonuses["STR"] == 1
        assert bonuses["DEX"] == 1
        assert bonuses["CON"] == 1
        assert bonuses["INT"] == 1
        assert bonuses["WIS"] == 1
        assert bonuses["CHA"] == 1
    
    def test_human_description(self):
        """Test that Human has a description."""
        human = Human()
        assert "versatile" in human.description.lower()


class TestElfRace:
    """Test Elf race implementation."""
    
    def test_elf_name(self):
        """Test that Elf has correct name."""
        elf = Elf()
        assert elf.name == "Elf"
    
    def test_elf_stat_bonuses(self):
        """Test that Elves get +2 DEX."""
        elf = Elf()
        bonuses = elf.get_stat_bonuses()
        
        assert bonuses["DEX"] == 2
        assert len(bonuses) == 1
    
    def test_elf_description(self):
        """Test that Elf has a description."""
        elf = Elf()
        assert "graceful" in elf.description.lower()


class TestDwarfRace:
    """Test Dwarf race implementation."""
    
    def test_dwarf_name(self):
        """Test that Dwarf has correct name."""
        dwarf = Dwarf()
        assert dwarf.name == "Dwarf"
    
    def test_dwarf_stat_bonuses(self):
        """Test that Dwarves get +2 CON."""
        dwarf = Dwarf()
        bonuses = dwarf.get_stat_bonuses()
        
        assert bonuses["CON"] == 2
        assert len(bonuses) == 1
    
    def test_dwarf_description(self):
        """Test that Dwarf has a description."""
        dwarf = Dwarf()
        assert "hardy" in dwarf.description.lower() or "resilient" in dwarf.description.lower()


class TestHalflingRace:
    """Test Halfling race implementation."""
    
    def test_halfling_name(self):
        """Test that Halfling has correct name."""
        halfling = Halfling()
        assert halfling.name == "Halfling"
    
    def test_halfling_stat_bonuses(self):
        """Test that Halflings get +2 DEX."""
        halfling = Halfling()
        bonuses = halfling.get_stat_bonuses()
        
        assert bonuses["DEX"] == 2
        assert len(bonuses) == 1
    
    def test_halfling_description(self):
        """Test that Halfling has a description."""
        halfling = Halfling()
        assert "nimble" in halfling.description.lower() or "small" in halfling.description.lower()


class TestCreateRace:
    """Test the create_race factory function."""
    
    def test_create_human(self):
        """Test creating a human via factory."""
        race = create_race("human")
        assert isinstance(race, Human)
        assert race.name == "Human"
    
    def test_create_elf(self):
        """Test creating an elf via factory."""
        race = create_race("elf")
        assert isinstance(race, Elf)
        assert race.name == "Elf"
    
    def test_create_dwarf(self):
        """Test creating a dwarf via factory."""
        race = create_race("dwarf")
        assert isinstance(race, Dwarf)
        assert race.name == "Dwarf"
    
    def test_create_halfling(self):
        """Test creating a halfling via factory."""
        race = create_race("halfling")
        assert isinstance(race, Halfling)
        assert race.name == "Halfling"
    
    def test_create_race_case_insensitive(self):
        """Test that race creation is case-insensitive."""
        race1 = create_race("HUMAN")
        race2 = create_race("Human")
        race3 = create_race("human")
        
        assert all(isinstance(r, Human) for r in [race1, race2, race3])
    
    def test_create_invalid_race(self):
        """Test that invalid race raises ValueError."""
        with pytest.raises(ValueError) as exc_info:
            create_race("orc")
        
        assert "Unknown race" in str(exc_info.value)
        assert "orc" in str(exc_info.value).lower()


class TestAvailableRaces:
    """Test the AVAILABLE_RACES dictionary."""
    
    def test_available_races_contains_all(self):
        """Test that all races are in AVAILABLE_RACES."""
        assert "human" in AVAILABLE_RACES
        assert "elf" in AVAILABLE_RACES
        assert "dwarf" in AVAILABLE_RACES
        assert "halfling" in AVAILABLE_RACES
    
    def test_available_races_count(self):
        """Test that we have exactly 4 races."""
        assert len(AVAILABLE_RACES) == 4
    
    def test_available_races_values(self):
        """Test that AVAILABLE_RACES values are race classes."""
        assert AVAILABLE_RACES["human"] == Human
        assert AVAILABLE_RACES["elf"] == Elf
        assert AVAILABLE_RACES["dwarf"] == Dwarf
        assert AVAILABLE_RACES["halfling"] == Halfling