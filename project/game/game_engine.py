"""
Main game engine that handles game loop and player commands
"""

import random
from typing import List, Dict, Callable
from .player import Player
from .world import World
from .combat import CombatSystem
from .items import get_item

class GameEngine:
    """Main game engine that manages the game loop"""
    
    def __init__(self, player: Player, world: World):
        self.player = player
        self.world = world
        self.combat_system = CombatSystem()
        self.running = True
        self.commands = self.setup_commands()
    
    def setup_commands(self) -> Dict[str, Callable]:
        """Set up command mappings"""
        return {
            'help': self.cmd_help,
            'look': self.cmd_look,
            'go': self.cmd_go,
            'north': lambda: self.cmd_go('north'),
            'south': lambda: self.cmd_go('south'),
            'east': lambda: self.cmd_go('east'),
            'west': lambda: self.cmd_go('west'),
            'up': lambda: self.cmd_go('up'),
            'down': lambda: self.cmd_go('down'),
            'take': self.cmd_take,
            'get': self.cmd_take,
            'drop': self.cmd_drop,
            'inventory': self.cmd_inventory,
            'inv': self.cmd_inventory,
            'stats': self.cmd_stats,
            'equip': self.cmd_equip,
            'use': self.cmd_use,
            'examine': self.cmd_examine,
            'quit': self.cmd_quit,
            'exit': self.cmd_quit,
            'save': self.cmd_save,
            'load': self.cmd_load,
        }
    
    def start_game(self):
        """Start the main game loop"""
        print("🌟 Your adventure begins in the mystical realm of Eldoria!")
        print("Type 'help' for a list of commands.\n")
        
        # Show initial room description
        self.cmd_look()
        
        while self.running and self.player.is_alive():
            try:
                # Get player input
                user_input = input("\n> ").strip().lower()
                
                if not user_input:
                    continue
                
                # Parse command
                parts = user_input.split()
                command = parts[0]
                args = parts[1:] if len(parts) > 1 else []
                
                # Execute command
                if command in self.commands:
                    if args:
                        self.commands[command](' '.join(args))
                    else:
                        self.commands[command]()
                else:
                    print(f"Unknown command: '{command}'. Type 'help' for available commands.")
                
                # Check for random encounters after movement
                if command in ['go', 'north', 'south', 'east', 'west', 'up', 'down']:
                    self.check_encounter()
                
            except KeyboardInterrupt:
                print("\n\nThanks for playing! Goodbye!")
                break
            except Exception as e:
                print(f"An error occurred: {e}")
        
        if not self.player.is_alive():
            print("\n💀 GAME OVER 💀")
            print("Your adventure has come to an end...")
        
        print("\nThanks for playing the Mystical Realm of Eldoria!")
    
    def check_encounter(self):
        """Check for random encounters"""
        enemy = self.world.check_random_encounter(self.player)
        if enemy:
            print(f"\n⚠️  A wild {enemy.name} appears!")
            victory = self.combat_system.start_combat(self.player, enemy)
            if not victory and not self.player.is_alive():
                self.running = False
    
    # Command implementations
    def cmd_help(self, args: str = ""):
        """Show help information"""
        print("\n📖 AVAILABLE COMMANDS:")
        print("Movement:")
        print("  go <direction>, north, south, east, west, up, down")
        print("Items:")
        print("  take <item>, drop <item>, inventory, use <item>, equip <item>")
        print("Information:")
        print("  look, examine <item>, stats")
        print("Game:")
        print("  help, quit, save, load")
        print("\nTip: You can use shortened commands like 'inv' for inventory!")
    
    def cmd_look(self, args: str = ""):
        """Look around the current room"""
        description = self.world.get_current_room_description(self.player)
        print(f"\n{description}")
    
    def cmd_go(self, direction: str = ""):
        """Move in a direction"""
        if not direction:
            print("Go where? Specify a direction (north, south, east, west, up, down).")
            return
        
        success, message = self.world.move_player(self.player, direction)
        print(message)
        
        if success:
            # Show new room description
            self.cmd_look()
    
    def cmd_take(self, item_name: str = ""):
        """Take an item from the room"""
        if not item_name:
            print("Take what? Specify an item name.")
            return
        
        success, message = self.world.take_item_from_room(self.player, item_name)
        print(message)
    
    def cmd_drop(self, item_name: str = ""):
        """Drop an item in the room"""
        if not item_name:
            print("Drop what? Specify an item name.")
            return
        
        success, message = self.world.drop_item_in_room(self.player, item_name)
        print(message)
    
    def cmd_inventory(self, args: str = ""):
        """Show player inventory"""
        self.player.display_inventory()
    
    def cmd_stats(self, args: str = ""):
        """Show player stats"""
        self.player.display_stats()
    
    def cmd_equip(self, item_name: str = ""):
        """Equip a weapon or armor"""
        if not item_name:
            print("Equip what? Specify an item name.")
            return
        
        item = self.player.get_item(item_name)
        if not item:
            print(f"You don't have '{item_name}'.")
            return
        
        if item.item_type == "weapon":
            if self.player.equip_weapon(item):
                print(f"You equipped the {item.name}.")
            else:
                print(f"You can't equip the {item.name} as a weapon.")
        elif item.item_type == "armor":
            if self.player.equip_armor(item):
                print(f"You equipped the {item.name}.")
            else:
                print(f"You can't equip the {item.name} as armor.")
        else:
            print(f"You can't equip the {item.name}.")
    
    def cmd_use(self, item_name: str = ""):
        """Use an item"""
        if not item_name:
            print("Use what? Specify an item name.")
            return
        
        item = self.player.get_item(item_name)
        if not item:
            print(f"You don't have '{item_name}'.")
            return
        
        if item.use(self.player):
            self.player.remove_item(item_name)
        else:
            print(f"You can't use the {item.name}.")
    
    def cmd_examine(self, item_name: str = ""):
        """Examine an item in detail"""
        if not item_name:
            print("Examine what? Specify an item name.")
            return
        
        # Check inventory first
        item = self.player.get_item(item_name)
        if item:
            print(f"\n🔍 {item.name}")
            print(f"Description: {item.description}")
            print(f"Type: {item.item_type.title()}")
            if item.value > 0:
                print(f"Value: {item.value} gold")
            if item.attack_bonus > 0:
                print(f"Attack Bonus: +{item.attack_bonus}")
            if item.defense_bonus > 0:
                print(f"Defense Bonus: +{item.defense_bonus}")
            if item.heal_amount > 0:
                print(f"Healing: {item.heal_amount} HP")
            return
        
        # Check current room
        room = self.world.get_room(self.player.current_room)
        if room:
            for room_item in room.items:
                if room_item.name.lower() == item_name.lower():
                    print(f"\n🔍 {room_item.name}")
                    print(f"Description: {room_item.description}")
                    return
        
        print(f"You don't see '{item_name}' here.")
    
    def cmd_save(self, args: str = ""):
        """Save the game (placeholder)"""
        print("💾 Game saved! (Note: Save/load functionality would be implemented here)")
    
    def cmd_load(self, args: str = ""):
        """Load the game (placeholder)"""
        print("📁 Game loaded! (Note: Save/load functionality would be implemented here)")
    
    def cmd_quit(self, args: str = ""):
        """Quit the game"""
        print("Are you sure you want to quit? (y/n)")
        confirm = input("> ").strip().lower()
        if confirm in ['y', 'yes']:
            self.running = False
            print("Thanks for playing!")