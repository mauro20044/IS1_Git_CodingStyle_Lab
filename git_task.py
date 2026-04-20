import random

import pygame

# Window configuration
WINDOW_SIZE = 500
GRID_SIZE = 10
CELL_SIZE = WINDOW_SIZE // GRID_SIZE
BACKGROUND_COLOR = (0, 0, 0)
REFRESH_INTERVAL_MS = 5000


def generate_color_grid(size: int) -> list[list[tuple[int, int, int]]]:
  """Generate a size x size grid of random RGB colors."""
  return [
    [
      (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
      for _ in range(size)
    ]
    for _ in range(size)
  ]


def draw_color_grid(
  surface: pygame.Surface, grid: list[list[tuple[int, int, int]]]
) -> None:
  """Draw the color grid to the given surface."""
  surface.fill(BACKGROUND_COLOR)
  for row_index, row in enumerate(grid):
    for col_index, color in enumerate(row):
      pygame.draw.rect(
        surface,
        color,
        (col_index * CELL_SIZE, row_index * CELL_SIZE, CELL_SIZE, CELL_SIZE),
      )


def main() -> None:
  """Run the main application loop."""
  pygame.init()

  screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
  pygame.display.set_caption("Procedural Color Grid")

  grid = generate_color_grid(GRID_SIZE)
  running = True

  # Trigger a custom event every 5 seconds to regenerate the grid.
  pygame.time.set_timer(pygame.USEREVENT, REFRESH_INTERVAL_MS)

  while running:
    draw_color_grid(screen, grid)
    pygame.display.flip()

    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        running = False
      elif event.type == pygame.USEREVENT:
        grid = generate_color_grid(GRID_SIZE)
      elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
        # Optional manual refresh.
        grid = generate_color_grid(GRID_SIZE)

  pygame.quit()


if __name__ == "__main__":
  main()