"""
Brick entities for Brick Breaker game.

This module defines both individual Brick objects and the Bricks manager class
that handles creating, rendering, and collision detection for all bricks.
"""

from pyray import BLUE, Vector2, draw_rectangle_v
from constants import WIDTH


class Brick:
    """Represents a single destructible brick.

    A brick is a rectangular obstacle that the ball must destroy to score points.
    Bricks can be destroyed with a single ball impact and occupy a position in the
    brick grid layout.

    Attributes:
        WIDTH (float): Width of each brick in pixels (class constant).
        HEIGHT (float): Height of each brick in pixels (class constant).
        PADDING (float): Spacing between bricks in pixels (class constant).
        position (Vector2): Top-left corner position of the brick.
        size (Vector2): Dimensions (width, height) of the brick.
        active (bool): Whether the brick is still on screen (not destroyed).
    """

    # Class constants
    WIDTH: float = 80.0
    """Width of each brick in pixels."""

    HEIGHT: float = 20.0
    """Height of each brick in pixels."""

    PADDING: float = 10.0
    """Spacing between bricks in pixels."""

    def __init__(self, x: float, y: float) -> None:
        """Initialize a brick at the specified position.

        Args:
            x (float): X coordinate of the brick's top-left corner in pixels.
            y (float): Y coordinate of the brick's top-left corner in pixels.
        """
        self.position: Vector2 = Vector2(x, y)
        self.size: Vector2 = Vector2(self.WIDTH, self.HEIGHT)
        self.active: bool = True

    def draw(self) -> None:
        """Draw the brick as a blue rectangle if it's still active."""
        if self.active:
            draw_rectangle_v(self.position, self.size, BLUE)

    def is_hit(self, ball_pos: Vector2, ball_radius: float) -> tuple:
        """Check if ball collides with brick and determine collision side.

        Uses circle-to-AABB (Axis-Aligned Bounding Box) collision detection.
        Returns which side of the brick was hit to enable realistic bounce physics.

        Args:
            ball_pos (Vector2): Center position of the ball.
            ball_radius (float): Radius of the ball.

        Returns:
            tuple: (is_hit, side) where:
                - is_hit (bool): True if collision detected.
                - side (str): Which side was hit: 'top', 'bottom', 'left', or 'right'.
                              Empty string if no collision.
        """
        # Find the closest point on the brick to the ball's center
        closest_x: float = max(self.position.x, min(ball_pos.x, self.position.x + self.size.x))
        closest_y: float = max(self.position.y, min(ball_pos.y, self.position.y + self.size.y))

        # Calculate distance from ball center to closest point
        distance_x: float = ball_pos.x - closest_x
        distance_y: float = ball_pos.y - closest_y
        distance_sq: float = distance_x * distance_x + distance_y * distance_y

        # No collision if distance is greater than ball radius
        if distance_sq >= ball_radius * ball_radius:
            return False, ""

        # Calculate how much the ball overlaps each side of the brick
        overlap_left: float = ball_pos.x + ball_radius - self.position.x
        overlap_right: float = (self.position.x + self.size.x) - (ball_pos.x - ball_radius)
        overlap_top: float = ball_pos.y + ball_radius - self.position.y
        overlap_bottom: float = (self.position.y + self.size.y) - (ball_pos.y - ball_radius)

        # The side with minimum overlap is the one that was hit
        min_overlap: float = min(overlap_left, overlap_right, overlap_top, overlap_bottom)

        if min_overlap == overlap_top:
            return True, "top"
        elif min_overlap == overlap_bottom:
            return True, "bottom"
        elif min_overlap == overlap_left:
            return True, "left"
        else:
            return True, "right"


class Bricks:
    """Manages all bricks in the game.

    The Bricks manager handles creating the brick grid, rendering all bricks,
    detecting collisions, and tracking game progress through brick destruction.

    Attributes:
        ROWS (int): Number of rows in the brick grid (class constant).
        COLS (int): Number of columns in the brick grid (class constant).
        bricks (list[Brick]): List of all Brick objects in the current level.
    """

    # Class constants
    ROWS: int = 8
    """Number of brick rows in the grid."""

    COLS: int = 12
    """Number of brick columns in the grid."""

    def __init__(self) -> None:
        """Initialize the brick manager and create the initial brick grid."""
        self.bricks: list = []
        self.create_bricks()

    def create_bricks(self) -> None:
        """Create or reset the brick grid.

        Generates a centered grid of bricks with even spacing. The grid is
        positioned at the top of the screen with padding around each brick.
        """
        self.bricks.clear()

        # Calculate dimensions for centered grid
        brick_width: float = Brick.WIDTH
        brick_height: float = Brick.HEIGHT
        padding: float = Brick.PADDING

        # Center grid horizontally on screen
        total_width: float = brick_width * self.COLS + padding * (self.COLS - 1)
        start_x: float = (WIDTH - total_width) / 2.0
        start_y: float = 50.0

        # Create grid of bricks
        for row in range(self.ROWS):
            for col in range(self.COLS):
                x: float = start_x + col * (brick_width + padding)
                y: float = start_y + row * (brick_height + padding)
                self.bricks.append(Brick(x, y))

    def draw(self) -> None:
        """Draw all active bricks on screen."""
        for brick in self.bricks:
            brick.draw()

    def check_collision(self, ball_pos: Vector2, ball_radius: float) -> tuple:
        """Check if ball collides with any brick and deactivate it.

        Iterates through active bricks and returns the first collision found.
        The hit brick is marked as inactive (destroyed).

        Args:
            ball_pos (Vector2): Center position of the ball.
            ball_radius (float): Radius of the ball.

        Returns:
            tuple: (hit, side) where:
                - hit (bool): True if any brick was hit.
                - side (str): Which side was hit: 'top', 'bottom', 'left', or 'right'.
                              Empty string if no collision.
        """
        for brick in self.bricks:
            if brick.active:
                is_hit, side = brick.is_hit(ball_pos, ball_radius)
                if is_hit:
                    brick.active = False  # Destroy brick
                    return True, side
        return False, ""

    def get_active_count(self) -> int:
        """Get the number of active (non-destroyed) bricks.

        Returns:
            int: Count of bricks still on screen.
        """
        return sum(1 for brick in self.bricks if brick.active)

    def all_cleared(self) -> bool:
        """Check if all bricks are cleared"""
        return self.get_active_count() == 0

    def reset(self):
        """Reset all bricks to active state"""
        self.create_bricks()
