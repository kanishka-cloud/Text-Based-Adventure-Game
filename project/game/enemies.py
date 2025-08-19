"""
Enemy system for combat encounters
"""

import random
from typing import Dict, List

class Enemy:
    """Represents an enemy in the game"""
    
    def __init__(self, name: str, description: str, health: int, attack: int, 
                 defense: int, experience_reward: int, gold_reward: int, 
                 loot_table: List[str] = None):
        self.name = name
        self.description = description
        self.max_health = health
        self.health = health
        self.attack = attack
        self.defense = defense
        self.experience_reward = experience_reward
        self.gold_reward = gold_reward
        self.loot_table = loot_table or []
    
    def take_damage(self, damage: int) -> int:
        """Apply damage to enemy"""
        actual_damage = max(1, damage - self.defense)
        self.health -= actual_damage
        return actual_damage
    
    def is_alive(self) -> bool:
        """Check if enemy is alive"""
        return self.health > 0
    
    def attack_player(self) -> int:
        """Calculate damage to deal to player"""
        base_damage = self.attack
        # Add some randomness to combat
        damage_variance = random.randint(-2, 3)
        return max(1, base_damage + damage_variance)
    
    def get_loot(self) -> List[str]:
        """Get random loot from enemy's loot table"""
        if not self.loot_table:
            return []
        
        loot = []
        for item_id in self.loot_table:
            # 50% chance to drop each item in loot table
            if random.random() < 0.5:
                loot.append(item_id)
        
        return loot

# Enemy definitions
ENEMIES = {
    "forest_wolf": Enemy(
        "Forest Wolf",
        "A fierce wolf with glowing yellow eyes and sharp fangs.",
        30, 8, 2, 25, 15,
        ["gold_coin"]
    ),
    
    "goblin_warrior": Enemy(
        "Goblin Warrior",
        "A small but vicious goblin wielding a crude spear.",
        25, 6, 1, 20, 12,
        ["gold_coin", "health_potion"]
    ),
    
    "skeleton_guard": Enemy(
        "Skeleton Guard",
        "An undead warrior in rusted armor, wielding an ancient sword.",
        40, 12, 4, 35, 20,
        ["rusty_sword", "gold_coin"]
    ),
    
    "dark_mage": Enemy(
        "Dark Mage",
        "A robed figure crackling with dark magical energy.",
        35, 15, 3, 40, 25,
        ["magic_staff", "health_potion", "gem_pouch"]
    ),
    
    "stone_golem": Enemy(
        "Stone Golem",
        "A massive creature made of animated stone and earth.",
        80, 18, 8, 60, 40,
        ["gem_pouch", "ancient_artifact"]
    ),
    
    "ancient_dragon": Enemy(
        "Ancient Dragon",
        "A massive, ancient dragon with scales like armor and eyes like fire.",
        200, 35, 15, 200, 500,
        ["dragon_blade", "dragon_scale", "ancient_artifact", "gem_pouch"]
    ),
    
    "bandit": Enemy(
        "Bandit",
        "A rough-looking human with a scar across his face.",
        35, 10, 3, 30, 18,
        ["steel_sword", "gold_coin", "leather_armor"]
    ),
    
    "cave_troll": Enemy(
        "Cave Troll",
        "A large, brutish creature with massive fists and a bad temper.",
        60, 20, 6, 50, 30,
        ["plate_armor", "gem_pouch"]
    ),
}

def get_enemy(enemy_id: str) -> Enemy:
    """Get an enemy by its ID (returns a copy)"""
    if enemy_id in ENEMIES:
        original = ENEMIES[enemy_id]
        return Enemy(
            original.name, original.description, original.max_health,
            original.attack, original.defense, original.experience_reward,
            original.gold_reward, original.loot_table.copy()
        )
    return None

def get_random_enemy_for_room(room_id: str) -> Enemy:
    """Get a random enemy appropriate for the room"""
    room_enemies = {
        "forest_entrance": ["forest_wolf", "goblin_warrior"],
        "dark_forest": ["forest_wolf", "goblin_warrior", "bandit"],
        "ancient_ruins": ["skeleton_guard", "dark_mage"],
        "treasure_chamber": ["stone_golem"],
        "dragon_lair": ["ancient_dragon"],
        "mountain_path": ["bandit", "cave_troll"],
        "wizard_tower": ["dark_mage", "stone_golem"],
    }
    
    if room_id in room_enemies:
        enemy_id = random.choice(room_enemies[room_id])
        return get_enemy(enemy_id)
    
    # Default enemies for rooms not specified
    default_enemies = ["goblin_warrior", "forest_wolf"]
    enemy_id = random.choice(default_enemies)
    return get_enemy(enemy_id)