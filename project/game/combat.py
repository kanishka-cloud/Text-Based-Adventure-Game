"""
Combat system for the adventure game
"""

import random
from typing import Tuple
from .player import Player
from .enemies import Enemy
from .items import get_item

class CombatSystem:
    """Handles combat encounters between player and enemies"""
    
    def __init__(self):
        pass
    
    def start_combat(self, player: Player, enemy: Enemy) -> bool:
        """
        Start a combat encounter
        Returns True if player wins, False if player loses
        """
        print(f"\n⚔️  COMBAT INITIATED! ⚔️")
        print(f"You encounter a {enemy.name}!")
        print(f"{enemy.description}")
        print(f"\n{enemy.name} - Health: {enemy.health}, Attack: {enemy.attack}, Defense: {enemy.defense}")
        print(f"{player.name} - Health: {player.health}, Attack: {player.get_total_attack()}, Defense: {player.get_total_defense()}")
        
        round_number = 1
        
        while player.is_alive() and enemy.is_alive():
            print(f"\n--- Round {round_number} ---")
            
            # Player's turn
            action = self.get_player_action(player)
            
            if action == "attack":
                damage_dealt = self.player_attack(player, enemy)
                print(f"You attack the {enemy.name} for {damage_dealt} damage!")
                
                if not enemy.is_alive():
                    print(f"\n🎉 Victory! You defeated the {enemy.name}!")
                    self.handle_victory(player, enemy)
                    return True
            
            elif action == "defend":
                print("You raise your guard, reducing incoming damage this turn.")
                # Defense bonus will be applied in enemy attack
            
            elif action == "use_item":
                if not self.use_item_in_combat(player):
                    continue  # Don't advance turn if item use failed
            
            elif action == "flee":
                if self.attempt_flee():
                    print("You successfully fled from combat!")
                    return False
                else:
                    print("You couldn't escape!")
            
            # Enemy's turn (if still alive)
            if enemy.is_alive():
                damage_taken = self.enemy_attack(player, enemy, action == "defend")
                print(f"The {enemy.name} attacks you for {damage_taken} damage!")
                
                if not player.is_alive():
                    print(f"\n💀 Defeat! You were slain by the {enemy.name}!")
                    return False
            
            # Show current health
            if player.is_alive() and enemy.is_alive():
                print(f"\nYour Health: {player.health}/{player.max_health}")
                print(f"{enemy.name} Health: {enemy.health}/{enemy.max_health}")
            
            round_number += 1
        
        return player.is_alive()
    
    def get_player_action(self, player: Player) -> str:
        """Get player's combat action"""
        while True:
            print("\nWhat do you want to do?")
            print("1. Attack")
            print("2. Defend")
            print("3. Use Item")
            print("4. Flee")
            
            choice = input("Enter your choice (1-4): ").strip()
            
            if choice == "1":
                return "attack"
            elif choice == "2":
                return "defend"
            elif choice == "3":
                return "use_item"
            elif choice == "4":
                return "flee"
            else:
                print("Invalid choice. Please enter 1, 2, 3, or 4.")
    
    def player_attack(self, player: Player, enemy: Enemy) -> int:
        """Handle player attacking enemy"""
        base_damage = player.get_total_attack()
        # Add some randomness
        damage_variance = random.randint(-2, 4)
        total_damage = max(1, base_damage + damage_variance)
        
        return enemy.take_damage(total_damage)
    
    def enemy_attack(self, player: Player, enemy: Enemy, player_defending: bool) -> int:
        """Handle enemy attacking player"""
        base_damage = enemy.attack_player()
        
        # Apply defense bonus if player is defending
        if player_defending:
            base_damage = max(1, base_damage - 3)
        
        return player.take_damage(base_damage)
    
    def use_item_in_combat(self, player: Player) -> bool:
        """Handle using items during combat"""
        usable_items = [item for item in player.inventory if item.usable]
        
        if not usable_items:
            print("You have no usable items!")
            return False
        
        print("\nUsable items:")
        for i, item in enumerate(usable_items, 1):
            print(f"{i}. {item.name} - {item.description}")
        
        try:
            choice = int(input("Enter item number (0 to cancel): "))
            if choice == 0:
                return False
            
            if 1 <= choice <= len(usable_items):
                item = usable_items[choice - 1]
                if item.use(player):
                    player.remove_item(item.name)
                    return True
                else:
                    print("Failed to use item!")
                    return False
            else:
                print("Invalid choice!")
                return False
        
        except ValueError:
            print("Please enter a valid number!")
            return False
    
    def attempt_flee(self) -> bool:
        """Attempt to flee from combat"""
        # 70% chance to successfully flee
        return random.random() < 0.7
    
    def handle_victory(self, player: Player, enemy: Enemy):
        """Handle post-combat rewards"""
        # Award experience
        player.gain_experience(enemy.experience_reward)
        print(f"You gained {enemy.experience_reward} experience!")
        
        # Award gold
        player.gold += enemy.gold_reward
        print(f"You found {enemy.gold_reward} gold!")
        
        # Handle loot
        loot = enemy.get_loot()
        if loot:
            print("\nThe enemy dropped some items:")
            for item_id in loot:
                item = get_item(item_id)
                if item and player.add_item(item):
                    print(f"  • {item.name}")
                elif item:
                    print(f"  • {item.name} (inventory full!)")