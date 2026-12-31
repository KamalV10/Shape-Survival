import classes as c
import vars as v
def init(pygame):
    player = c.Player(400, 400, 10, 30)
    box_enemies = [
        c.EnemyBox(100, 100, 10, 50, v.RED, 150, v.DIRECTIONS),
        c.EnemyBox(100, 700, 10, 50, v.RED, 150, v.DIRECTIONS),
        c.EnemyBox(700, 100, 10, 50, v.RED, 150, v.DIRECTIONS),
        c.EnemyBox(700, 700, 10, 50, v.RED, 150, v.DIRECTIONS),
        ]
    circle_enemies = [
        c.EnemyCircle(200, 200, 3, 25, v.GREEN, pygame.math.Vector2(v.WID // 2, v.HEI // 2)),
        c.EnemyCircle(600, 600, 3, 25, v.GREEN, pygame.math.Vector2(v.WID // 2, v.HEI // 2)),
        c.EnemyCircle(200, 600, 3, 25, v.GREEN, pygame.math.Vector2(v.WID // 2, v.HEI // 2)),
        c.EnemyCircle(600, 200, 3, 25, v.GREEN, pygame.math.Vector2(v.WID // 2, v.HEI // 2))
    ]
    font_small = pygame.font.SysFont(None, 48)
    font_big = pygame.font.SysFont(None, 120)
    font_time = pygame.font.SysFont(None, 24)
    return player, box_enemies, circle_enemies, font_small, font_big, font_time