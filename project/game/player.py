"""
Player class for managing character stats, inventory, and progression
"""

from typing import Dict, List, Optional
from .items import Item

class Player:
    """Represents the player character"""
    
    def __init__(self, name: str):
        self.name = name
        self.health = 100
        self.max_health = 100
        self.attack = 10
        self.defense = 5
        self.level = 1
        self.experience = 0
        self.gold = 50
        self.inventory: List[Item] = []
        self.equipped_weapon: Optional[Item] = None
        self.equipped_armor: Optional[Item] = None
        self.current_room = "forest_entrance"
        self.visited_rooms = set()
        self.completed_quests = set()
        self.active_quests = set()
    
    def add_item(self, item: Item) -> bool:
        """Add an item to inventory"""
        if len(self.inventory) >= 20:  # Inventory limit
            return False
        self.inventory.append(item)
        return True
    
    def remove_item(self, item_name: str) -> Optional[Item]:
        """Remove an item from inventory by name"""
        for item in self.inventory:
            if item.name.lower() == item_name.lower():
                self.inventory.remove(item)
                return item
        return None
    
    def has_item(self, item_name: str) -> bool:
        """Check if player has an item"""
        return any(item.name.lower() == item_name.lower() for item in self.inventory)
    
    def get_item(self, item_name: str) -> Optional[Item]:
        """Get an item from inventory by name"""
        for item in self.inventory:
            if item.name.lower() == item_name.lower():
                return item
        return None
    
    def equip_weapon(self, weapon: Item) -> bool:
        """Equip a weapon"""
        if weapon.item_type != "weapon":
            return False
        
        if self.equipped_weapon:
            self.attack -= self.equipped_weapon.attack_bonus
        
        self.equipped_weapon = weapon
        self.attack += weapon.attack_bonus
        return True
    
    def equip_armor(self, armor: Item) -> bool:
        """Equip armor"""
        if armor.item_type != "armor":
            return False
        
        if self.equipped_armor:
            self.defense -= self.equipped_armor.defense_bonus
        
        self.equipped_armor = armor
        self.defense += armor.defense_bonus
        return True
    
    def heal(self, amount: int):
        """Heal the player"""
        self.health = min(self.max_health, self.health + amount)
    
    def take_damage(self, damage: int):
        """Apply damage to player"""
        actual_damage = max(1, damage - self.defense)
        self.health -= actual_damage
        return actual_damage
    
    def gain_experience(self, exp: int):
        """Gain experience and level up if needed"""
        self.experience += exp
        exp_needed = self.level * 100
        
        if self.experience >= exp_needed:
            self.level_up()
    
    def level_up(self):
        """Level up the player"""
        self.level += 1
        self.max_health += 20
        self.health = self.max_health  # Full heal on level up
        self.attack += 3
        self.defense += 2
        print(f"\n🎉 LEVEL UP! You are now level {self.level}!")
        print(f"Health: {self.max_health}, Attack: {self.attack}, Defense: {self.defense}")
    
    def is_alive(self) -> bool:
        """Check if player is alive"""
        return self.health > 0
    
    def get_total_attack(self) -> int:
        """Get total attack including weapon bonus"""
        return self.attack
    
    def get_total_defense(self) -> int:
        """Get total defense including armor bonus"""
        return self.defense
    
    def display_stats(self):
        """Display player statistics"""
        print(f"\n📊 {self.name}'s Stats:")
        print(f"Level: {self.level}")
        print(f"Health: {self.health}/{self.max_health}")
        print(f"Attack: {self.attack}")
        print(f"Defense: {self.defense}")
        print(f"Experience: {self.experience}/{self.level * 100}")
        print(f"Gold: {self.gold}")
        
        if self.equipped_weapon:
            print(f"Weapon: {self.equipped_weapon.name}")
        if self.equipped_armor:
            print(f"Armor: {self.equipped_armor.name}")
    
    def display_inventory(self):
        """Display player inventory"""
        if not self.inventory:
            print("\n🎒 Your inventory is empty.")
            return
        
        print(f"\n🎒 {self.name}'s Inventory:")
        for i, item in enumerate(self.inventory, 1):
            equipped = ""
            if item == self.equipped_weapon or item == self.equipped_armor:
                equipped = " (equipped)"
            print(f"{i}. {item.name}{equipped} - {item.description}")