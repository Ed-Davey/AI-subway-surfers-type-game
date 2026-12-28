from dataclasses import dataclass
from random import Random
from collections.abc import Iterator
import pygame

def make_lane_sequence(seed):
    rng = Random(seed)
    while True:
        yield rng.randrange(3)

@dataclass
class Obstacle:
    lane: int
    distance: int

@dataclass
class GameState:
    player_lane: int
    obstacles: list[Obstacle]
    lanes: Iterator[int]
    score: int = 0
    game_over: bool = False

def step(state, action):
    if state.game_over:
        return

    state.player_lane = max(0, min(2, state.player_lane + action))

    for obstacle in state.obstacles:
        obstacle.distance -= 1

    nearest = state.obstacles[0]
    if nearest.distance == 0:
        if nearest.lane == state.player_lane:
            state.game_over = True
        else:
            state.score += 1
            state.obstacles.pop(0)

            distance = state.obstacles[-1].distance + 4
            state.obstacles.append(
                Obstacle(lane=next(state.lanes), distance=distance)
            )

def reset(seed):
    lanes = make_lane_sequence(seed)
    return GameState(
        player_lane=1,
        obstacles=[Obstacle(lane=next(lanes), distance=4), Obstacle(lane=next(lanes), distance=8)],
        lanes=lanes,
    )

def play():
    pygame.init()
    screen = pygame.display.set_mode((480, 420))
    pygame.display.set_caption("Three-Lane Runner")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 28)

    lane_centres = [100, 240, 380]
    player_y = 350
    tick_ms = 350

    state = reset(42)
    elapsed_ms = 0
    pending_action = 0
    running = True

    while running:
        elapsed_ms += clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    pending_action = -1
                elif event.key == pygame.K_RIGHT:
                    pending_action = 1
                elif event.key == pygame.K_r:
                    state = reset(42)
                    elapsed_ms = 0
                    pending_action = 0

        while (
            elapsed_ms >= tick_ms
            and not state.game_over
        ):
            step(state, pending_action)
            pending_action = 0
            elapsed_ms -= tick_ms

        screen.fill("#18212b")

        for x in lane_centres:
            pygame.draw.line(screen, "#465465", (x, 45), (x, 395), 2)

        player = pygame.Rect(0, 0, 32, 32)
        player.center = (lane_centres[state.player_lane], player_y)
        pygame.draw.rect(screen, "#55c5ff", player)

        tick_progress = 0.0 if state.game_over else elapsed_ms / tick_ms
        for obstacle in state.obstacles:
            if obstacle.distance > 0 or state.game_over:
                block = pygame.Rect(0, 0, 42, 24)
                draw_distance = obstacle.distance - tick_progress
                block.center = (
                    lane_centres[obstacle.lane],
                    round(player_y - draw_distance * 36),
                )
                pygame.draw.rect(screen, "#ff9457", block)

        message = f"Score {state.score}  |  Left / Right to move"
        if state.game_over:
            message = f"Collision!  Score {state.score}  |  R to restart"

        screen.blit(font.render(message, True, "white"), (16, 14))
        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    play()