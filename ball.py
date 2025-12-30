"""
Ball entity for Brick Breaker game.

The Ball class handles the physics, movement, and collision detection of the
game's ball. It maintains velocity, position, and speed independently to support
frame-rate independent physics calculations.
"""

from pyray import RED, Vector2, draw_circle_v, vector2_normalize

from constants import HEIGHT, WIDTH


class Ball:
    """Represents the game ball with physics and collision detection.

    The ball moves at a constant speed in a normalized velocity direction.
    It bounces off walls, bricks, and the paddle while maintaining energy.

    Attributes:
        RADIUS (float): Radius of the ball in pixels (class constant).
        BASE_SPEED (float): Initial speed of the ball in pixels/second (class constant).
        radius (float): Current radius of the ball.
        position (Vector2): Current position (center) of the ball in pixels.
        velocity (Vector2): Normalized direction vector (-1 to 1 on each axis).
        speed (float): Current movement speed in pixels/second.
    """

    # Class constants
    RADIUS: float = 10.0
    """Default ball radius in pixels."""

    BASE_SPEED: float = 400.0
    """Initial ball speed in pixels per second."""

    def __init__(self) -> None:
        """Initialize the ball at the center-top area above the paddle.

        The ball starts with a normalized diagonal velocity (-1, -1) which
        moves it upward and to the left at equal rates.
        """
        self.radius: float = self.RADIUS
        # Position ball in center horizontally, above paddle vertically
        self.position: Vector2 = Vector2(WIDTH / 2.0, HEIGHT - self.radius - 100.0)
        # Normalized diagonal velocity
        self.velocity: Vector2 = vector2_normalize(Vector2(-1.0, -1.0))
        self.speed: float = self.BASE_SPEED

    def draw(self) -> None:
        """Draw the ball as a red circle at its current position."""
        draw_circle_v(self.position, self.radius, RED)

    def move(self, dt: float) -> None:
        """Update ball position based on velocity and elapsed time.

        This implements frame-rate independent movement by multiplying velocity
        by speed by delta time. The velocity vector is always normalized.

        Args:
            dt (float): Delta time (elapsed time since last frame) in seconds.
        """
        # Calculate frame-independent movement
        movement_x: float = self.velocity.x * self.speed * dt
        movement_y: float = self.velocity.y * self.speed * dt
        self.position.x += movement_x
        self.position.y += movement_y

    def check_bounds(self) -> None:
        """Handle collisions with screen boundaries.

        The ball bounces off the left, right, and top walls by reversing the
        appropriate velocity component. The bottom boundary is a loss condition
        (checked via is_out_of_bounds()) so no bounce occurs there.

        Position clamping prevents the ball from getting stuck inside walls.
        """
        # Bounce off left/right walls
        if self.position.x - self.radius < 0.0:
            # Ball hit left wall - bounce right
            self.velocity.x = abs(self.velocity.x)
            self.position.x = self.radius
        elif self.position.x + self.radius > WIDTH:
            # Ball hit right wall - bounce left
            self.velocity.x = -abs(self.velocity.x)
            self.position.x = WIDTH - self.radius

        # Bounce off top wall (bottom wall is losing condition)
        if self.position.y - self.radius < 0.0:
            # Ball hit top wall - bounce down
            self.velocity.y = abs(self.velocity.y)
            self.position.y = self.radius

    def is_out_of_bounds(self) -> bool:
        """Check if ball has fallen off the bottom of the screen.

        Returns:
            bool: True if ball is below the screen (player loses a life).
        """
        return self.position.y - self.radius > HEIGHT

    def increase_speed(self, amount: float) -> None:
        """Increase ball speed while maintaining velocity direction.

        This is called when the player clears a layer of bricks to increase
        difficulty. The normalized velocity is preserved, only the speed
        magnitude increases.

        Args:
            amount (float): Speed increase in pixels/second.
        """
        self.speed += amount

    def set_velocity(self, vx: float, vy: float) -> None:
        """Set velocity with proper normalization.

        Creates a normalized velocity vector from the input components.
        This ensures consistent speed regardless of direction.

        Args:
            vx (float): Desired X velocity component (will be normalized).
            vy (float): Desired Y velocity component (will be normalized).
        """
        self.velocity = vector2_normalize(Vector2(vx, vy))
