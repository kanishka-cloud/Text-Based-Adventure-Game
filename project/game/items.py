"""
Item system for the adventure game
"""

from typing import Dict, Any

class Item:
    """Represents an item in the game"""
    
    def __init__(self, name: str, description: str, item_type: str = "misc", 
                 value: int = 0, attack_bonus: int = 0, defense_bonus: int = 0,
                 heal_amount: int = 0, usable: bool = False):
        self.name = name
        self.description = description
        self.item_type = item_type  # weapon, armor, consumable, misc, key
        self.value = value
        self.attack_bonus = attack_bonus
        self.defense_bonus = defense_bonus
        self.heal_amount = heal_amount
        self.usable = usable
    
    def use(self, player) -> bool:
        """Use the item (for consumables)"""
        if not self.usable:
            return False
        
        if self.heal_amount > 0:
            old_health = player.health
            player.heal(self.heal_amount)
            healed = player.health - old_health
            print(f"You used {self.name} and recovered {healed} health!")
            return True
        
        return False

# Predefined items
ITEMS = {
    # Weapons
    "rusty_sword": Item(
        "Rusty Sword", 
        "An old sword with some rust, but still sharp enough to be dangerous.",
        "weapon", 25, attack_bonus=5
    ),
    "steel_sword": Item(
        "Steel Sword", 
        "A well-crafted steel sword that gleams in the light.",
        "weapon", 100, attack_bonus=12
    ),
    "magic_staff": Item(
        "Magic Staff", 
        "A mystical staff that pulses with arcane energy.",
        "weapon", 150, attack_bonus=15
    ),
    "dragon_blade": Item(
        "Dragon Blade", 
        "A legendary sword forged from dragon scales and fire.",
        "weapon", 500, attack_bonus=25
    ),
    
    # Armor
    "leather_armor": Item(
        "Leather Armor", 
        "Basic leather armor that provides some protection.",
        "armor", 50, defense_bonus=3
    ),
    "chain_mail": Item(
        "Chain Mail", 
        "Interlocking metal rings that offer good protection.",
        "armor", 120, defense_bonus=8
    ),
    "plate_armor": Item(
        "Plate Armor", 
        "Heavy metal plates that provide excellent defense.",
        "armor", 300, defense_bonus=15
    ),
    
    # Consumables
    "health_potion": Item(
        "Health Potion", 
        "A red potion that restores health when consumed.",
        "consumable", 20, heal_amount=30, usable=True
    ),
    "greater_health_potion": Item(
        "Greater Health Potion", 
        "A powerful healing potion that restores significant health.",
        "consumable", 50, heal_amount=60, usable=True
    ),
    
    # Key items
    "ancient_key": Item(
        "Ancient Key", 
        "An ornate key that looks very old and important.",
        "key", 0
    ),
    "crystal_orb": Item(
        "Crystal Orb", 
        "A mysterious orb that glows with inner light.",
        "key", 0
    ),
    "dragon_scale": Item(
        "Dragon Scale", 
        "A shimmering scale from an ancient dragon.",
        "key", 100
    ),
    
    # Treasures
    "gold_coin": Item(
        "Gold Coin", 
        "A shiny gold coin worth 10 gold pieces.",
        "treasure", 10
    ),
    "gem_pouch": Item(
        "Gem Pouch", 
        "A small pouch filled with precious gems.",
        "treasure", 75
    ),
    "ancient_artifact": Item(
        "Ancient Artifact", 
        "A mysterious artifact from a lost civilization.",
        "treasure", 200
    ),
}

def get_item(item_id: str) -> Item:
    """Get an item by its ID"""
    if item_id in ITEMS:
        # Return a copy of the item
        original = ITEMS[item_id]
        return Item(
            original.name, original.description, original.item_type,
            original.value, original.attack_bonus, original.defense_bonus,
            original.heal_amount, original.usable
        )
    return None