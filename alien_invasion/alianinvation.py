import pygame
from pygame import mixer
import random
import math

pygame.init()

# Enter the screen
screen = pygame.display.set_mode((800,600))

#background
background = pygame.image.load('bgimage.jpg')

#background sound
mixer.music.load("pixel-fight-8-bit-arcade-music-background-music-for-video-208775.mp3 ")
mixer.music.play(-1)

# Title and Icon
pygame.display.set_caption("Space Invaders")
icon = pygame.image.load("icon.png")
pygame.display.set_icon(icon)

# player
playerImg = pygame.image.load('spaceship.png')
playerX = 370
playerY = 480
playerx_change=0


# multiple aliens
alienImg = []
alienX =[]
alienY = []
alienx_change=[]
alieny_change = []
num_aliens = 6

for i in range (num_aliens):
    alienImg.append( pygame.image.load('ufo.png'))
    alienX.append(random.randint(0,736))
    alienY.append(random.randint(50,100))
    alienx_change.append(0.2)
    alieny_change.append(30)


# bullet
bulletImg = pygame.image.load('bullets.png')

bulletX= 0
bulletY = 480
bulletx_change=0
bullety_change = 1.3
bullet_state = "ready"

# scores
score_val =0
font = pygame.font.Font('freesansbold.ttf',30)

textX = 10
textY = 10

# Game over text
over_font = pygame.font.Font('freesansbold.ttf',64)


# functions
def show(x,y):
    score = font.render("Score :"+str(score_val),True,(255,255,255))
    screen.blit(score,(x,y))

def player(x,y):
    screen.blit(playerImg,(x,y))

def alien(x,y,i):
    screen.blit(alienImg[i],(x,y))
    
def fire_bullet(x,y):
    global bullet_state
    bullet_state = 'fire'
    #fires the bullet from the middle of the space ship
    screen.blit(bulletImg,(x+16,y+10))  
    
def iscollision(alienX,alienY,bulletX,bulletY):
    distance = math.sqrt((math.pow(alienX - bulletX,2)) + (math.pow(alienY - bulletY,2)))
    if distance < 25:
        return True
    else:
        return False
    
def game_over_text():   
    over_text = over_font.render("GAME OVER",True,(255,255,255))
    screen.blit(over_text,(200,250))
    
     
          
# game loop
running = True
while running:
    
    screen.fill((0,0,0))
    #background image
    screen.blit(background,(0,0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
        # if keystroke is pressed check whether its right or left  
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerx_change =  -0.5
            
            if event.key == pygame.K_RIGHT:
                playerx_change = 0.5
                
            #if space bar is pressed bullet is fired      
            if event.key == pygame.K_SPACE:
                if bullet_state == 'ready':         
                    bulletX = playerX
                    fire_bullet(bulletX,bulletY)
                  
        #if keystrocke is not pressed spaceship stopes 
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                playerx_change = 0 
                
    
            
            
            
#checking the boundaries
    #for player
    playerX += playerx_change
    if playerX <= 0:
        playerX =0
    elif playerX >= 736:
        playerX = 736
            
    #for alien
    for i in range(num_aliens):
        
        if alienY[i]>300:
            for j in range(num_aliens):
                alienY[j] = 2000
            game_over_text()
            break
            
        alienX[i] += alienx_change[i]
    
        if alienX[i] <= 0:
                alienx_change[i] =0.2
                alienY[i] += alieny_change[i]
        elif alienX[i] >= 736:
                alienx_change[i] = -0.2
                alienY[i] += alieny_change[i] 
        
        #collision
        collision = iscollision(alienX[i],alienY[i],bulletX,bulletY)
        if collision:
                bulletY = 480
                bullet_state = "ready"
                score_val +=1
                print(score_val)
                alienX[i] = random.randint(0,736)
                alienY[i] = random.randint(20,100)              
        
        alien(alienX[i],alienY[i],i)
        
    #bullet movement
    if bulletY<=0:
        bulletY = 480
        bullet_state ="ready"
        
    if bullet_state == "fire":
        fire_bullet(bulletX,bulletY)
        bulletY -= bullety_change
         
    
    player(playerX,playerY)
    show(textX,textY)
    
    pygame.display.update()