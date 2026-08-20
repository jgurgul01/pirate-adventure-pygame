import pygame
import sys
import random
import os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# --- KONFIGURACJA ---
TILE_SIZE    = 20
FPS          = 60
PLAYER_SPEED = 150  # px/s
NUM_ENEMIES  = 10


# Map tiles: 0=floor, 1=wall, 2=item, 3=goal
# TODO: Fill this with 30 lists of 45 integers each (0-3)
map_data = [
    [0,0,1,1,0,0,0,0,0,0,0,1,1,1,1,1,1,1,0,1,0,0,0,0,0,1,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,2],
    [0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,2,1,0,0,1,1,1,1,0,1,0,0,1,2,1,0,0,0,1,0,0,0,1,1,1,0,0],
    [0,0,1,0,0,0,0,0,1,0,0,1,0,0,0,1,0,1,1,1,0,0,1,0,0,0,0,1,0,2,1,1,1,1,0,1,1,1,1,1,1,1,1,1,0],
    [0,0,0,0,0,1,1,0,1,0,0,1,0,1,0,1,0,1,0,0,0,0,1,0,0,0,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [0,0,0,0,1,1,1,0,1,0,0,1,0,1,0,1,0,1,0,0,0,1,1,0,0,0,1,0,0,0,1,0,0,0,0,0,1,1,0,0,0,1,0,0,1],
    [1,1,0,0,1,0,0,0,1,0,0,1,2,0,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [1,1,0,2,1,0,0,0,0,0,0,1,1,1,1,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,1,1,1,1,1,0],
    [1,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,1,0,1,1,1,1,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1,1,1,0,0,0,1,1,1,1,0,0,1,0,0,0],
    [1,0,0,1,1,1,0,1,1,1,1,1,1,0,0,1,1,1,1,1,1,0,0,0,1,0,0,0,0,1,1,1,0,0,0,1,1,1,1,0,0,0,0,0,0],
    [1,0,0,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,0,1,0,0,0,1,0,1,0,0,0,0,0,1,0,1,1],
    [0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1],
    [0,0,1,1,0,0,1,1,1,1,1,1,1,0,1,1,1,1,1,1,0,0,0,0,1,1,0,0,0,1,0,0,0,0,0,0,0,0,0,1,1,0,0,0,1],
    [1,0,0,1,0,0,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,1,0,0,1,1,1,1,1,1,0,1,0,0,0,0,1],
    [1,0,0,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,1,0,0,0,0,0,1,1,0,0,1,0,0,0,1,1],
    [1,0,0,1,0,1,1,1,0,0,0,0,0,0,0,1,0,0,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,1,0,1,0,1,1],
    [1,0,0,1,0,1,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,1,1,0,0,0,0,1,1,2,0,1,0,1,0,1,1],
    [1,0,0,0,0,1,0,0,1,1,1,1,1,1,1,0,1,1,1,0,0,0,0,0,0,0,0,2,0,0,1,0,1,0,0,0,1,1,0,0,0,1,0,1,1],
    [0,0,1,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,1,1,0,1,1,1,1,1,0,1,0,1,0,1,0,0,1,0,0,0,1,0,0,0],
    [0,0,0,0,0,1,0,0,0,0,1,0,0,0,1,0,1,2,0,0,0,1,0,0,1,0,0,0,0,0,1,0,1,0,1,0,0,0,0,0,0,1,0,0,0],
    [0,0,0,0,0,1,0,1,0,0,1,1,0,0,1,0,1,1,1,0,1,1,0,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,1,0,1,0,0,0,0,0,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,1,0,1,0,0,0,0,0,0,0,1,0,0,0,2],
    [0,1,0,1,0,0,0,0,1,1,1,1,1,0,1,0,0,0,1,0,0,0,0,1,0,0,0,1,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,1,1],
    [0,1,0,1,1,1,1,0,1,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,0,1,0,0,1,0],
    [1,1,0,0,0,0,0,0,1,0,0,1,0,0,1,1,1,0,0,0,0,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,1,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0],
    [0,0,0,1,1,1,1,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,0,0,1,0,1,0,0,1,1,1,1,0,0,1,1,1,1,1,0,0,0],
    [0,1,0,0,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,1,0,0,0,1,0,1,0,0,1,0,0,1,0,0,0,0,1,0,0,0,0,0],
    [2,1,0,0,0,0,0,0,0,0,0,0,0,0,2,1,0,0,0,0,0,2,1,0,0,0,1,0,1,0,0,0,0,0,1,0,0,0,0,1,0,0,0,1,3]
]

GRID_ROWS = len(map_data)
GRID_COLS = len(map_data[0]) if GRID_ROWS > 0 else 0
SCREEN_WIDTH  = GRID_COLS * TILE_SIZE
SCREEN_HEIGHT = GRID_ROWS * TILE_SIZE

# Pliki graficzne
FLOOR_IMAGE  = "podloga.png"
WALL_IMAGE   = "sciana.png"
PLAYER_IMAGE = "gracz.png"
ENEMY_IMAGE  = "wrog.png"
ITEM_IMAGE   = "punkt.png"
GOAL_IMAGE   = "meta.png"

def load_assets():
    floor = pygame.image.load(resource_path(FLOOR_IMAGE)).convert()
    floor = pygame.transform.scale(floor, (SCREEN_WIDTH, SCREEN_HEIGHT))
    wall  = pygame.image.load(resource_path(WALL_IMAGE)).convert_alpha()
    wall  = pygame.transform.scale(wall, (TILE_SIZE, TILE_SIZE))
    player_img = pygame.image.load(resource_path(PLAYER_IMAGE)).convert_alpha()
    player_img = pygame.transform.scale(player_img, (TILE_SIZE, TILE_SIZE))
    enemy_img  = pygame.image.load(resource_path(ENEMY_IMAGE)).convert_alpha()
    enemy_img  = pygame.transform.scale(enemy_img, (TILE_SIZE, TILE_SIZE))
    item_img   = pygame.image.load(resource_path(ITEM_IMAGE)).convert_alpha()
    item_img   = pygame.transform.scale(item_img, (TILE_SIZE, TILE_SIZE))
    goal_img   = pygame.image.load(resource_path(GOAL_IMAGE)).convert_alpha()
    goal_img   = pygame.transform.scale(goal_img, (TILE_SIZE, TILE_SIZE))
    return floor, wall, player_img, enemy_img, item_img, goal_img


def draw_map(screen, floor, wall, item_img, goal_img):
    screen.blit(floor, (0,0))
    items = []
    goal_pos = None
    for r, row in enumerate(map_data):
        for c, tile in enumerate(row):
            x, y = c * TILE_SIZE, r * TILE_SIZE
            if tile == 1:
                screen.blit(wall, (x,y))
            elif tile == 2:
                screen.blit(item_img, (x,y))
                items.append((r,c))
            elif tile == 3:
                screen.blit(goal_img, (x,y))
                goal_pos = (r,c)
    return items, goal_pos


class Player:
    def __init__(self, image):
        self.image = image
        self.start_r, self.start_c = 0, 0
        self.reset()

    def reset(self):
        self.row, self.col = self.start_r, self.start_c
        self.x = self.col * TILE_SIZE
        self.y = self.row * TILE_SIZE
        self.moving = False
        self.dir = (0,0)
        self.move_progress = 0.0
        self.move_duration = TILE_SIZE / PLAYER_SPEED
        self.score = 0

    def attempt_move(self, dr, dc):
        nr, nc = self.row + dr, self.col + dc
        if 0 <= nr < GRID_ROWS and 0 <= nc < GRID_COLS and map_data[nr][nc] != 1:
            self.moving = True
            self.dir = (dr, dc)
            self.move_progress = 0.0

    def update(self, dt):
        if self.moving:
            self.move_progress += dt
            t = min(self.move_progress / self.move_duration, 1.0)
            dr, dc = self.dir
            self.x = (self.col + dc * t) * TILE_SIZE
            self.y = (self.row + dr * t) * TILE_SIZE
            if t >= 1.0:
                self.row += dr
                self.col += dc
                self.x = self.col * TILE_SIZE
                self.y = self.row * TILE_SIZE
                self.moving = False

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))


class Enemy:
    def __init__(self, image, pos):
        self.image = image
        self.row, self.col = pos
        self.x = self.col * TILE_SIZE
        self.y = self.row * TILE_SIZE
        self.moving = False
        self.dir = (0,0)
        self.move_progress = 0.0
        self.move_duration = TILE_SIZE / PLAYER_SPEED

    def start_move(self):
        dirs = [(1,0),(-1,0),(0,1),(0,-1)]
        valid = []
        for dr, dc in dirs:
            nr, nc = self.row + dr, self.col + dc
            if 0 <= nr < GRID_ROWS and 0 <= nc < GRID_COLS and map_data[nr][nc] != 1:
                valid.append((dr, dc))
        if valid:
            self.dir = random.choice(valid)
            self.moving = True
            self.move_progress = 0.0

    def update(self, dt):
        if not self.moving:
            self.start_move()
        if self.moving:
            self.move_progress += dt
            t = min(self.move_progress / self.move_duration, 1.0)
            dr, dc = self.dir
            self.x = (self.col + dc * t) * TILE_SIZE
            self.y = (self.row + dr * t) * TILE_SIZE
            if t >= 1.0:
                self.row += dr
                self.col += dc
                self.x = self.col * TILE_SIZE
                self.y = self.row * TILE_SIZE
                self.moving = False

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))


def draw_wrapped_text(surface, text, font, color, rect, line_height):
    words = text.split(' ')
    lines = []
    current_line = ""
    for word in words:
        test_line = current_line + word + " "
        if font.size(test_line)[0] <= rect.width:
            current_line = test_line
        else:
            lines.append(current_line)
            current_line = word + " "
    if current_line:
        lines.append(current_line)

    y = rect.top
    for line in lines:
        rendered = font.render(line.strip(), True, color)
        surface.blit(rendered, (rect.left, y))
        y += line_height


def draw_wrapped_text_center(surface, text, font, color, rect, line_height):
    words = text.split(' ')
    lines = []
    current_line = ""
    for word in words:
        test_line = current_line + word + " "
        if font.size(test_line)[0] <= rect.width:
            current_line = test_line
        else:
            lines.append(current_line.strip())
            current_line = word + " "
    if current_line:
        lines.append(current_line.strip())

    y = rect.top
    for line in lines:
        rendered = font.render(line, True, color)
        line_rect = rendered.get_rect(centerx=rect.centerx, top=y)
        surface.blit(rendered, line_rect)
        y += line_height


def show_start_screen(screen):
    # Tło
    start_img = pygame.image.load(resource_path("lab.png")).convert()
    start_img = pygame.transform.scale(start_img, (SCREEN_WIDTH, SCREEN_HEIGHT))
    screen.blit(start_img, (0, 0))

    # Czcionki bold, białe
    font_instr = pygame.font.SysFont(None, 48)  # duża instrukcja
    font_space = pygame.font.SysFont(None, 36)  # mniejszy napis start

    instr_text = "Zbierz wszystkie monety, a następnie dotrzyj do skrzyni. Uważaj na Crocodalia – będzie chciał zabrać Twój skarb!"
    space_text = "SPACJA – start"

    # Parametry łamania tekstu
    rect_width = SCREEN_WIDTH - 40
    line_height = font_instr.get_linesize()

    # Ręczne zawijanie tekstu instrukcji
    words = instr_text.split(' ')
    lines = []
    current_line = ""
    for word in words:
        test_line = current_line + word + " "
        if font_instr.size(test_line)[0] <= rect_width:
            current_line = test_line
        else:
            lines.append(current_line.strip())
            current_line = word + " "
    if current_line:
        lines.append(current_line.strip())

    instr_height = len(lines) * line_height
    space_height = font_space.get_linesize()

    # Całkowita wysokość bloków
    total_height = instr_height + space_height + line_height  # odstęp 1 linii

    start_y = (SCREEN_HEIGHT - total_height) // 2

    # Rysowanie instrukcji (wyśrodkowana w pionie i poziomie)
    y = start_y
    for line in lines:
        rendered = font_instr.render(line, True, (250, 250, 250))
        rect = rendered.get_rect(centerx=SCREEN_WIDTH // 2, top=y)
        screen.blit(rendered, rect)
        y += line_height

    # Odstęp jednej linii, potem "SPACJA – start"
    y += line_height
    space_surface = font_space.render(space_text, True, (200, 200, 200))
    space_rect = space_surface.get_rect(center=(SCREEN_WIDTH // 2, y))
    screen.blit(space_surface, space_rect)

    pygame.display.flip()



def show_end_screen(screen):
    # Wczytanie obrazka końcowego
    end_img = pygame.image.load(resource_path("lab.png")).convert()
    end_img = pygame.transform.scale(end_img, (SCREEN_WIDTH, SCREEN_HEIGHT))
    screen.blit(end_img, (0, 0))

    font_title = pygame.font.SysFont(None, 72)
    font_text  = pygame.font.SysFont(None, 48)

    win = font_title.render("Wygrałeś!", True, (255,255,0))
    kod = font_text.render("Ostatnia cyfra to 5", True, (255,255,255))
    back = font_text.render("SPACJA – powrót do przygody", True, (200,200,200))

    spacing = 20
    total_height = win.get_height() + kod.get_height() + back.get_height() + spacing * 2

    start_y = (SCREEN_HEIGHT - total_height) // 2

    screen.blit(win, win.get_rect(center=(SCREEN_WIDTH//2, start_y + win.get_height()//2)))
    screen.blit(kod, kod.get_rect(center=(SCREEN_WIDTH//2, start_y + win.get_height() + spacing + kod.get_height()//2)))
    screen.blit(back, back.get_rect(center=(SCREEN_WIDTH//2, start_y + win.get_height() + spacing + kod.get_height() + spacing + back.get_height()//2)))

    pygame.display.flip()



def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("One Piece")
    clock = pygame.time.Clock()

    floor, wall, player_img, enemy_img, item_img, goal_img = load_assets()
    player = Player(player_img)

    initial_items, goal_pos = draw_map(screen, floor, wall, item_img, goal_img)
    enemies = [Enemy(enemy_img, pos)
               for pos in random.sample(
                   [(r,c) for r in range(GRID_ROWS) for c in range(GRID_COLS) if map_data[r][c]==0],
                   NUM_ENEMIES
               )]

    state = "start"
    running = True

    while running:
        dt = clock.tick(FPS) / 1000.0

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False
            if state == "start" and e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
                state = "playing"
                for r,c in initial_items:
                    map_data[r][c] = 2

        if state == "playing":
            keys = pygame.key.get_pressed()
            if not player.moving:
                if keys[pygame.K_LEFT]:  player.attempt_move(0, -1)
                if keys[pygame.K_RIGHT]: player.attempt_move(0,  1)
                if keys[pygame.K_UP]:    player.attempt_move(-1, 0)
                if keys[pygame.K_DOWN]:  player.attempt_move( 1, 0)

            player.update(dt)
            for en in enemies:
                en.update(dt)

            if map_data[player.row][player.col] == 2:
                map_data[player.row][player.col] = 0
                player.score += 1

            for en in enemies:
                if (en.row, en.col) == (player.row, player.col):
                    player.reset()
                    for r,c in initial_items:
                        map_data[r][c] = 2
                    free = [(r,c) for r in range(GRID_ROWS) for c in range(GRID_COLS) if map_data[r][c]==0]
                    for e2 in enemies:
                        e2.row, e2.col = random.choice(free)
                    break

            if (player.row, player.col) == goal_pos and all(map_data[r][c] != 2 for r,c in initial_items):
                state = "end"

            draw_map(screen, floor, wall, item_img, goal_img)
            for en in enemies: en.draw(screen)
            player.draw(screen)
            pygame.display.flip()

        elif state == "start":
            show_start_screen(screen)

        else:
            show_end_screen(screen)
            for e in pygame.event.get():
                if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
                    return

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()