import pygame
pygame.init()

class Title:
  def __init__(self,x,y):
    #make my title font
    self.font_fn=r"orange juice 2.0.ttf"
    self.title_font=pygame.font.Font(self.font_fn,100)
    self.title_surface=self.title_font.render("War Raid",1,(255,255,255))
    self.title_rect=self.title_surface.get_rect()
    self.title_rect.center=(x,y)
    #Gives the prompt to start the game
    self.message_font=pygame.font.Font(self.font_fn,50)
    self.message_surface=self.message_font.render("press space or X to begin",1,(255,255,255))
    self.message_rect=self.message_surface.get_rect()
    self.message_rect.center=(x,y+60)
    

  def draw(self,screen):
      #PUT IT ON THE SCREEN
    screen.blit(self.title_surface,self.title_rect)
    screen.blit(self.message_surface,self.message_rect)