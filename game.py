import pygame
import sys
import os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS  # folder tymczasowy używany w .exe
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# --- IMPORT MINI-GIER ---
import memory       # moduł z funkcją main() dla gry Memory
import serduszka    # moduł z funkcją main_game() dla gry „Chwytaj serca”
import labirynt     # moduł z funkcją main() dla gry Labirynt / Pac-Man

# --- USTAWIENIA OKNA ---
SCREEN_WIDTH   = 900
SCREEN_HEIGHT  = 600
TEXT_MARGIN_X  = 80
TEXT_Y         = 50    # Y pozycji tekstu w banerze
TEXT_SPEED     = 2     # mniejsza = szybsze literkowanie

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("One Piece")
FONT = pygame.font.SysFont("arial", 28)

# --- ŚCIEŻKI DO TEŁ ---
START_BG   = "poczatek.png"
SCENE_BGS  = [
    "scena1.png",  # scena 1
    "scena2.png",  # scena 2 (Memory)
    "scena3.png",  # scena 3 (Serduszka)
    "scena4.png",  # scena 4 (Labirynt)
    "scena5.png"   # scena 5 (Finał + list)
]
LETTER_BG  = "list.png"        # tło listu
FINAL_IMG  = "zakonczenie.png" # nowy obrazek końcowy

# --- DIALOGI WG SCEN ---
texts = [
    [  # SCENA 1
        "Karol: Kama, patrz! To ta wyspa – na pewno tutaj jest ten legendarny skarb!",
        "Kama: Trochę się boję... ale skoro jesteś tu ze mną, to dam radę!",
        "Karol: Chodźmy! Może po drodze znajdziemy coś dobrego do zjedzenia.",
        "Kama: Oby tylko nie warzywa...",
        "Karol: Ooo, tam jest wejście do jaskini! Idziemy?",
        "Kama: Tylko uważaj na nietoperze!"
    ],
    [  # SCENA 2 (Memory)
        "Karol: Zobacz, tam coś jest...",
        "Karol: Jakaś ogromna skrzynia. Myślisz, że to to, czego szukaliśmy?",
        "Kama: Chyba tak, ale spójrz – ma dziwną kłódkę i tablicę z obrazkami.",
        "Karol: Wygląda na zagadkę!",
        "Kama: Jesteś gotów?",
        "Karol: Pewnie! Zaraz pokażę, co potrafię!",
        "Karol: Udało się! Pierwsza cyfra kodu to 7.",
        "Kama: Wpisz ją od razu, żeby nie zapomnieć!"
    ],
    [  # SCENA 3 (Serduszka)
        "Julia: Witajcie. Nie każdy potrafi dotrzeć aż tutaj.",
        "Kama: Kim jesteś?",
        "Karol: Wyglądasz, jakbyś znała wszystkie sekrety tej wyspy!",
        "Kama: Znasz może kolejną cyfrę?",
        "Julia: Pewnie... Ale nie zdradzę wam jej tak łatwo.",
        "Kama: Co mamy zrobić?",
        "Julia: Musicie zdobyć moje serce...",
        "Julia: Druga cyfra to 3.",
        "Kama: Wpisuję 3!",
        "Julia: Ostatnia cyfra czeka po drugiej stronie morza. Musicie tam popłynąć, ale uważajcie, na tej wyspie nie jest bezpiecznie..."
    ],
    [  # SCENA 4 (Labirynt)
        "Karol: Nowa wyspa! To tu znajdziemy ostatnią cyfrę.",
        "Kama: Wygląda strasznie... Ale damy radę!",
        "Karol: Ciekaw, przed czym Julia nas ostrzegała...",
        "Karol: Zrobione! Trzecia cyfra to 5.",
        "Kama: Teraz wracamy do skrzyni!"
    ],
     # SCENA 5 (Finał + list)
    [
        "Karol: Ostatnia cyfra... 5! Otwieram skrzynię!",
        "Kama: Ale tu jasno! Karol, patrz – jest pełna złota!",
        "Karol: O rany! Złoto, klejnoty... i... co to za papier?",
        "Kama: Wygląda jak list!",
"""Gratulacje, dzielny piracie!
    Udało Ci się przejść przez wszystkie próby, rozwiązać zagadki i odnaleźć legendarny skarb tej wyspy.
    Niech ta nagroda przyniesie Ci mnóstwo sławy i bogactwa na wszystkich morzach świata.
    Pamiętaj, że największą siłą każdego kapitana jest jego zgrana załoga i odwaga do podejmowania nowych wyzwań.
    Przygoda nigdy się nie kończy – przed Wami kolejne nieodkryte lądy i tajemnice oceanu!""",
        "Julia: Co teraz zrobicie z takim skarbem?",
        "Karol: A ty, Julia, co planujesz dalej?",
        "Julia: Jeszcze nie wiem. Może zostanę tu na chwilę, a może poszukam nowych przygód.",
        "Karol: Dołącz do nas! Ale pod jednym warunkiem...",
        "Julia: Jakim?",
        "Karol: Musisz ogarniać jedzenie! Piracki brzuch nie zna litości.",
        "Kama: To prawda... On je za trzech!",
        "Julia: (z uśmiechem) W takim razie... płynę z wami!",
        "Karol: Załoga powiększona! I czas na ucztę!"
    ]

    ]


def wrap_text(text, font, max_width):
    lines = []
    paragraphs = text.split("\n")  # dzielenie po enterach w oryginalnym tekście
    for para in paragraphs:
        words = para.split(" ")
        cur = ""
        for w in words:
            test = f"{cur} {w}".strip()
            if font.size(test)[0] <= max_width:
                cur = test
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def start_screen():
    bg = pygame.image.load(resource_path(START_BG))
    bg = pygame.transform.smoothscale(bg, (SCREEN_WIDTH, SCREEN_HEIGHT))
    screen.blit(bg, (0,0))
    msg = FONT.render("Naciśnij SPACJĘ, aby rozpocząć przygodę", True, (255,255,255))
    screen.blit(msg, msg.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2)))
    pygame.display.flip()
    while True:
        e = pygame.event.wait()
        if e.type == pygame.QUIT:
            pygame.quit(); sys.exit()
        if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
            return

def main():
    # inicjalizacja tła scen
    bg_surfaces = []
    for fn in SCENE_BGS:
        img = pygame.image.load(resource_path(fn))
        img = pygame.transform.smoothscale(img, (SCREEN_WIDTH, SCREEN_HEIGHT))
        bg_surfaces.append(img)
    letter_surf = pygame.image.load(resource_path(LETTER_BG))
    letter_surf = pygame.transform.smoothscale(letter_surf, (SCREEN_WIDTH, SCREEN_HEIGHT))

    # start
    start_screen()

    # dialogi + mini-gry
    scene = 0
    line_index = 0
    raw = texts[scene][line_index]
    wrapped = wrap_text(raw, FONT, SCREEN_WIDTH - 2*TEXT_MARGIN_X)
    full_text = "\n".join(wrapped)
    disp_text = ""
    char_index = 0
    clock = pygame.time.Clock()

    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
                if char_index < len(full_text):
                    disp_text = full_text
                    char_index = len(full_text)
                else:
                    prev_scene, prev_line = scene, line_index

                    if line_index < len(texts[scene]) - 1:
                        line_index += 1
                    else:
                        if scene < len(texts) - 1:
                            scene += 1
                            line_index = 0
                        else:
                            scene = None
                            break

                    if prev_scene == 1 and prev_line == 5:
                        memory.main()
                        pygame.event.clear()
                    if prev_scene == 2 and prev_line == 6:
                        serduszka.main_game()
                        pygame.event.clear()
                    if prev_scene == 3 and prev_line == 2:
                        labirynt.main()
                        pygame.event.clear()

                    if scene is not None:
                        raw = texts[scene][line_index]
                        wrapped = wrap_text(raw, FONT, SCREEN_WIDTH - 2*TEXT_MARGIN_X)
                        full_text = "\n".join(wrapped)
                        disp_text = ""
                        char_index = 0
        else:
            if scene is not None and char_index < len(full_text) and pygame.time.get_ticks() % TEXT_SPEED == 0:
                disp_text += full_text[char_index]
                char_index += 1

            if scene is not None:
                if scene == 4 and line_index == 4:
                    screen.blit(letter_surf, (0,0))
                else:
                    screen.blit(bg_surfaces[scene], (0,0))

            if scene is not None:
                for i, ln in enumerate(disp_text.split("\n")):
                    surf = FONT.render(ln, True, (20,20,20))
                    y = TEXT_Y + i * FONT.get_linesize()
                    screen.blit(surf, (TEXT_MARGIN_X, y))

            pygame.display.flip()
            clock.tick(60)
            continue
        break

    # --- ZAMIANA KOŃCOWEGO EKRANU NA GRAFIKĘ ---
    final_img = pygame.image.load(resource_path(FINAL_IMG))
    final_img = pygame.transform.smoothscale(final_img, (SCREEN_WIDTH, SCREEN_HEIGHT))
    screen.blit(final_img, (0, 0))
    pygame.display.flip()

    while True:
        e = pygame.event.wait()
        if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
            pygame.quit(); sys.exit()
        if e.type == pygame.QUIT:
            pygame.quit(); sys.exit()

if __name__ == "__main__":
    main()
