"""
World management system
"""

import random
from typing import Optional
from .rooms import get_room, ROOMS
from .enemies import get_random_enemy_for_room

class World:
    """Manages the game world, rooms, and encounters"""
    
    def __init__(self):
        self.rooms = ROOMS
        self.encounter_chance = 0.3  # 30% chance of random encounter
    
    def get_room(self, room_id: str):
        """Get a room by ID"""
        return get_room(room_id)
    
    def move_player(self, player, direction: str) -> tuple[bool, str]:
        """
        Attempt to move player in a direction
        Returns (success, message)
        """
        current_room = self.get_room(player.current_room)
        if not current_room:
            return False, "Error: Current room not found!"
        
        if direction not in current_room.exits:
            return False, f"You can't go {direction} from here."
        
        next_room_id = current_room.exits[direction]
        next_room = self.get_room(next_room_id)
        
        if not next_room:
            return False, "Error: Destination room not found!"
        
        # Check if room can be entered
        can_enter, message = next_room.can_enter(player)
        if not can_enter:
            return False, message
        
        # Move player
        player.current_room = next_room_id
        player.visited_rooms.add(next_room_id)
        
        return True, f"You go {direction}."
    
    def get_current_room_description(self, player) -> str:
        """Get description of player's current room"""
        room = self.get_room(player.current_room)
        if not room:
            return "You are in an unknown location."
        
        first_visit = player.current_room not in player.visited_rooms
        return room.get_description(first_visit)
    
    def check_random_encounter(self, player) -> Optional:
        """Check for random encounters when moving"""
        # Don't have encounters in safe areas
        safe_rooms = ["village", "shop", "blacksmith"]
        if player.current_room in safe_rooms:
            return None
        
        # Check for encounter
        if random.random() < self.encounter_chance:
            return get_random_enemy_for_room(player.current_room)
        
        return None
    
    def take_item_from_room(self, player, item_name: str) -> tuple[bool, str]:
        """Take an item from the current room"""
        room = self.get_room(player.current_room)
        if not room:
            return False, "Error: Current room not found!"
        
        item = room.remove_item(item_name)
        if not item:
            return False, f"There is no '{item_name}' here."
        
        if player.add_item(item):
            return True, f"You picked up the {item.name}."
        else:
            # Return item to room if inventory is full
            room.add_item(item)
            return False, "Your inventory is full!"
    
    def drop_item_in_room(self, player, item_name: str) -> tuple[bool, str]:
        """Drop an item in the current room"""
        room = self.get_room(player.current_room)
        if not room:
            return False, "Error: Current room not found!"
        
        item = player.remove_item(item_name)
        if not item:
            return False, f"You don't have '{item_name}'."
        
        room.add_item(item)
        return True, f"You dropped the {item.name}."
    
    def list_available_rooms(self) -> list:
        """Get list of all room IDs"""
        return list(self.rooms.keys())