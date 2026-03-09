from circleshape import *
from constants import *
from shot import *

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x , y , PLAYER_RADIUS)
        self.rotation = 0
        self.cooldown = 0
    
    
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self , screen):
        pygame.draw.polygon(screen , "white" , self.triangle() , LINE_WIDTH)
    
    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt
    
    def update(self, dt):
        keys = pygame.key.get_pressed()
        self.cooldown -= dt

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            if not self.cooldown > 0:
                self.shoot()
                self.cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS

    def move(self, dt):
        unit_vector = pygame.Vector2(0 , 1)
        vector = unit_vector.rotate(self.rotation)
        speed_vector = vector * PLAYER_SPEED * dt
        self.position += speed_vector

    def shoot(self):
        bullet = Shot(self.position.x, self.position.y , SHOT_RADIUS)
        
        #setting the bullet velocity
        unit_vector = pygame.Vector2(0,1)
        vector = unit_vector.rotate(self.rotation)
        bullet_speed = vector * PLAYER_SHOT_SPEED
        bullet.velocity = bullet_speed

    

