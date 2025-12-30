# 🎮 Brick Breaker Game

A classic Brick Breaker game built with **Python** and **Raylib**, featuring smooth physics, progressive difficulty, and polished gameplay mechanics.

![Game Screenshot](https://img.shields.io/badge/Language-Python-blue) ![Framework](https://img.shields.io/badge/Framework-Raylib-green) ![Status](https://img.shields.io/badge/Status-Complete-success)

## ✨ Features

- 🎯 **Dynamic Ball Physics** - Frame-rate independent movement with realistic bouncing
- 🏓 **Angle-Based Paddle** - Hit ball at different angles based on paddle impact point
- 🧱 **Intelligent Brick Collision** - Realistic bouncing based on which side of brick is hit
- 📈 **Progressive Difficulty** - Ball speed increases with each cleared layer
- 🎨 **Clean Visual Design** - Minimalist graphics with smooth rendering at 165 FPS
- 💾 **Fully Documented Code** - Professional docstrings and type hints throughout
- 🛡️ **Robust Physics** - No ball sticking, proper collision handling, smooth gameplay

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- UV package manager (or pip)

### Installation

1. **Clone/Setup the project:**

```bash
cd graphic_py
```

1. **Install dependencies:**

```bash
uv sync
```

Or with pip:

```bash
pip install raylib>=5.5.0.4
```

1. **Run the game:**

```bash
uv run brick_breaker.py
```

## 🎮 How to Play

### Controls

- **← →** Arrow Keys - Move paddle left and right
- **ESC** - Quit game (when game over)

### Objective

1. Use the paddle to keep the ball in play
2. Destroy bricks by hitting them with the ball
3. Score 100 points for each brick destroyed
4. Clear all bricks to advance to the next level
5. Each new level increases ball speed by 50 pixels/second
6. Don't let the ball fall off the bottom - you have 3 lives!

### Game Mechanics

| Element | Description |
| --------- | ------------- |
| **Score** | +100 points per brick destroyed |
| **Lives** | Start with 3, lose 1 when ball falls off bottom |
| **Ball Speed** | Increases by 50 units after clearing each layer |
| **Difficulty** | Progressive - more bricks, faster ball |
| **Paddle Angles** | Center = straight up, edges = angled bounce |

## 📁 Project Structure

```plaintext
graphic_py/
├── brick_breaker.py      # Main game loop and collision handlers
├── ball.py               # Ball physics and movement
├── paddle.py             # Paddle control and rendering
├── bricks.py             # Brick grid management
├── constants.py          # Game configuration (tunable)
├── pyproject.toml        # Project metadata
└── README.md             # This file
```

## 🏗️ Architecture Overview

### Core Components

#### `Ball` (ball.py)

- Handles physics calculations
- Manages position, velocity, and speed
- Implements wall collision detection
- Provides collision response methods

#### `Paddle` (paddle.py)

- Processes keyboard input (arrow keys)
- Constrains movement within screen bounds
- Frame-rate independent movement

#### `Brick` & `Bricks` (bricks.py)

- Individual brick collision detection
- Grid-based brick management
- Determines collision side for realistic bouncing
- Tracks destroyed bricks for level progression

#### Main Loop (brick_breaker.py)

- **Physics Update** - Ball and paddle movement
- **Collision Detection** - Ball vs paddle, bricks, walls
- **Game State** - Score, lives, level progression
- **Rendering** - Entities and UI

## ⚙️ Configuration

Edit `constants.py` to customize the game:

```python
# Display Settings
WIDTH = 1080          # Window width (pixels)
HEIGHT = 720          # Window height (pixels)
FPS = 165            # Target refresh rate

# Game Settings
INITIAL_LIVES = 3        # Starting lives
POINTS_PER_BRICK = 100   # Score per brick
SPEED_INCREASE = 50.0    # Speed up per level
```

### Brick Grid Customization

In `bricks.py`, modify the `Bricks` class constants:

```python
ROWS = 8              # Number of rows
COLS = 12             # Number of columns
```

## 🔬 Physics Details

### Frame-Rate Independent Movement

All movement uses delta time (dt) to ensure consistent behavior regardless of frame rate:

```python
new_position = old_position + (velocity × speed × dt)
```

### Collision Detection

- **Circle-to-AABB** detection for ball vs bricks
- **Circle-to-Line** detection for ball vs paddle
- **AABB** detection for ball vs walls

### Realistic Bouncing

- Ball direction determined by collision surface
- Paddle bounces vary by impact location
- No duplicate bounces in single frame

## 📊 Game States

```plaintext
START
  ↓
PLAYING
  ├─→ Brick Hit → Score += 100
  ├─→ All Bricks Cleared → Speed +50, Reset Level
  ├─→ Ball Out → Lives -1
  │    ├─→ Lives > 0 → Reset Ball, Continue
  │    └─→ Lives = 0 → GAME OVER
  └─→ Game Over → Display Results
```

## 🎓 Learning Notes

This project demonstrates:

- **Object-Oriented Design** - Clean class hierarchy
- **Physics Simulation** - Velocity, acceleration, collision
- **Game Loop Architecture** - Update → Collision → Render
- **State Management** - Score, lives, level tracking
- **Professional Code Practices** - Type hints, docstrings, documentation
- **Raylib Integration** - Drawing, input, timing

## 🐛 Known Features & Behaviors

- ✅ Ball never gets stuck in walls or bricks
- ✅ Multiple bricks can't bounce same ball in one frame
- ✅ Paddle position adjusts bounce angle
- ✅ All physics independent of frame rate
- ✅ Score persists through level transitions

## 🚀 Future Enhancement Ideas

- 🌈 Color-coded brick rows with difficulty indicators
- 🎵 Sound effects and background music
- 📊 High score persistence to file
- 🎯 Power-ups (multi-ball, paddle size, slow-mo)
- 🌟 Particle effects on brick destruction
- 🎚️ Difficulty levels (Easy, Normal, Hard)
- 🏆 Leaderboard system

## 📝 Code Quality

- **Type Hints** - All functions have complete type annotations
- **Docstrings** - Module, class, and function documentation
- **Comments** - Complex logic explained inline
- **Constants** - Magic numbers extracted to config file
- **Error Handling** - Graceful boundary handling throughout

## 🎯 Performance

- **Target FPS**: 165 (smooth 144Hz+ monitor support)
- **Rendering**: GPU-accelerated via Raylib
- **Physics**: Optimized O(n) collision detection
- **Memory**: Minimal allocation after startup

## 📖 Resources Used

- [Raylib Documentation](https://www.raylib.com/)
- [Raylib Python Bindings](https://github.com/overdev/raylib-py)
- [Game Physics Principles](https://www.gamedev.net/tutorials/programming/general/understanding-quaternions/)

## 🤝 Contributing

Feel free to:

- Report bugs and issues
- Suggest new features
- Optimize the code
- Improve documentation

## 📄 License

Open source - use freely in your projects and learning!

## 👩‍💻 Author

Created as a learning project for Raylib game development.

---

**Enjoy the game! 🎮**

High scores welcome! 🏆

*Last Updated: December 30, 2025*
