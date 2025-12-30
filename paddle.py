"""
Paddle entity for Brick Breaker game.

The Paddle class handles the player-controlled paddle that blocks the ball
from falling off the bottom of the screen. It moves horizontally based on
keyboard input and is constrained within screen bounds.
"""

from pyray import WHITE, Vector2, draw_rectangle_v, is_key_down
from raylib import KEY_LEFT, KEY_RIGHT

from constants import HEIGHT, WIDTH


class Paddle:
    """Represents the player-controlled paddle.

    The paddle moves left and right based on keyboard input (arrow keys).
    It's positioned at the bottom of the screen and serves as the last
    line of defense against the ball falling out of bounds.

    Attributes:
        WIDTH (float): Paddle width in pixels (class constant).
        HEIGHT (float): Paddle height in pixels (class constant).
        SPEED (float): Movement speed in pixels/second (class constant).
        size (Vector2): Dimensions (width, height) of the paddle.
        position (Vector2): Current position (top-left corner) of the paddle.
        speed (float): Current movement speed in pixels/second.
    """

    # Class constants
    WIDTH: float = 100.0
    """Paddle width in pixels."""

    HEIGHT: float = 20.0
    """Paddle height in pixels."""

    SPEED: float = 600.0
    """Paddle movement speed in pixels per second."""

    def __init__(self) -> None:
        """Initialize the paddle centered horizontally near the bottom of the screen."""
        self.size: Vector2 = Vector2(self.WIDTH, self.HEIGHT)
        # Center horizontally, position near bottom with small margin
        self.position: Vector2 = Vector2((WIDTH - self.size.x) / 2.0, HEIGHT - self.size.y * 2.0)
        self.speed: float = self.SPEED

    def draw(self) -> None:
        """Draw the paddle as a white rectangle at its current position."""
        draw_rectangle_v(self.position, self.size, WHITE)

    def move(self, dt: float) -> None:
        """Update paddle position based on keyboard input.

        Implements frame-rate independent movement with smooth acceleration.
        The paddle only moves left or right (no vertical movement).
        Boundary checking is applied after movement to keep paddle on-screen.

        Args:
            dt (float): Delta time (elapsed time since last frame) in seconds.
        """
        # Calculate movement based on input
        movement: float = 0.0

        if is_key_down(KEY_RIGHT):
            movement = self.speed * dt
        elif is_key_down(KEY_LEFT):
            movement = -self.speed * dt

        # Apply movement and immediately constrain to bounds
        self.position.x += movement
        self.check_bounds()

    def check_bounds(self) -> None:
        """Clamp paddle position within screen bounds.

        Ensures the paddle cannot move outside the left or right edges of the
        screen. Uses min/max clamping to smoothly constrain position.
        """
        self.position.x = max(0.0, min(self.position.x, WIDTH - self.size.x))
