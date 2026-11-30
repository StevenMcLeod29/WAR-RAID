import pygame
TS=80
WIDTH=8*TS
HEIGHT=8*TS
SIZE=(WIDTH,HEIGHT)

class End:
  def __init__(self,x,y):
    #make my title font
    self.font_fn=r"orange juice 2.0.ttf"
    self.title_font=pygame.font.Font(self.font_fn,100)
    self.title_surface=self.title_font.render("Game Over",1,(255,255,255))
    self.title_rect=self.title_surface.get_rect()
    self.title_rect.center=(x,y)
    self.message_font=pygame.font.Font(self.font_fn,50)
    #prompt to leave game
    self.message_surface=self.message_font.render("press space or triangle to leave",1,(255,255,255))
    self.message_rect=self.message_surface.get_rect()
    self.message_rect.center=(x,y+60)
    

  def draw(self,screen):
      #PUT IT ON THE SCREEN
    screen.blit(self.title_surface,self.title_rect)
    screen.blit(self.message_surface,self.message_rect)