import pygame
import random 
class Tank(pygame.sprite.Sprite):
    def __init__(self,x,y):
        #make tank a sprite
        pygame.sprite.Sprite.__init__(self)
        TS=80
        #tank creation            
        self.tank_path=r"kenney_top-down-tanks-remastered\PNG\Retina\tank_huge.png"
        self.og_image=pygame.image.load(self.tank_path).convert_alpha()
        scale_factor = 0.4
        new_width = int(self.og_image.get_width() * scale_factor)
        new_height = int(self.og_image.get_height() * scale_factor)
        self.image = pygame.transform.smoothscale(self.og_image, (new_width, new_height))
        self.image = pygame.transform.rotate(self.image, 180)
        #initializes position and speed
        self.x=x
        self.y=y
        self.rect= self.image.get_rect(center=(int(self.x), int(self.y)))
        self.speed=7   
  
    def check_keys(self,events):
        #sets controls and movement mechanisms
        keys= pygame.key.get_pressed()
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        elif keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if pygame.joystick.get_count() > 0:
            joy = pygame.joystick.Joystick(0)
            axis_x = joy.get_axis(0)
            if axis_x > 0.2:
                self.rect.x += self.speed
            elif axis_x < -0.2:
                self.rect.x -= self.speed
        #set boundaries so tank doesn't go off screen
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > 1040:
            self.rect.right = 1040
    def draw(self,screen):
        #blit tank on the screen
        screen.blit(self.image, self.rect)
        
        
class Missile:
    def __init__(self, x, y,speed=10):
        #intialize missile speed and coordinates
        self.x = x
        self.y = y
        self.speed = speed        

        fp = r"kenney_top-down-tanks-remastered\PNG\Retina\shotRed.png"
        raw_image = pygame.image.load(fp).convert_alpha()
        self.image = pygame.transform.rotozoom(raw_image,0, 0.8)
        self.rect = self.image.get_rect(center=(int(self.x), int(self.y)))

    def update(self):
        #moves missile each frame
        self.y -= self.speed
        self.rect.center = (int(self.x), int(self.y))

    def draw(self, screen):
        screen.blit(self.image, self.rect)
        
        
class Enemy(pygame.sprite.Sprite):
    def __init__(self,size,num_ships=4):
        #make enemy a sprite
        pygame.sprite.Sprite.__init__(self)
        #ramdomize color of tank
        blue=r"kenney_top-down-tanks-remastered\PNG\Ships\tank_blue.png"
        black=r"kenney_top-down-tanks-remastered\PNG\Ships\tank_dark.png"
        green=r"kenney_top-down-tanks-remastered\PNG\Ships\tank_green.png"
        tankers=[blue,black,green]
        choice=random.choice(tankers)
        self.image=pygame.image.load(choice).convert_alpha()
        #randomize starting X coordinates
        self.width, self.height =size
        self.num_ships=num_ships
        self.x=random.randint(40,self.width -40)
        self.y=random.randint(-80, -30)
        self.vy=random.randint(1,1)
        self.rect=self.image.get_rect(center=(self.x,self.y))
        
        #intitial health
        self.health = 3
        self.exploded = False
        self.explosion_timer = 0
        
    def take_hit(self):
        #health decreases when missile hits it
        self.health -= 1
        if self.health <= 0 and not self.exploded:
            self.explode()
    def explode(self):
        #tank changes to explosion graphic
        self.exploded = True
        explosion_path = r"kenney_top-down-tanks-remastered\PNG\Retina\explosion4.png"
        exp1 = pygame.image.load(explosion_path).convert_alpha()
        old_center = self.rect.center
        self.image = pygame.transform.smoothscale(exp1, (80, 80))
        self.rect = self.image.get_rect(center=old_center)
        # explosion stays on screen for 0.25 seconds(15/60fps)
        self.explosion_timer = 15
        
    def update(self):
        if self.exploded:
            self.explosion_timer -= 1
            if self.explosion_timer <= 0:
                self.kill()
            return

        self.y += self.vy
        self.rect.centery = int(self.y)
        
        