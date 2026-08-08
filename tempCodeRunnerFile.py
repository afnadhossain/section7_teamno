import pygame, sys
import numpy as np

pygame.init()
pygame.mixer.init()

click_sound = pygame.mixer.Sound("./assets/click.wav")
victory_sound = pygame.mixer.Sound("./assets/win.wav")

#background music

pygame.mixer.music.load("./assets/music.wav") 
pygame.mixer.music.set_volume(0.3) 
pygame.mixer.music.play(-1) 





HEIGHT = 600
WIDTH = 600
LINE_WIDTH  = 7
BOARD_ROWS = 3
BOARD_COLS = 3


CIRCLE_RADIUS = 60
CIRCLE_WIDTH = 10


CROSS_WIDTH = 15
SPACE = 55
 
# rgb:
RGBA = (135, 206, 250, 0.8) #skyblue
BLACK = (40, 20, 60, 0.5) #black - line-colour  

CIRCLE_COLOR =  (230, 230, 250, 0.8)

CROSS_COLOR = (255, 255, 20, 0.3)

BIG_LINE = (220, 20, 60)





screen = pygame.display.set_mode( (WIDTH, HEIGHT) )
pygame.display.set_caption("Afnad's TIC-TAC-TOE") #caption
screen.fill(RGBA) #scren colour


#Board 
board =  np.zeros(  (BOARD_ROWS,BOARD_COLS)  )
# print(board)




def draw_lines():
    # horizontal-1
    pygame.draw.line( screen, BLACK, (0,200), (600,200),LINE_WIDTH  )
    # horizontal-2
    pygame.draw.line( screen, BLACK, (0,400), (600,400),LINE_WIDTH  )


    #vertical-1
    pygame.draw.line( screen, BLACK, (200,0), (200,600), LINE_WIDTH)
    #vertical-1
    pygame.draw.line( screen, BLACK, (400,0), (400,600), LINE_WIDTH)



def draw_figures():
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if board[row][col] == 1: #checking player-1 marking move
                pygame.draw.circle(screen, CIRCLE_COLOR,  (int( col * 200 + 100 ), int(row * 200 + 100)) , CIRCLE_RADIUS, CIRCLE_WIDTH )
            elif board[row][col] == 2:
                pygame.draw.line(screen, CROSS_COLOR, (col * 200 + SPACE, row * 200 + 200 - SPACE ), (col * 200 + 200 -SPACE, row * 200 + SPACE), CROSS_WIDTH   ) 
                pygame.draw.line(screen, CROSS_COLOR, (col * 200 + SPACE, row * 200 + SPACE), (col * 200 + 200 - SPACE, row * 200 + 200 - SPACE), CROSS_WIDTH  )   #pattern bujte hobe    


def mark_square(row, col, player):
    board[row][col] = player



def available_square(row, col):
    if board[row][col] == 0:
        return True
    else:
        return False

def is_board_full():
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if board[row][col] == 0:
                return False
    else:
        return True
            

def check_win(player):
    # vertical win check
    for col in range(BOARD_COLS):
        if board[0][col] == player and board[1][col] == player and board[2][col] == player:
            draw_vertical_winning_line(col, player)
            return True

    #horizontal winning check
    for row in range(BOARD_ROWS):
        if board[row][0] == player and board[row][1] == player and board[row][2] == player:
            draw_horizontal_winning_line(row, player)
            return True   


    #asc diagonal winning check
    if board[2][0] == player and board[1][1] == player and board[0][2] == player:
        draw_asc_diagonal(player)
        return True


    #desc diagonal winning check
    if board[0][0] == player and board[1][1] == player and board[2][2] == player:
            draw_desc_diagonal(player)
            return True

    return False    
    


def draw_vertical_winning_line(col, player):
    posX = col * 200 + 100 

    if player == 1:
        color = BIG_LINE

    elif player == 2:
        color = BIG_LINE

    pygame.draw.line(screen, color, (posX, 15), (posX, HEIGHT - 15), 15)   

def draw_horizontal_winning_line(row, player):
    posY = row * 200 + 100

    if player == 1:
        color = BIG_LINE

    elif player == 2:
        color = BIG_LINE

    pygame.draw.line(screen, color, (15, posY), (WIDTH-15, posY ), 15)    



def draw_asc_diagonal(player):
    if player == 1:
        color = BIG_LINE
    
    elif player == 2:
        color = BIG_LINE
    
    pygame.draw.line(screen, color, (15, HEIGHT), (HEIGHT-15, 15 ), 15)    
    
def draw_desc_diagonal(player):
    if player == 1:
        color = BIG_LINE
        
    elif player == 2:
        color = BIG_LINE
        
    pygame.draw.line(screen, color, (15, 15), (WIDTH - 15, HEIGHT - 15 ), 15)

def restart():
    global player, game_over
    pygame.mixer.stop() #winning sound cholle off hye jabe

    pygame.mixer.music.play(-1) # backg music will start newly




    screen.fill( RGBA )
    draw_lines()
    player = 1
    game_over = False
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            board[row][col] = 0

   




    


draw_lines()

player = 1

game_over = False



# mainloop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:

            mouseX = event.pos[0] #X cordinate 
            mouseY = event.pos[1] #Y cordinate


            clicked_row = int(mouseY // 200)
            clicked_col = int(mouseX // 200)


            if available_square( clicked_row, clicked_col ):
                if player == 1:
                    mark_square( clicked_row, clicked_col, 1 )
                    click_sound.play()
                    if check_win( player ):
                        game_over = True
                        pygame.mixer.music.stop()
                        victory_sound.play()
                    player = 2 

                elif player == 2:
                    mark_square( clicked_row, clicked_col, 2 )
                    click_sound.play()
                    if check_win( player ):
                        game_over = True
                        pygame.mixer.music.stop()
                        victory_sound.play()
                    player = 1 

                draw_figures()       

           

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                restart()



    pygame.display.update()