"""
Game configuration and constants for Brick Breaker.

This module defines all tunable game parameters including display settings,
game mechanics, and difficulty settings. Modify these values to adjust game behavior.
"""

# ============================================================================
# DISPLAY SETTINGS
# ============================================================================
WIDTH: int = 1080
"""Game window width in pixels."""

HEIGHT: int = 720
"""Game window height in pixels."""

FPS: int = 165
"""Target frames per second for game rendering and updates."""

# ============================================================================
# GAME MECHANICS
# ============================================================================
INITIAL_LIVES: int = 3
"""Number of lives the player starts with."""

POINTS_PER_BRICK: int = 100
"""Score points awarded for destroying each brick."""

SPEED_INCREASE: float = 50.0
"""Speed increase (pixels/second) when clearing a complete layer of bricks."""
