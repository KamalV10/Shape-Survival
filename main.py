import pygame
import sys
import time
import vars as v
import defs as d

pygame.init()
screen = pygame.display.set_mode((v.WID, v.HEI))
pygame.display.set_caption(f'Shape Survival {v.VERSION}')
running = True
game_over = False
clock = pygame.time.Clock()
start_time = time.time()

player, box_enemies, circle_enemies, font_small, font_big, font_time = d.init(pygame)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if game_over and keys[pygame.K_r]:
        player, box_enemies, circle_enemies, font_small, font_big, font_time = d.init(pygame)
        game_over = False
        start_time = time.time()

    if not game_over:
        player.movement()
        player.barrier()

        for be in box_enemies:
            be.movement()
            be.barrier()
        for ce in circle_enemies:
            ce.movement()

        if player.is_hit(box_enemies) or player.is_hit(circle_enemies):
            game_over = True

    screen.fill(v.BLACK)

    if not game_over:
        player.render(screen)
        for be in box_enemies:
            be.render(screen)
        for ce in circle_enemies:
            ce.render(screen)
        current_time = time.time()
        int_time = int(current_time - start_time)
        time_render = font_time.render(f'Время: {int_time} сек.', True, v.BLUE)
        screen.blit(time_render, (10, 10))
    else:
        game_over_text = font_big.render("ПОРАЖЕНИЕ", True, v.WHITE)
        screen.blit(game_over_text, (v.WID // 2 - game_over_text.get_width() // 2, v.HEI // 2 - 40))
        restart_text = font_small.render("Нажмите R чтобы начать заново", True, v.WHITE)
        screen.blit(restart_text, (v.WID // 2 - restart_text.get_width() // 2, v.HEI // 2 + 40))
        time_text = font_time.render(f'Вы продержались {int_time} сек.', True, v.WHITE)
        screen.blit(time_text, (v.WID // 2 - time_text.get_width() // 2, v.HEI // 2 + 80))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
