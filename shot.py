import pygame
from circleshape import CircleShape

class Shot(CircleShape):
    
    
    
    def draw(self, screen):
        pygame.draw.circle(screen, (255,255,255), self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt