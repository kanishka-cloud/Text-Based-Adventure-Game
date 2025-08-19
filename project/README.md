# 🗡️ Text-Based Adventure Game

A comprehensive text-based adventure game written in Python, featuring exploration, combat, inventory management, and character progression in the mystical realm of Eldoria.

## 🌟 Features

### Core Gameplay
- **🗺️ Exploration**: Navigate through interconnected rooms and locations
- **⚔️ Combat System**: Turn-based combat with attack, defend, item use, and flee options
- **🎒 Inventory Management**: Collect, use, equip, and manage items
- **📈 Character Progression**: Level up system with stat improvements
- **💰 Economy**: Gold system for trading and rewards

### Game World
- **🏰 Multiple Locations**: Village, forest, ruins, dragon lair, wizard tower, and more
- **🎁 Items & Equipment**: Weapons, armor, consumables, and treasure
- **👹 Diverse Enemies**: From forest wolves to ancient dragons
- **🔐 Locked Areas**: Special locations requiring specific items
- **🎯 Random Encounters**: Dynamic combat encounters while exploring

### Advanced Features
- **🛡️ Equipment System**: Equip weapons and armor for stat bonuses
- **🧪 Consumables**: Health potions and other usable items
- **💎 Loot System**: Enemies drop random items and gold
- **🏆 Experience System**: Gain XP and level up to become stronger
- **📊 Character Stats**: Health, attack, defense, level, and gold tracking

## 🚀 Getting Started

### Prerequisites
- Python 3.7 or higher

### Installation
1. Clone or download this repository
2. Navigate to the game directory
3. Run the game:
   ```bash
   python main.py
   ```

## 🎮 How to Play

### Basic Commands
- **Movement**: `go north`, `south`, `east`, `west`, `up`, `down`
- **Items**: `take sword`, `drop potion`, `inventory`, `use health potion`
- **Equipment**: `equip steel sword`, `equip leather armor`
- **Information**: `look`, `examine sword`, `stats`
- **Game**: `help`, `quit`, `save`, `load`

### Combat System
When you encounter an enemy, you'll enter turn-based combat with these options:
1. **Attack** - Deal damage to the enemy
2. **Defend** - Reduce incoming damage
3. **Use Item** - Consume potions or other usable items
4. **Flee** - Attempt to escape (70% success rate)

### Character Progression
- Defeat enemies to gain **experience points**
- Level up to increase your health, attack, and defense
- Find and equip better weapons and armor
- Collect gold to measure your success

## 🗺️ Game World

### Locations
- **🌲 Forest Entrance** - Starting location with paths to adventure
- **🏘️ Village** - Safe haven with shops and services
- **🛒 Shop** - Buy potions and basic equipment
- **⚒️ Blacksmith** - Find weapons and armor
- **🌑 Dark Forest** - Dangerous woods with enemies
- **🏛️ Ancient Ruins** - Mysterious location with powerful items
- **💎 Treasure Chamber** - Hidden room with valuable loot
- **🐉 Dragon's Lair** - Face the ultimate challenge
- **⛰️ Mountain Path** - Treacherous route to the wizard
- **🔮 Wizard's Tower** - Magical location with arcane items

### Items & Equipment

#### Weapons
- **Rusty Sword** - Basic starting weapon (+5 attack)
- **Steel Sword** - Reliable weapon (+12 attack)
- **Magic Staff** - Mystical weapon (+15 attack)
- **Dragon Blade** - Legendary weapon (+25 attack)

#### Armor
- **Leather Armor** - Basic protection (+3 defense)
- **Chain Mail** - Good protection (+8 defense)
- **Plate Armor** - Heavy protection (+15 defense)

#### Consumables
- **Health Potion** - Restores 30 HP
- **Greater Health Potion** - Restores 60 HP

#### Special Items
- **Ancient Key** - Unlocks secret areas
- **Crystal Orb** - Mysterious magical artifact
- **Dragon Scale** - Proof of dragon encounter

## 🎯 Game Tips

1. **Explore Thoroughly** - Check every room for items and secrets
2. **Manage Your Health** - Use potions wisely and retreat when necessary
3. **Upgrade Equipment** - Better weapons and armor make a huge difference
4. **Level Up** - Fight enemies to gain experience and become stronger
5. **Save Gold** - Collect treasure and gold coins for future use
6. **Use Strategy** - Sometimes defending or fleeing is the smart choice

## 🏗️ Code Structure

```
game/
├── __init__.py          # Package initialization
├── game_engine.py       # Main game loop and command processing
├── player.py           # Player character management
├── world.py            # World and room management
├── rooms.py            # Room definitions and connections
├── items.py            # Item system and definitions
├── enemies.py          # Enemy system and definitions
└── combat.py           # Combat system implementation
```

## 🔧 Customization

### Adding New Rooms
Edit `rooms.py` to add new locations:
```python
"new_room": Room(
    "Room Name",
    "Room description here."
)
```

### Adding New Items
Edit `items.py` to add new equipment:
```python
"new_item": Item(
    "Item Name",
    "Item description",
    "weapon",  # or "armor", "consumable", etc.
    value=100,
    attack_bonus=10
)
```

### Adding New Enemies
Edit `enemies.py` to add new creatures:
```python
"new_enemy": Enemy(
    "Enemy Name",
    "Enemy description",
    health=50, attack=15, defense=5,
    experience_reward=40, gold_reward=25,
    loot_table=["item1", "item2"]
)
```

## 🎨 Features in Detail

### Combat System
- Turn-based combat with multiple options
- Damage calculation with randomness
- Defense mechanics and equipment bonuses
- Loot drops and experience rewards

### Inventory System
- Item collection and management
- Equipment system with stat bonuses
- Consumable items with immediate effects
- Inventory limits to encourage strategic choices

### World Design
- Interconnected rooms with logical connections
- Locked areas requiring specific items
- Safe zones and dangerous areas
- Hidden secrets and treasure

### Character Progression
- Experience-based leveling system
- Stat improvements on level up
- Equipment-based character enhancement
- Gold collection and wealth tracking

## 🚀 Future Enhancements

Potential additions for future versions:
- **💾 Save/Load System** - Persistent game progress
- **🎯 Quest System** - Structured objectives and rewards
- **🏪 Trading System** - Buy and sell items with NPCs
- **🔮 Magic System** - Spells and magical abilities
- **🗺️ Larger World** - More locations and areas to explore
- **👥 NPCs** - Interactive characters with dialogue
- **📜 Story Mode** - Structured narrative progression
- **🎲 Random Events** - Dynamic world events

## 🤝 Contributing

Feel free to contribute by:
- Adding new rooms, items, or enemies
- Improving the combat system
- Enhancing the user interface
- Adding new features and mechanics
- Reporting bugs and suggesting improvements

## 📄 License

This project is open source and available under the MIT License.

---

**Embark on your adventure in the Mystical Realm of Eldoria! 🗡️✨**