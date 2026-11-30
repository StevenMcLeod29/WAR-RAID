#import needed libraries
import pygame
from gameplayhelper import Tank, Missile, Enemy
from introhelper import Title
from gameover import End
#initialize pygame and any connected controllers
pygame.init()
pygame.joystick.init()
#look for any connected controller and add to the list
joysticks = []
for i in range(pygame.joystick.get_count()):
    joysticks.append(pygame.joystick.Joystick(i))
#set screen dimensions   
TS=80
WIDTH=13*TS
HEIGHT=7*TS
SIZE=(WIDTH,HEIGHT)
screen=pygame.display.set_mode(SIZE)
#make intro background
brown=(118, 65, 52)
intro_bg=pygame.Surface(SIZE)
intro_bg.fill(brown)
title=Title(WIDTH/2, HEIGHT/2-50)
title.draw(screen)
#make gameplay background
blue=(34,116,165)
make_bg=pygame.Surface(SIZE)
make_bg.fill(blue)
tank=Tank(520,520)
#make endgame
red=(255,0,0)
done_bg=pygame.Surface(SIZE)
done_bg.fill(red)
enemies=pygame.sprite.Group()
num_ships=[3]
done=End(WIDTH/2, HEIGHT/2-50)
done.draw(screen)
#add bad guys
for i in range(num_ships[0]):
    enemy=Enemy(SIZE,num_ships)
    enemy.health = 1
    enemies.add(enemy)
#make the sound
whoosh=pygame.mixer.Sound('laser.mp3')
clock=pygame.time.Clock()
bonk=pygame.mixer.Sound('bonk.mp3')
theme=pygame.mixer.Sound('war.mp3')
bomb=pygame.mixer.Sound('bomb.mp3')
#define game portion variables
running=1
intro=2
playing=3
end=4
missiles=[]
score_total=0
lives=3
bombs = 0             
next_bomb_score = 5000
bomb_alert_timer = 0
#use game font
oj=r"orange juice 2.0.ttf"
score_font=pygame.font.Font(oj,40)

#make high scores
#puts the score into a file if there is previous highscore, if not, creates the file
try:
    with open("highscore.txt", "r") as file:
        high_score = int(file.read().strip())
except (FileNotFoundError, ValueError):
    high_score = 0
    
#start the game
while running:
    while intro:
        #blit bg 
        screen.blit(intro_bg,(0,0))
        title.draw(screen)
        pygame.display.flip()
        events=pygame.event.get()
        for e in events:
            #start game by pressing spacebar or x button on controller
            if e.type==pygame.KEYDOWN:
                bonk.play()
                if e.key==pygame.K_SPACE:
                    print('Start')
                    intro=0
                    theme.play(-1)
            elif e.type == pygame.JOYBUTTONDOWN:
                if e.button == 0:
                    intro = 0
                    theme.play(-1)
            #exit game if window is closed
            elif e.type==pygame.QUIT:
                intro=0
                playing=0
                end=0
                running=False
    while playing:
        events=pygame.event.get()
        blue=(34,116,165)
        make_bg=pygame.Surface(SIZE)
        make_bg.fill(blue)
        screen.blit(make_bg,(0,0))
        #make it move
        tank.draw(screen)
        
        #every 5000 points earned, a bomb power up is awarded
        #start the graphic for new bomb
        if score_total >= next_bomb_score:
            bombs += 1
            next_bomb_score += 5000
            bomb_alert_timer = 120
        for e in events:
            if e.type==pygame.QUIT:
                running=0
                playing=0
            #set controls for shooting missiles and bombs
            elif e.type == pygame.KEYDOWN:
                if e.key==pygame.K_SPACE:
                    whoosh.play()
                    missiles.append(Missile(tank.rect.centerx,tank.rect.top,))
                if e.key == pygame.K_b and bombs > 0:
                    bombs -= 1
                    bomb.play()
                    #every enemy killed,100 points are awarded
                    for enemy in enemies:
                        if not enemy.exploded:
                            enemy.explode()
                            score_total += 100
            elif e.type == pygame.JOYBUTTONDOWN:
                if e.button == 0:  
                    whoosh.play()
                    missiles.append(Missile(tank.rect.centerx, tank.rect.top))
                elif e.button == 1 and bombs > 0:  
                    bombs -= 1
                    bomb.play()
                    for enemy in enemies:
                        if not enemy.exploded:
                            enemy.explode()
                            score_total += 100
        #make the tank move and increase speed as score increases, caps at 13
        tank.check_keys(events)
        tank.speed = min(7 + (score_total // 1000), 13)
        enemies.update()
        #slowly increases the wave of enemies depending on the number of points
        while len(enemies) < 3 + (score_total // 2000):
            new_enemy = Enemy(SIZE, num_ships[0])
            new_enemy.vy += (score_total // 2000)*0.125
            new_enemy.health = min(1 + (score_total // 2000), 3)
            enemies.add(new_enemy)
        #draw missiles and check for collision with enemies
        for missile in missiles[:]:
            missile.update()
            missile.draw(screen)
            #removes missiles if they go off-screen to save game speed
            if missile.y < 0 or missile.y > HEIGHT:
                missiles.remove(missile)
                continue
            #defines points when enemies are hit and helps print score total    
            for enemy in enemies:
                target_hit=100
                if not enemy.exploded and enemy.rect.colliderect(missile.rect):
                    enemy.take_hit()
                    missiles.remove(missile)
                    if enemy.exploded:
                        score_total += target_hit
                        print("Score:", score_total)
                        print(score_total)
                    break
                    
        #if enemy gets past ship without being destroyed, a life is lost            
        for enemy in list(enemies) :
            if enemy.exploded and enemy.explosion_timer <= 0:
                enemies.remove(enemy)
            elif not enemy.exploded and enemy.rect.top >= HEIGHT:
                lives -= 1
                bonk.play()
                enemies.remove(enemy)
                #music stops if game is over
                if lives <= 0:
                    theme.stop()
                    if score_total > high_score:
                        #new highscore overwrites previous number in file if higher
                        high_score = score_total
                        with open("highscore.txt", "w") as file:
                            file.write(str(high_score))
                    playing = 0
                
                
                
        screen.blit(make_bg,(0,0))
        tank.draw(screen)
        enemies.draw(screen)
        for missile in missiles[:]:        
            missile.draw(screen)
        
        #All game information drwan blitted, and placed
        lives_surface = score_font.render(f"Lives: {lives}", True, (255, 255, 255))
        screen.blit(lives_surface, (900, HEIGHT - 40))
        
        score_surface = score_font.render(f"Score: {score_total}",True,(255, 255, 255))
        screen.blit(score_surface, (20, HEIGHT-40))
        
        bombs_surface = score_font.render(f"Bombs (B/Circle): {bombs}", True, (255, 215, 0))
        screen.blit(bombs_surface, (WIDTH // 2 - 100, HEIGHT - 40))
        
        high_surface = score_font.render(f"High Score: {high_score}", True, (255, 255, 255))
        screen.blit(high_surface, (20, 15))
        #flashing bomb notifications when new bomb is awarded
        if bomb_alert_timer > 0:
            if (bomb_alert_timer // 10) % 2 == 0:    
                alert_surface = score_font.render("+1 BOMB! (B / Circle)", True, (255, 255, 255))
                alert_rect = alert_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 80))
                screen.blit(alert_surface, alert_rect)
            bomb_alert_timer -= 1
            
        pygame.display.flip()   
        clock.tick(60)
    while end:
        #blit bg
        screen.blit(done_bg,(0,0))
        done.draw(screen)
        final_score = score_font.render(f"Final Score: {score_total}", True, (255, 215, 0))
        fs_rect = final_score.get_rect(center=(WIDTH / 2, HEIGHT / 2 + 80))
        screen.blit(final_score, fs_rect)
        events=pygame.event.get()
        
        final_score = score_font.render(f"Final Score: {score_total}", True, (255, 215, 0))
        fs_rect = final_score.get_rect(center=(WIDTH / 2, HEIGHT / 2 + 80))
        screen.blit(final_score, fs_rect)

        high_score_text = score_font.render(f"High Score: {high_score}", True, (255, 255, 255))
        hs_rect = high_score_text.get_rect(center=(WIDTH / 2, HEIGHT / 2 + 130))
        screen.blit(high_score_text, hs_rect)
        
        pygame.display.flip()
        for e in events:
            
            if e.type == pygame.QUIT:
                end = 0
                running = False
            if e.type==pygame.KEYDOWN:
                if e.key==pygame.K_SPACE:
                    print('Quit')
                    end=0
                    running=False
            elif e.type == pygame.JOYBUTTONDOWN:
                if e.button == 3:
                    end = 0
                    running = False
pygame.quit()
