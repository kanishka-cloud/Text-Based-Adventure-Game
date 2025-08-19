"""
Room system for the adventure game
"""

from typing import Dict, List, Optional, Set
from .items import Item, get_item

class Room:
    """Represents a room/location in the game"""
    
    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
        self.exits: Dict[str, str] = {}  # direction -> room_id
        self.items: List[Item] = []
        self.enemies: List[str] = []  # enemy IDs
        self.npcs: List[str] = []  # NPC IDs
        self.visited = False
        self.special_actions: Dict[str, str] = {}  # action -> description
        self.required_items: Set[str] = set()  # Items needed to enter
        self.locked = False
        self.unlock_message = ""
    
    def add_exit(self, direction: str, room_id: str):
        """Add an exit to another room"""
        self.exits[direction] = room_id
    
    def add_item(self, item: Item):
        """Add an item to the room"""
        self.items.append(item)
    
    def remove_item(self, item_name: str) -> Optional[Item]:
        """Remove an item from the room"""
        for item in self.items:
            if item.name.lower() == item_name.lower():
                self.items.remove(item)
                return item
        return None
    
    def has_item(self, item_name: str) -> bool:
        """Check if room has an item"""
        return any(item.name.lower() == item_name.lower() for item in self.items)
    
    def get_description(self, first_visit: bool = False) -> str:
        """Get room description"""
        desc = self.description
        
        if first_visit and not self.visited:
            desc = f"🌟 {desc}"
            self.visited = True
        
        # Add items description
        if self.items:
            desc += "\n\n🎁 You see the following items:"
            for item in self.items:
                desc += f"\n  • {item.name} - {item.description}"
        
        # Add exits description
        if self.exits:
            desc += "\n\n🚪 Exits:"
            for direction in sorted(self.exits.keys()):
                desc += f"\n  • {direction.title()}"
        
        return desc
    
    def can_enter(self, player) -> tuple[bool, str]:
        """Check if player can enter this room"""
        if not self.locked:
            return True, ""
        
        for required_item in self.required_items:
            if not player.has_item(required_item):
                return False, f"You need {required_item} to enter this area."
        
        return True, ""

# Room definitions
ROOMS = {
    "forest_entrance": Room(
        "Forest Entrance",
        "You stand at the edge of a mysterious forest. Ancient trees tower above you, "
        "their branches creating a canopy that filters the sunlight into dancing shadows. "
        "A worn path leads deeper into the woods to the north, while a small village "
        "can be seen to the south."
    ),
    
    "village": Room(
        "Peaceful Village",
        "A quaint village with thatched-roof houses and cobblestone streets. "
        "Villagers go about their daily business, and you can see a shop, an inn, "
        "and a blacksmith. The village elder's house stands prominently in the center."
    ),
    
    "shop": Room(
        "Village Shop",
        "A cozy shop filled with various goods and supplies. Shelves line the walls "
        "with potions, basic equipment, and travel supplies. The shopkeeper greets you warmly."
    ),
    
    "blacksmith": Room(
        "Blacksmith's Forge",
        "The air is thick with smoke and the sound of hammering echoes through the room. "
        "Weapons and armor hang on the walls, and a large forge burns brightly in the center. "
        "The blacksmith looks up from his work as you enter."
    ),
    
    "dark_forest": Room(
        "Dark Forest",
        "The forest grows darker and more ominous here. Twisted branches reach out like "
        "gnarled fingers, and strange sounds echo from the shadows. You feel like you're "
        "being watched. A narrow path continues north toward what looks like ancient ruins."
    ),
    
    "ancient_ruins": Room(
        "Ancient Ruins",
        "Crumbling stone structures covered in moss and vines surround you. These ruins "
        "are clearly very old, predating the village by centuries. Strange symbols are "
        "carved into the weathered stones, and you sense a powerful magic lingering here."
    ),
    
    "treasure_chamber": Room(
        "Hidden Treasure Chamber",
        "A secret chamber hidden within the ruins! Golden light reflects off piles of "
        "treasure and ancient artifacts. This must be the legendary treasure that many "
        "have sought but few have found. The air hums with magical energy."
    ),
    
    "dragon_lair": Room(
        "Dragon's Lair",
        "You've entered the lair of an ancient dragon! The cavern is massive, with "
        "stalactites hanging from the ceiling like teeth. Piles of gold and treasure "
        "are scattered about, and the air is thick with the smell of sulfur. "
        "In the center of the lair, a magnificent dragon rests on a bed of gold."
    ),
    
    "mountain_path": Room(
        "Mountain Path",
        "A treacherous path winds up the mountainside. The air grows thin and cold, "
        "and loose rocks make each step dangerous. Far below, you can see the forest "
        "and village spread out like a miniature landscape."
    ),
    
    "wizard_tower": Room(
        "Wizard's Tower",
        "The interior of the tower is filled with magical artifacts, floating books, "
        "and bubbling potions. Arcane symbols glow on the walls, and you can feel "
        "the power of centuries of magical study. An ancient wizard sits at a desk, "
        "studying a massive tome."
    ),
}

def setup_room_connections():
    """Set up connections between rooms"""
    # Forest entrance connections
    ROOMS["forest_entrance"].add_exit("north", "dark_forest")
    ROOMS["forest_entrance"].add_exit("south", "village")
    ROOMS["forest_entrance"].add_exit("east", "mountain_path")
    
    # Village connections
    ROOMS["village"].add_exit("north", "forest_entrance")
    ROOMS["village"].add_exit("shop", "shop")
    ROOMS["village"].add_exit("blacksmith", "blacksmith")
    
    # Shop connections
    ROOMS["shop"].add_exit("out", "village")
    
    # Blacksmith connections
    ROOMS["blacksmith"].add_exit("out", "village")
    
    # Dark forest connections
    ROOMS["dark_forest"].add_exit("south", "forest_entrance")
    ROOMS["dark_forest"].add_exit("north", "ancient_ruins")
    
    # Ancient ruins connections
    ROOMS["ancient_ruins"].add_exit("south", "dark_forest")
    ROOMS["ancient_ruins"].add_exit("secret", "treasure_chamber")
    ROOMS["ancient_ruins"].add_exit("down", "dragon_lair")
    
    # Treasure chamber connections
    ROOMS["treasure_chamber"].add_exit("out", "ancient_ruins")
    
    # Dragon lair connections
    ROOMS["dragon_lair"].add_exit("up", "ancient_ruins")
    
    # Mountain path connections
    ROOMS["mountain_path"].add_exit("west", "forest_entrance")
    ROOMS["mountain_path"].add_exit("up", "wizard_tower")
    
    # Wizard tower connections
    ROOMS["wizard_tower"].add_exit("down", "mountain_path")

def setup_room_items():
    """Place items in rooms"""
    # Forest entrance
    ROOMS["forest_entrance"].add_item(get_item("health_potion"))
    
    # Village shop
    ROOMS["shop"].add_item(get_item("health_potion"))
    ROOMS["shop"].add_item(get_item("leather_armor"))
    
    # Blacksmith
    ROOMS["blacksmith"].add_item(get_item("rusty_sword"))
    ROOMS["blacksmith"].add_item(get_item("chain_mail"))
    
    # Dark forest
    ROOMS["dark_forest"].add_item(get_item("gold_coin"))
    
    # Ancient ruins
    ROOMS["ancient_ruins"].add_item(get_item("ancient_key"))
    ROOMS["ancient_ruins"].add_item(get_item("steel_sword"))
    
    # Treasure chamber
    ROOMS["treasure_chamber"].add_item(get_item("gem_pouch"))
    ROOMS["treasure_chamber"].add_item(get_item("greater_health_potion"))
    ROOMS["treasure_chamber"].add_item(get_item("ancient_artifact"))
    
    # Dragon lair
    ROOMS["dragon_lair"].add_item(get_item("dragon_blade"))
    ROOMS["dragon_lair"].add_item(get_item("dragon_scale"))
    
    # Wizard tower
    ROOMS["wizard_tower"].add_item(get_item("magic_staff"))
    ROOMS["wizard_tower"].add_item(get_item("crystal_orb"))

def setup_locked_rooms():
    """Set up room access requirements"""
    # Treasure chamber requires ancient key
    ROOMS["treasure_chamber"].locked = True
    ROOMS["treasure_chamber"].required_items.add("Ancient Key")
    ROOMS["treasure_chamber"].unlock_message = "The ancient key glows and unlocks the secret chamber!"

def get_room(room_id: str) -> Optional[Room]:
    """Get a room by its ID"""
    return ROOMS.get(room_id)

# Initialize rooms
setup_room_connections()
setup_room_items()
setup_locked_rooms()