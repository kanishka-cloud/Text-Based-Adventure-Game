#!/usr/bin/env python3
"""
Text-Based Adventure Game
A comprehensive adventure game with rooms, items, combat, and quests
"""

from game.game_engine import GameEngine
from game.player import Player
from game.world import World

def main():
    """Main entry point of the game"""
    print("=" * 60)
    print("🗡️  WELCOME TO THE MYSTICAL REALM OF ELDORIA  🏰")
    print("=" * 60)
    print()
    print("A text-based adventure game where your choices matter!")
    print("Type 'help' at any time to see available commands.")
    print()
    
    # Get player name
    player_name = input("Enter your character's name: ").strip()
    if not player_name:
        player_name = "Adventurer"
    
    print(f"\nWelcome, {player_name}! Your adventure begins now...")
    print()
    
    # Initialize game components
    player = Player(player_name)
    world = World()
    game = GameEngine(player, world)
    
    # Start the game loop
    game.start_game()

if __name__ == "__main__":
    main()