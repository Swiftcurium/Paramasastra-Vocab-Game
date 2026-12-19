import pygame
import time
import random
pygame.font.init()

WIDTH, HEIGHT = 1000, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Dodge")

def make_background(width, height, cell=50):
    surface = pygame.Surface((width, height))
    surface.fill((5, 10, 40))          
    line_color = (20, 35, 90)

    for x in range(0, width, cell):
        pygame.draw.line(surface, line_color, (x, 0), (x, height))
    for y in range(0, height, cell):
        pygame.draw.line(surface, line_color, (0, y), (width, y))

    return surface


BG = make_background(WIDTH, HEIGHT)

PLAYER_WIDTH = 40
PLAYER_HEIGHT = 40

PLAYER_VEL = 5
STAR_WIDTH = 10
STAR_HEIGHT = 20
Starvel = 3

FONT = pygame.font.SysFont("comicsans", 30)

STAR_FONT = pygame.font.SysFont("comicsans", 22)

class Star:
    def __init__(self, label):
        self.label = label
        self.surface = STAR_FONT.render(label, 1, "white")
        x = random.randint(0, WIDTH - self.surface.get_width())
        self.rect = self.surface.get_rect(topleft=(x, -self.surface.get_height()))

def draw(player, elapsed_time, stars, text, scores):
    WIN.blit(BG, (0, 0))
    scoretxt = FONT.render(f"Skor: {scores}", 1, "white")
    WIN.blit(scoretxt, (10, 40))

    time_text = FONT.render(f"Time: {round(elapsed_time)}s", 1, "white")
    WIN.blit(time_text, (10, 10))

    prompt_text = FONT.render(text, 1, "white")
    WIN.blit(prompt_text, (WIDTH / 2 - prompt_text.get_width() / 2, 10))

    pygame.draw.rect(WIN, "red", player)

    for star in stars:
      WIN.blit(star.surface, star.rect)

    pygame.display.update()

lamba = ["Ibu masak jangan", 
"Budi sinau ana kamar.", "Pakdhe Tumbas Gula", "Brian dolan bal-balan"]
carita = ["Dina iki udan deres",
"Bengi-bengi adhik turu ana kamar."]
pakon = ["Tulung bukakna lawange", "Gawange bukumu", "Ayo sinau bareng", "Resik papan tulis kuwi", "Aja rame ana kela"]
pitakon = ["Kowe arep menyang ngendi?", 
"Sapa sing teka mau?", 
"Kapan ulangan Basa Jawa?", 
"Piye kabarmu dina iki?", "Kepriye carane Pak Bima dadi RT?"]
cam_saj=["Ibu masak jangan lan bapak nyapu latar.", 
"Budi sinau lan adhik dolanan.",
"Aku nggarap PR lan ibuku nyetrika klambi."
]
cam_sun=["Aku ora budal sekolah yen udah deres", "Budi sregep sinau amarga arep ulangan", "Nalika bapak teka, ibu lagi masak"]
cam_rak=["Budi adus lan sarapan esuk mau.",
"Aku tuku buku lan maca buku ana perpustakaan.",
"Ibu masak lan nyuci piring."
]
tipe = [cam_rak, cam_saj, cam_sun, lamba, pitakon, pakon, carita]
kategori = ["pakon", "pitakon", "ukara lamba", "carita", "camboran sajajar", "camboran sungsun", "camboran raket"]

def pick_text():
    source = random.choice(tipe)
    return random.choice(source), source



  

def main():
    run = True

    player = pygame.Rect(200, HEIGHT - PLAYER_HEIGHT,
                         PLAYER_WIDTH, PLAYER_HEIGHT)
    clock = pygame.time.Clock()
    start_time = time.time()
    elapsed_time = 0

    star_add_increment = 2500
    star_count = 0
    Starvel=3

    stars = []
    score=0
    hit_text = None
    curtext, curlist = pick_text()

    while run:
        star_count += clock.tick(60)
        elapsed_time = time.time() - start_time

        if star_count > star_add_increment:
            for _ in range(3):
                stars.append(Star(random.choice(kategori)))

            star_add_increment = max(200, star_add_increment - 50)
            star_count = 0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                break

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.x - PLAYER_VEL >= 0:
            player.x -= PLAYER_VEL
        if keys[pygame.K_RIGHT] and player.x + PLAYER_VEL + player.width <= WIDTH:
            player.x += PLAYER_VEL

        for star in stars[:]:
            star.rect.y += Starvel
            if star.rect.y > HEIGHT:
                stars.remove(star)
            elif star.rect.colliderect(player):
                hit_text = star.label
                if star.label == "pakon" and curtext in pakon:
                  score+=1
                elif star.label == "pitakon" and curtext in pitakon:
                  score+=1
                elif star.label == "ukara lamba" and curtext in lamba:
                  score+=1
                elif star.label=="carita" and curtext in carita:
                  score+=1
                elif star.label == "camboran sajajar" and curtext in cam_saj:
                  score+=1
                elif star.label == "camboran sungsun" and curtext in cam_sun:
                  score+=1
                elif star.label=="camboran raket" and curtext in cam_rak:
                  score+=1
                else:
                  run=False
                 
                  
                stars.remove(star)
                Starvel += 1
                curtext, curlist = pick_text()
                



        draw(player, elapsed_time, stars, curtext, score)

    pygame.quit()

    


if __name__ == "__main__":
    main()