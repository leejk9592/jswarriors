# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a **2D pixel-art RPG game** inspired by The Witcher series, set in late 18th century Korea (18세기말 한국). The game features traditional Korean elements, hanok architecture, and a quest-driven storyline with investigation mechanics similar to The Witcher.

**Game Title**: "조선의 검사" (Joseon's Investigator)

## Common Commands

### Environment Setup
```bash
# Windows
.\venv\Scripts\activate

# Linux/Mac  
source venv/bin/activate

# Install dependencies (including pygame)
pip install -r requirements.txt
```

### Running the Game
```bash
# Run the 2D RPG game
python game/main.py

# Legacy applications (for reference only):
python src/main.py      # Simple console app
python app/app.py       # Flask web server
```

## Game Architecture

### Main Game Structure (`game/`)
- `main.py`: Main game loop and window management
- `game_engine.py`: Core game engine handling states, camera, and system coordination
- `player.py`: Player character with RPG stats, movement, and inventory
- `world_map.py`: 2D tile-based world with Korean landscape generation
- `ui.py`: User interface system (HUD, inventory, menus)
- `quest_system.py`: Quest management with Korean-themed stories
- `game_objects.py`: Legacy file, now deprecated

### Game Systems

#### Player Controls
- **Movement**: WASD keys for 8-directional movement
- **Inventory**: I key to open/close inventory
- **Menu Navigation**: Arrow keys in menus
- **Exit**: ESC to quit game

#### RPG Systems
- **Stats**: Health, Stamina, Experience, Level
- **Inventory**: Traditional Korean items (은전, 검, 약초, 한복)
- **Currency**: 은전 (Silver coins) as main currency
- **Equipment**: Traditional weapons and clothing

#### World Design (18th Century Korea)
- **Terrain**: Grass fields, dirt roads, rivers
- **Architecture**: Hanok buildings with traditional Korean design
- **Nature**: Pine trees, rocks, streams
- **Villages**: Connected by dirt roads with traditional layout

#### Quest System
- **Investigation Quests**: Witcher-style mystery solving
- **Village Exploration**: Meet NPCs and explore traditional Korean settlements  
- **Cultural Elements**: Stories incorporating Korean history and folklore

### Adding New Features

#### New Map Elements
1. Add terrain types to `WorldMap` class constants
2. Update `generate_korean_landscape()` method
3. Add drawing methods in `draw()` function

#### New Quests
1. Create `Quest` objects in `QuestSystem.initialize_korean_quests()`
2. Define objectives and rewards
3. Add quest progression triggers

#### New UI Elements
1. Add drawing methods to `GameUI` class
2. Handle input in `handle_*_event()` methods
3. Update game states in `GameEngine`

#### New Player Features
1. Add stats/inventory items to `Player.__init__()`
2. Handle input in `Player.handle_event()`
3. Update behavior in `Player.update()`

## Game Design Philosophy

### Korean Cultural Integration
- **Architecture**: Accurate hanok design with proper proportions
- **Color Palette**: Traditional Korean colors (earth tones, hanbok colors)
- **Items**: Period-appropriate equipment and currency
- **Setting**: Late Joseon period atmosphere and social structures

### Witcher-Inspired Elements
- **Investigation**: Mystery-solving quests with multiple clues
- **Moral Choices**: Complex decisions affecting story outcomes
- **Character Development**: RPG progression with meaningful choices
- **Atmospheric Storytelling**: Environmental narrative through world design

## Dependencies
- **pygame>=2.5.2**: 2D graphics and input handling
- **numpy>=1.21.0**: Mathematical operations
- **pillow>=9.0.0**: Image processing

## Development Notes

- The game uses tile-based 2D graphics with pixel art aesthetic
- Camera follows player with smooth scrolling
- All coordinates use pixel units (32x32 tile size)
- Korean text is integrated throughout the UI
- Legacy 3D game files have been removed
- Project structured for single-person game development (1인 게임 개발)