# Example file showing a circle moving on screen
import pygame
import random

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0
timer = 0
lista_monedas = []
font = pygame.font.Font(None, 50)
score = 0

player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
def detectCollision(playerpos,collision):
    if pygame.Rect(playerpos.x-40,playerpos.y-40,80,80).collidelistall(collision) != []:
        return True
    return False
def detectCollisionMoneda(monedapos,collision):
    if pygame.Rect(monedapos.x,monedapos.y,25,25).collidelistall(collision) != []:
        return True
    return False
def detectCollisionEsp(playerpos,listacol):
    if pygame.Rect(playerpos.x-40,playerpos.y-40,80,80).collideobjects(listacol):
        return pygame.Rect(playerpos.x-40,playerpos.y-40,80,80).collideobjects(listacol)
    return 0
def generarMoneda(lista):
    coin_pos = pygame.Vector2(random.randint(1, screen.get_width()),random.randint(1, screen.get_height()))
    if not detectCollision(coin_pos,lista):
        lista_monedas.append(pygame.Rect(coin_pos.x,coin_pos.y,25,25))
        return
    generarMoneda(lista)

#        display_text = "You Win!"
 #       font = pygame.font.Font(None, 74)
  #      text = font.render(display_text, True, "white")
   #     text_rect = text.get_rect(center=(screen.get_width()/2, screen.get_height()/ 2))
    #    screen.blit(text, text_rect)

pygame.display.set_caption("El Juego")

# pygame.camera.init()
    

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("black")

    pygame.draw.circle(screen, "gray", player_pos, 40)

    listaparedes = [pygame.draw.rect(screen,"blue",pygame.Rect(1000,300,100,200)),pygame.draw.rect(screen,"blue",pygame.Rect(400,300,5,300)),pygame.draw.rect(screen,"blue",pygame.Rect(500,300,5,300)),pygame.draw.rect(screen,"purple",pygame.Rect(500,100,200,100))]
    text_surface = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text_surface, (100, 100))

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player_pos.y -= 300 * dt
        if detectCollision(player_pos,listaparedes):
            player_pos.y += 300 * dt
    if keys[pygame.K_s]:
        player_pos.y += 300 * dt
        if detectCollision(player_pos,listaparedes):
            player_pos.y -= 300 * dt
    if keys[pygame.K_a]:
        player_pos.x -= 300 * dt
        if detectCollision(player_pos,listaparedes):
            player_pos.x += 300 * dt
    if keys[pygame.K_d]:
        player_pos.x += 300 * dt
        if detectCollision(player_pos,listaparedes):
            player_pos.x -= 300 * dt

    if timer > 200:
            generarMoneda(listaparedes)
            timer = 0
    timer += 1
    if lista_monedas:
        n=0
        while len(lista_monedas) > n:
            pygame.draw.rect(screen,"yellow",pygame.Rect(lista_monedas[n]))
            n += 1

    if detectCollisionEsp(player_pos,lista_monedas) != 0:
        lista_monedas.remove(detectCollisionEsp(player_pos,lista_monedas))
        score += 1


    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 1000

pygame.quit()