import pygame
import random
import sys
import os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# --- STAŁE GRY ---
SCREEN_WIDTH, SCREEN_HEIGHT = 900, 600
ROWS, COLS = 4, 6
CARD_WIDTH  = SCREEN_WIDTH // COLS
CARD_HEIGHT = SCREEN_HEIGHT // ROWS
GAP = 5
MISMATCH_DELAY = 500
MATCH_DELAY    = 500

IMAGE_NAMES = [
    "ship.png", "gomu_gomu.png", "ace.png", "brook.png",
    "franki.png", "robin.png", "chopper.png", "nami.png",
    "usop.png", "sanji.png", "zoro.png", "luffy.png"
]


def draw_start_screen(surface, title_text, info_text, font, color_title, color_info, max_width, screen_width, screen_height, line_spacing=5, extra_gap=20):
    """Rysuje ekran startowy z wyśrodkowaniem i większym odstępem przed 'SPACJA – start'."""
    # Podział tytułu na linie
    def wrap(text):
        words = text.split(' ')
        space_width, _ = font.size(' ')
        lines = []
        line = []
        for word in words:
            if sum(font.size(w)[0] for w in line) + space_width*(len(line)-1) + font.size(word)[0] <= max_width:
                line.append(word)
            else:
                lines.append(' '.join(line))
                line = [word]
        if line:
            lines.append(' '.join(line))
        return lines

    title_lines = wrap(title_text)
    info_lines = wrap(info_text)

    # Obliczenie całkowitej wysokości
    total_height = sum(font.size(l)[1] for l in title_lines) \
                   + (len(title_lines)-1) * line_spacing \
                   + extra_gap \
                   + sum(font.size(l)[1] for l in info_lines) \
                   + (len(info_lines)-1) * line_spacing

    start_y = (screen_height - total_height) // 2

    # Rysowanie tytułu
    y = start_y
    for l in title_lines:
        rendered = font.render(l, True, color_title)
        x = (screen_width - rendered.get_width()) // 2
        surface.blit(rendered, (x, y))
        y += rendered.get_height() + line_spacing

    # Dodatkowy odstęp
    y += extra_gap - line_spacing

    # Rysowanie instrukcji
    for l in info_lines:
        rendered = font.render(l, True, color_info)
        x = (screen_width - rendered.get_width()) // 2
        surface.blit(rendered, (x, y))
        y += rendered.get_height() + line_spacing

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("One Piece")
    clock = pygame.time.Clock()

    # --- EKRAN STARTOWY ---
    start_bg = pygame.image.load(resource_path("tlo_5.png")).convert()
    start_bg = pygame.transform.scale(start_bg, (SCREEN_WIDTH, SCREEN_HEIGHT))
    font_small = pygame.font.SysFont(None, 48)
    font_large = pygame.font.SysFont(None, 96)


    screen.blit(start_bg, (0, 0))
    draw_start_screen(
        screen,
        "Odkrywaj po dwie karty i znajdź wszystkie pary – połącz je, aby wygrać",
        "SPACJA – start",
        font_small,
        (255,255,255),
        (200,200,200),
        SCREEN_WIDTH - 100,
        SCREEN_WIDTH,
        SCREEN_HEIGHT,
        line_spacing=5,
        extra_gap=40  # tu ustawiasz dodatkową przerwę między instrukcją a spacją
    )
    pygame.display.flip()

    # Oczekiwanie na SPACJĘ
    while True:
        e = pygame.event.wait()
        if e.type == pygame.QUIT:
            pygame.quit(); sys.exit()
        if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
            break

    # --- ŁADOWANIE GRAFIK ---
    back_img = pygame.image.load(resource_path("tlo_1.png")).convert()
    back_img = pygame.transform.scale(back_img, (SCREEN_WIDTH, SCREEN_HEIGHT))
    card_back = pygame.image.load(resource_path("odwrot.png")).convert_alpha()
    card_back = pygame.transform.scale(card_back, (CARD_WIDTH - GAP, CARD_HEIGHT - GAP))
    card_images = []
    for name in IMAGE_NAMES:
        img = pygame.image.load(resource_path(name)).convert_alpha()
        img = pygame.transform.scale(img, (CARD_WIDTH - GAP, CARD_HEIGHT - GAP))
        card_images.append(img)

    # --- GENEROWANIE KART ---
    pool = card_images * 2
    random.shuffle(pool)
    cards = []
    for r in range(ROWS):
        for c in range(COLS):
            rect = pygame.Rect(
                c * CARD_WIDTH + GAP,
                r * CARD_HEIGHT + GAP,
                CARD_WIDTH - GAP,
                CARD_HEIGHT - GAP
            )
            cards.append({
                "rect": rect,
                "image": pool.pop(),
                "visible": False,
                "matched": False
            })

    first_card   = None
    second_card  = None
    timer_start  = 0
    hide_list    = []
    won = False

    # --- PĘTLA GRY ---
    while True:
        now = pygame.time.get_ticks()
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                pygame.quit(); sys.exit()

            if (not won
                and ev.type == pygame.MOUSEBUTTONDOWN
                and ev.button == 1
                and not hide_list
            ):
                pos = ev.pos
                for card in cards:
                    if (card["rect"].collidepoint(pos)
                        and not card["visible"]
                        and not card["matched"]
                    ):
                        card["visible"] = True
                        if not first_card:
                            first_card = card
                        else:
                            second_card = card
                            if first_card["image"] == second_card["image"]:
                                first_card["matched"] = True
                                second_card["matched"] = True
                                hide_list = [first_card, second_card]
                                timer_start = now
                                if all(c["matched"] for c in cards):
                                    won = True
                            else:
                                hide_list = [first_card, second_card]
                                timer_start = now
                            first_card = second_card = None
                        break

        if hide_list and now - timer_start >= (MATCH_DELAY if hide_list[0]["matched"] else MISMATCH_DELAY):
            for c in hide_list:
                c["visible"] = False
                if c["matched"]:
                    cards.remove(c)
            hide_list = []

        screen.blit(back_img, (0, 0))
        for card in cards:
            if card["visible"]:
                screen.blit(card["image"], card["rect"])
            else:
                screen.blit(card_back, card["rect"])

        if won:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            overlay.set_alpha(200)
            overlay.fill((0, 0, 0))
            screen.blit(overlay, (0,0))

            win_s   = font_large.render("Wygrałeś!", True, (255,255,0))
            code_s  = font_small.render("Pierwsza cyfra to 7", True, (255,255,255))
            back_s  = font_small.render("SPACJA – powrót", True, (200,200,200))

            screen.blit(win_s,  win_s.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2-60)))
            screen.blit(code_s, code_s.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2)))
            screen.blit(back_s, back_s.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2+60)))
            pygame.display.flip()

            waiting = True
            while waiting:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit(); sys.exit()
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                        pygame.time.delay(200)
                        waiting = False
                clock.tick(60)

            return

        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()
