"""
Brick Breaker Game - Main game loop and collision handling.

This is the main entry point for the Brick Breaker game. It handles the game loop,
collision detection between game entities (ball, paddle, bricks), score tracking,
lives management, and rendering of the game state.

The game follows a classic breakout/brick breaker pattern:
1. Player controls paddle to keep ball in play
2. Ball destroys bricks on contact
3. Player loses a life when ball falls off screen
4. Game ends when all lives are lost
5. Difficulty increases each time all bricks are cleared

Game Flow:
    - Initialize window and game entities
    - Main loop processes input, physics, collisions, and rendering
    - Game state is updated each frame based on collision results
    - UI shows score, lives, and speed
    - Game over state triggered when lives reach zero
"""

from pyray import (
    BLACK,
    YELLOW,
    GREEN,
    Vector2,
    begin_drawing,
    check_collision_circle_line,
    clear_background,
    draw_text,
    end_drawing,
    get_frame_time,
    init_window,
    set_target_fps,
    window_should_close,
)

from ball import Ball
from bricks import Bricks
from constants import FPS, HEIGHT, WIDTH, INITIAL_LIVES, POINTS_PER_BRICK, SPEED_INCREASE
from paddle import Paddle

# ============================================================================
# INITIALIZATION
# ============================================================================
init_window(WIDTH, HEIGHT, "Brick Breaker")
set_target_fps(FPS)


# ============================================================================
# COLLISION HANDLERS
# ============================================================================


def check_ball_paddle_collision(ball: Ball, paddle: Paddle) -> None:
    """Check if ball collides with paddle with angle-based bouncing.

    When the ball hits the paddle, it bounces at different angles depending on
    where it impacts:
    - Center of paddle: straight up (bounce_x = 0)
    - Left edge: bounces left and up
    - Right edge: bounces right and up

    This gives the player control over ball direction and adds skill to the game.

    Args:
        ball (Ball): The game ball to check collision for.
        paddle (Paddle): The paddle to check collision against.
    """
    collision = check_collision_circle_line(ball.position, ball.radius, paddle.position, Vector2(paddle.position.x + paddle.size.x, paddle.position.y))

    if collision and ball.velocity.y > 0:
        # Only bounce if ball is moving downward (towards paddle)

        # Calculate bounce angle based on where ball hit the paddle
        paddle_center = paddle.position.x + paddle.size.x / 2.0
        ball_offset = ball.position.x - paddle_center
        max_offset = paddle.size.x / 2.0

        # Normalize offset to [-1, 1] range
        normalized_offset = ball_offset / max_offset
        normalized_offset = max(-1.0, min(1.0, normalized_offset))

        # Calculate bounce velocity with angle variation
        # center = straight up, edges = angled bounce
        bounce_x = normalized_offset * 0.8  # 0.8 factor for more vertical trajectory
        bounce_y = -1.0 if normalized_offset == 0.0 else -(1.0 - abs(normalized_offset) * 0.5)

        ball.set_velocity(bounce_x, bounce_y)

        # Push ball up to prevent getting stuck inside paddle
        ball.position.y = paddle.position.y - ball.radius - 1.0


def check_ball_brick_collision(ball: Ball, bricks: Bricks) -> bool:
    """Check if ball collides with any brick and handle bounce.

    Bounces the ball based on which side of the brick it hit:
    - Top/bottom collision: reverse Y velocity
    - Left/right collision: reverse X velocity

    This creates realistic physics where the ball bounces perpendicular
    to the surface it hits.

    Args:
        ball (Ball): The game ball to check collision for.
        bricks (Bricks): The brick manager to check collisions against.

    Returns:
        bool: True if collision detected and brick destroyed.
    """
    hit, side = bricks.check_collision(ball.position, ball.radius)
    if hit:
        # Bounce based on collision side for realistic physics
        if side == "top" or side == "bottom":
            ball.velocity.y *= -1.0
        elif side == "left" or side == "right":
            ball.velocity.x *= -1.0
        return True
    return False


def reset_ball(ball: Ball, paddle: Paddle) -> None:
    """Reset ball to starting position on top of paddle.

    Called when player loses a life or clears all bricks. Positions the ball
    at the center of the paddle with an upward diagonal velocity.

    Args:
        ball (Ball): The ball to reset.
        paddle (Paddle): The paddle to position ball above.
    """
    paddle_center = paddle.position.x + paddle.size.x / 2.0
    ball.position = Vector2(paddle_center, paddle.position.y - ball.radius - 5.0)
    # Use proper normalized velocity for diagonal movement
    ball.set_velocity(-1.0, -1.0)


# ============================================================================
# GAME STATE INITIALIZATION
# ============================================================================

# Create game entities
paddle = Paddle()
ball = Ball()
bricks = Bricks()

# Game variables
score: int = 0
"""Current player score (increments with each brick destroyed)."""

lives: int = INITIAL_LIVES
"""Number of lives remaining."""

game_over: bool = False
"""Whether the game has ended (all lives lost)."""

layer_cleared: int = 0
"""Number of brick layers (complete grids) cleared by player."""


# ============================================================================
# MAIN GAME LOOP
# ============================================================================

while not window_should_close():
    # Get time elapsed since last frame
    dt: float = get_frame_time()

    # Update game state only if not game over
    if not game_over:
        # ====== PHYSICS UPDATE ======
        paddle.move(dt)
        ball.move(dt)
        ball.check_bounds()

        # ====== COLLISION DETECTION ======
        # Check brick collision first (before paddle) to avoid multiple bounces in one frame
        if check_ball_brick_collision(ball, bricks):
            score += POINTS_PER_BRICK

            # Check if all bricks cleared
            if bricks.all_cleared():
                layer_cleared += 1
                ball.increase_speed(SPEED_INCREASE)
                bricks.reset()
                reset_ball(ball, paddle)
        # Only check paddle collision if no brick collision this frame
        else:
            check_ball_paddle_collision(ball, paddle)

        # Check if ball fell off screen
        if ball.is_out_of_bounds():
            lives -= 1
            if lives <= 0:
                game_over = True
            else:
                # Reset ball without ending game
                reset_ball(ball, paddle)

    # ====== RENDERING ======
    begin_drawing()
    clear_background(BLACK)

    # Draw game entities
    bricks.draw()
    paddle.draw()
    ball.draw()

    # ====== UI RENDERING ======
    score_text = f"Score: {score}"
    lives_text = f"Lives: {lives}"
    speed_text = f"Speed: {int(ball.speed)}"

    draw_text(score_text, 20, 20, 20, YELLOW)
    draw_text(lives_text, WIDTH - 200, 20, 20, YELLOW)
    draw_text(speed_text, WIDTH // 2 - 50, 20, 20, YELLOW)

    # Display game status messages
    if game_over:
        draw_text("GAME OVER - Press ESC to quit", WIDTH // 2 - 200, HEIGHT // 2, 30, YELLOW)
        draw_text(f"Final Score: {score}", WIDTH // 2 - 150, HEIGHT // 2 + 50, 25, GREEN)
    elif bricks.all_cleared():
        draw_text("LEVEL COMPLETE! Next wave incoming...", WIDTH // 2 - 250, HEIGHT // 2 - 30, 25, GREEN)

    end_drawing()
