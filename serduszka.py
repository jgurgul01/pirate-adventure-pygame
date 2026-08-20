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
SCREEN_WIDTH, SCREEN_HEIGHT = 900, 600

# Ścieżki do grafik
PLAYER_IMG = "skrzynia.png"
HEART_IMG  = "serce.png"
BAD_IMG    = "bomba.png"
BG_IMG     = "tlo_5.png"

# Ile serc trzeba złapać, by wygrać (druga cyfra)
TARGET_SCORE = 10

def start_screen(screen, FONT, bg):
    screen.blit(bg, (0, 0))

    # Funkcja do dzielenia tekstu na linie
    def wrap(text, max_width):
        words = text.split(' ')
        space_width, _ = FONT.size(' ')
        lines = []
        line = []
        for word in words:
            line_width = sum(FONT.size(w)[0] for w in line) + space_width * (len(line) - 1)
            if line_width + FONT.size(word)[0] <= max_width:
                line.append(word)
            else:
                lines.append(' '.join(line))
                line = [word]
        if line:
            lines.append(' '.join(line))
        return lines

    # Teksty
    title_text = "Chwytaj serca i unikaj bomb! Zdobądź odpowiednią liczbę punktów, aby wygrać."
    info_text = "SPACJA – start"

    # Podział na linie
    title_lines = wrap(title_text, SCREEN_WIDTH - 100)
    info_lines = wrap(info_text, SCREEN_WIDTH - 100)

    # Odstępy
    line_spacing = 5
    extra_gap = 40

    # Oblicz całkowitą wysokość
    total_height = sum(FONT.size(l)[1] for l in title_lines) \
                   + (len(title_lines) - 1) * line_spacing \
                   + extra_gap \
                   + sum(FONT.size(l)[1] for l in info_lines) \
                   + (len(info_lines) - 1) * line_spacing

    start_y = (SCREEN_HEIGHT - total_height) // 2

    # Rysowanie opisu
    y = start_y
    for l in title_lines:
        rendered = FONT.render(l, True, (255, 255, 255))
        x = (SCREEN_WIDTH - rendered.get_width()) // 2
        screen.blit(rendered, (x, y))
        y += rendered.get_height() + line_spacing

    # Dodatkowa przerwa
    y += extra_gap - line_spacing

    # Rysowanie instrukcji startu
    for l in info_lines:
        rendered = FONT.render(l, True, (200, 200, 200))
        x = (SCREEN_WIDTH - rendered.get_width()) // 2
        screen.blit(rendered, (x, y))
        y += rendered.get_height() + line_spacing

    pygame.display.flip()

    # Czekamy na SPACE
    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
                return
        pygame.time.Clock().tick(60)

def game_over_screen(screen, FONT, bg):
    screen.blit(bg, (0,0))
    font_big = pygame.font.SysFont("arialblack", 90, bold=True)
    shadow  = font_big.render("GAME OVER", True, (30,0,0))
    main_t  = font_big.render("GAME OVER", True, (230,30,30))
    instr   = FONT.render("ENTER lub SPACJA – spróbuj ponownie", True, (255,255,255))
    screen.blit(shadow, shadow.get_rect(center=(SCREEN_WIDTH//2+4, SCREEN_HEIGHT//2-76)))
    screen.blit(main_t, main_t.get_rect(  center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2-80)))
    screen.blit(instr,  instr.get_rect(     center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2+62)))
    pygame.display.flip()
    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if e.type == pygame.KEYDOWN and e.key in (pygame.K_RETURN, pygame.K_SPACE):
                return
        pygame.time.Clock().tick(60)

def victory_screen(screen, FONT, bg):
    screen.blit(bg, (0,0))
    txt1 = FONT.render("Druga cyfra to 3", True, (30,200,30))
    txt2 = FONT.render("SPACJA – powrót do przygody", True, (255,255,255))
    screen.blit(txt1, txt1.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 10)))
    screen.blit(txt2, txt2.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 50)))
    pygame.display.flip()
    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
                return
        pygame.time.Clock().tick(60)

def main_game(level=1):
    pygame.init()
    pygame.font.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("One Piece")
    clock = pygame.time.Clock()
    FONT = pygame.font.SysFont("arial", 28, bold=True)

    # Wczytaj grafiki z użyciem resource_path
    bg       = pygame.transform.smoothscale(pygame.image.load(resource_path(BG_IMG)).convert(), (SCREEN_WIDTH, SCREEN_HEIGHT))
    player   = pygame.transform.smoothscale(pygame.image.load(resource_path(PLAYER_IMG)).convert_alpha(), (90, 90))
    heart    = pygame.transform.smoothscale(pygame.image.load(resource_path(HEART_IMG)).convert_alpha(), (35, 35))
    heart_ic = pygame.transform.smoothscale(heart, (28,28))
    bad      = pygame.transform.smoothscale(pygame.image.load(resource_path(BAD_IMG)).convert_alpha(), (37, 37))

    lanes = [SCREEN_WIDTH//8, 3*SCREEN_WIDTH//8, 5*SCREEN_WIDTH//8, 7*SCREEN_WIDTH//8]
    speed = {1:3, 2:6}.get(level, 9)

    if level == 1:
        start_screen(screen, FONT, bg)

    while True:
        score, lives = 0, 3
        lane_idx     = 0
        items = []

        while True:
            clock.tick(60)
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if e.type == pygame.KEYDOWN:
                    if e.key == pygame.K_LEFT  and lane_idx > 0: lane_idx -= 1
                    if e.key == pygame.K_RIGHT and lane_idx < 3: lane_idx += 1

            player_rect = player.get_rect(midbottom=(lanes[lane_idx], SCREEN_HEIGHT-50))

            if not items or items[-1]['rect'].y > SCREEN_HEIGHT//2:
                lane   = random.choice(lanes)
                is_bad = random.randint(1,3) == 1
                rect   = bad.get_rect(midtop=(lane,0)) if is_bad else heart.get_rect(midtop=(lane,0))
                items.append({'rect':rect, 'bad':is_bad})

            for it in items[:]:
                it['rect'].y += speed
                if it['rect'].colliderect(player_rect):
                    if it['bad']:
                        lives -= 1
                    else:
                        score += 1
                    items.remove(it)
                elif it['rect'].bottom > player_rect.top:
                    if not it['bad']:
                        lives -= 1
                    items.remove(it)

            if lives <= 0:
                game_over_screen(screen, FONT, bg)
                break

            screen.blit(bg, (0,0))
            status = FONT.render(f"Punkty: {score}  Poziom: {level}", True, (255,255,255))
            screen.blit(status, (20, 20))
            for i in range(lives):
                screen.blit(heart_ic, (SCREEN_WIDTH - 40 - i*35, 20))
            for it in items:
                screen.blit(bad if it['bad'] else heart, it['rect'])
            screen.blit(player, player_rect)
            pygame.display.flip()

            if score >= TARGET_SCORE:
                if level < 3:
                    lvl_font = pygame.font.SysFont("arialblack", 70, bold=True)
                    lvl_txt  = lvl_font.render(f"POZIOM {level+1}!", True, (255,255,255))
                    cont_txt = FONT.render("SPACJA – kontynuuj", True, (255,255,255))
                    screen.blit(lvl_txt,  lvl_txt.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2-40)))
                    screen.blit(cont_txt, cont_txt.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2+50)))
                    pygame.display.flip()
                    while True:
                        for e in pygame.event.get():
                            if e.type == pygame.QUIT:
                                pygame.quit(); sys.exit()
                            if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
                                break
                        else:
                            clock.tick(60)
                            continue
                        break
                    return main_game(level+1)
                else:
                    victory_screen(screen, FONT, bg)
                    return

if __name__ == "__main__":
    main_game(1)
