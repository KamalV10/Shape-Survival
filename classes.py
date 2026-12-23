import pygame
import math
import vars as v
import random

class Player():
    def __init__(self, x, y, speed, size):
        self.x = x
        self.y = y
        self.speed = speed
        self.size = size

    def movement(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.y -= self.speed
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x -= self.speed 
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.y += self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += self.speed

    def barrier(self):
        if self.x < self.size:
            self.x = self.size
        if self.x > v.WID - self.size:
            self.x = v.WID - self.size
        if self.y < self.size:
            self.y = self.size
        if self.y > v.HEI - self.size:
            self.y = v.HEI - self.size

    def render(self, screen):
        pygame.draw.rect(screen, v.WHITE, (self.x, self.y, self.size, self.size))

    def get_rect(self):
            return pygame.Rect(self.x, self.y, self.size, self.size)
    
    def is_hit(self, enemies):
        for enemy in enemies:
            if self.get_rect().colliderect(enemy.get_rect()):
                return True
        return False
    
class EnemyBox():
    def __init__(self, x, y, speed, size, color, frames, directions):
        self.pos = pygame.math.Vector2(x, y)
        self.speed = speed
        self.size = size
        self.color = color
        self.frames = frames
        self.directions = directions
        self.direction = random.choice(directions)

    def movement(self):
        if self.frames <= 0:
            self.direction = random.choice(self.directions)
            self.frames = 30
        self.pos += self.direction * self.speed
        self.frames -= 1

    def barrier(self):
        if self.pos.x < 0:
            self.pos.x = 0
        if self.pos.x > v.WID - self.size:
            self.pos.x = v.WID - self.size
        if self.pos.y < 0:
            self.pos.y = 0
        if self.pos.y > v.HEI - self.size:
            self.pos.y = v.HEI - self.size

    def render(self, screen):
        pygame.draw.rect(screen, self.color, (self.pos.x, self.pos.y, self.size, self.size))

    def get_rect(self):
        return pygame.Rect(self.pos.x, self.pos.y, self.size, self.size)

    def check_collision(self, other):
        return self.get_rect().colliderect(other.get_rect())

class EnemyCircle():
    def __init__(self, x, y, speed, size, color):
        self.pos = pygame.math.Vector2(x, y)
        self.speed = speed
        self.size = size
        self.color = color
        self.center = pygame.math.Vector2(v.WID // 2, v.HEI // 2)
        offset = self.pos - self.center
        self.orbit_radius = offset.length()
        self.angle = math.atan2(offset.y, offset.x)

    def movement(self):
        self.angle += self.speed * 0.01
        self.pos.x = self.center.x + self.orbit_radius * math.cos(self.angle)
        self.pos.y = self.center.y + self.orbit_radius * math.sin(self.angle)

    def render(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.pos.x), int(self.pos.y)), self.size)

    def get_rect(self):
        return pygame.Rect(self.pos.x - self.size, self.pos.y - self.size, self.size * 2, self.size * 2)
    
    def check_collision(self, other):
        return self.get_rect().colliderect(other.get_rect())