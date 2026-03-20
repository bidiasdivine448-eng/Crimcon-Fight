import pygame

class Fighter:
    def __init__(self, x, y, controls):
        self.flip = False
        self.rect = pygame.Rect((x, y, 80, 180))
        self.vel_y = 0
        self.jump = False
        self.attacking = False
        self.attack_type = 0
        self.attack_cooldown = 0
        self.health = 100
        self.controls = controls  # ✅ stocker le dictionnaire

    def move(self, screen_width, screen_height, target):
        SPEED = 10
        GRAVITY = 2
        dx = 0
        dy = 0

        key = pygame.key.get_pressed()

        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1
        else:
            self.attacking = False

        if not self.attacking:
            # ✅ Utiliser les touches du dictionnaire directement
            if key[self.controls['left']]:
                dx = -SPEED
            if key[self.controls['right']]:
                dx = SPEED
            if key[self.controls['jump']] and not self.jump:
                self.vel_y = -30
                self.jump = True
            if key[self.controls['attack1']]:
                self.attack(target, 1)
            if key[self.controls['attack2']]:
                self.attack(target, 2)

        self.vel_y += GRAVITY
        dy += self.vel_y

        if self.rect.left + dx < 0:
            dx = -self.rect.left
        if self.rect.right + dx > screen_width:
            dx = screen_width - self.rect.right

        if self.rect.bottom + dy > screen_height - 45:
            self.vel_y = 0
            self.jump = False
            dy = screen_height - 45 - self.rect.bottom

        if target.rect.centerx > self.rect.centerx:
            self.flip = False
        else:
            self.flip = True

        self.rect.x += dx
        self.rect.y += dy

    def attack(self, target, attack_type):
        if self.attack_cooldown == 0:
            self.attacking = True
            self.attack_type = attack_type
            self.attack_cooldown = 20

            if self.flip:
                attacking_rect = pygame.Rect(
                    self.rect.centerx - (2 * self.rect.width),
                    self.rect.y,
                    2 * self.rect.width,
                    self.rect.height
                )
            else:
                attacking_rect = pygame.Rect(
                    self.rect.centerx,
                    self.rect.y,
                    2 * self.rect.width,
                    self.rect.height
                )

            if attacking_rect.colliderect(target.rect):
                damage = 10 if attack_type == 1 else 15
                target.health -= damage

    def draw(self, surface):
        pygame.draw.rect(surface, (255, 0, 0), self.rect)

        if self.attacking and self.attack_cooldown > 15:
            if self.flip:
                attacking_rect = pygame.Rect(
                    self.rect.centerx - (2 * self.rect.width),
                    self.rect.y,
                    2 * self.rect.width,
                    self.rect.height
                )
            else:
                attacking_rect = pygame.Rect(
                    self.rect.centerx,
                    self.rect.y,
                    2 * self.rect.width,
                    self.rect.height
                )
            pygame.draw.rect(surface, (0, 255, 0), attacking_rect)
