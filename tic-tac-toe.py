import pygame, sys
import numpy as np

pygame.init()
pygame.mixer.init()
pygame.font.init()

click_sound = pygame.mixer.Sound("./assets/click.wav")
victory_sound = pygame.mixer.Sound("./assets/win.wav")

#background music
pygame.mixer.music.load("./assets/music.wav") 
pygame.mixer.music.set_volume(0.3) 
pygame.mixer.music.play(-1) 



HEIGHT = 600
WIDTH = 600

# for scoreboard 
SCOREBOARD_HEIGHT = 100
TOTAL_HEIGHT = HEIGHT + SCOREBOARD_HEIGHT
LINE_WIDTH  = 7
BOARD_ROWS = 3
BOARD_COLS = 3


# score tracking variable 
FONT = pygame.font.SysFont("Arial", 24, bold=True)
p1_wins = 0
p2_wins = 0
draws = 0



CIRCLE_RADIUS = 60
CIRCLE_WIDTH = 10


CROSS_WIDTH = 15
SPACE = 55
 
# rgb:
RGBA = (18, 18, 18) #deep dark
BLACK = (40, 20, 60, 0.5) #black - line-colour  

CIRCLE_COLOR =  (230, 230, 250, 0.8)

CROSS_COLOR = (255, 255, 20, 0.3)

BIG_LINE = (220, 20, 60)





screen = pygame.display.set_mode((WIDTH, TOTAL_HEIGHT), pygame.RESIZABLE)
pygame.display.set_caption(" TIC-TIC-TOE ") #caption
screen.fill(RGBA) #scren colour


#Board 
board =  np.zeros(  (BOARD_ROWS,BOARD_COLS)  )
# print(board)




def draw_lines():
    cell_w = WIDTH / 3
    cell_h = HEIGHT / 3
    line_w = max(3, int(min(WIDTH, HEIGHT) * 0.012))






    # horizontal-1,2
    pygame.draw.line(screen, BLACK, (0, SCOREBOARD_HEIGHT + cell_h), (WIDTH, SCOREBOARD_HEIGHT + cell_h), line_w)
    pygame.draw.line(screen, BLACK, (0, SCOREBOARD_HEIGHT + cell_h * 2), (WIDTH, SCOREBOARD_HEIGHT + cell_h * 2), line_w)

    #vertical-1,2
    pygame.draw.line(screen, BLACK, (cell_w, SCOREBOARD_HEIGHT), (cell_w, TOTAL_HEIGHT), line_w)
    pygame.draw.line(screen, BLACK, (cell_w * 2, SCOREBOARD_HEIGHT), (cell_w * 2, TOTAL_HEIGHT), line_w)



def draw_figures():
    cell_w = WIDTH / 3
    cell_h = HEIGHT / 3
    
    # circle and cross size will change dynamically with screen resizing
    circle_radius = int(min(cell_w, cell_h) * 0.3)
    circle_width = max(2, int(min(cell_w, cell_h) * 0.05))
    cross_width = max(2, int(min(cell_w, cell_h) * 0.07))
    space = int(min(cell_w, cell_h) * 0.25)

    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if board[row][col] == 1: 
                pygame.draw.circle(screen, CIRCLE_COLOR, (int(col * cell_w + cell_w / 2), int(row * cell_h + cell_h / 2 + SCOREBOARD_HEIGHT)), circle_radius, circle_width)
            elif board[row][col] == 2: 
                top_y = row * cell_h + space + SCOREBOARD_HEIGHT
                bottom_y = row * cell_h + cell_h - space + SCOREBOARD_HEIGHT
                left_x = col * cell_w + space
                right_x = col * cell_w + cell_w - space
                
                pygame.draw.line(screen, CROSS_COLOR, (left_x, bottom_y), (right_x, top_y), cross_width) 
                pygame.draw.line(screen, CROSS_COLOR, (left_x, top_y), (right_x, bottom_y), cross_width)   




def draw_scoreboard():
    # scoreboard background
    pygame.draw.rect(screen, (30, 30, 30), (0, 0, WIDTH, SCOREBOARD_HEIGHT))
    line_w = max(3, int(min(WIDTH, HEIGHT) * 0.012))
    pygame.draw.line(screen, BLACK, (0, SCOREBOARD_HEIGHT), (WIDTH, SCOREBOARD_HEIGHT), line_w)

    # font size is optimized for smaller screens
    font_size = max(16, int(WIDTH * 0.035))
    DYNAMIC_FONT = pygame.font.SysFont("Arial", font_size, bold=True)

    p1_text = DYNAMIC_FONT.render(f"Player 1 (O): {p1_wins}", True, (240, 240, 240))
    p2_text = DYNAMIC_FONT.render(f"Player 2 (X): {p2_wins}", True, (240, 240, 240))
    draw_text = DYNAMIC_FONT.render(f"Draws: {draws}", True, (240, 240, 240))
    
    info_font_size = max(12, int(WIDTH * 0.025))
    INFO_FONT = pygame.font.SysFont("Arial", info_font_size, bold=True)
    info_text = INFO_FONT.render("Press 'R' to Restart", True, (150, 150, 150))

    # positions adjusted to increase gaps between texts
    screen.blit(p1_text, (20, 15))
    screen.blit(draw_text, (int(WIDTH / 2 - draw_text.get_width() / 2), 15))
    screen.blit(p2_text, (WIDTH - p2_text.get_width() - 20, 15))
    screen.blit(info_text, (int(WIDTH / 2 - info_text.get_width() / 2), 60))


    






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
    


# winning dynamic line functions (will fit perfectly in the middle depending on window size)
def draw_vertical_winning_line(col, player):
    cell_w = screen.get_width() / 3   # getting live width of the screen
    cell_h = (screen.get_height() - SCOREBOARD_HEIGHT) / 3 # live height
    line_w = max(5, int(min(screen.get_width(), screen.get_height() - SCOREBOARD_HEIGHT) * 0.025))
    
    posX = col * cell_w + cell_w / 2  # calculating the exact center of the column
    pygame.draw.line(screen, BIG_LINE, (posX, SCOREBOARD_HEIGHT + 15), (posX, screen.get_height() - 15), line_w)   

def draw_horizontal_winning_line(row, player):
    cell_w = screen.get_width() / 3
    cell_h = (screen.get_height() - SCOREBOARD_HEIGHT) / 3
    line_w = max(5, int(min(screen.get_width(), screen.get_height() - SCOREBOARD_HEIGHT) * 0.025))
    
    posY = row * cell_h + cell_h / 2 + SCOREBOARD_HEIGHT # calculating the exact center of the row
    pygame.draw.line(screen, BIG_LINE, (15, posY), (screen.get_width() - 15, posY), line_w)    

def draw_asc_diagonal(player):
    line_w = max(5, int(min(screen.get_width(), screen.get_height() - SCOREBOARD_HEIGHT) * 0.025))
    pygame.draw.line(screen, BIG_LINE, (15, screen.get_height() - 15), (screen.get_width() - 15, SCOREBOARD_HEIGHT + 15), line_w)    
    
def draw_desc_diagonal(player):
    line_w = max(5, int(min(screen.get_width(), screen.get_height() - SCOREBOARD_HEIGHT) * 0.025))
    pygame.draw.line(screen, BIG_LINE, (15, SCOREBOARD_HEIGHT + 15), (screen.get_width() - 15, screen.get_height() - 15), line_w)

def restart():
    global player, game_over
    pygame.mixer.stop() # stop when winning sound is playing

    pygame.mixer.music.play(-1) # backg music will start newly




    screen.fill( RGBA )
    draw_lines()
    draw_scoreboard()
    player = 1
    game_over = False
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            board[row][col] = 0

   




    


draw_lines()
draw_scoreboard() 

player = 1

game_over = False



# mainloop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

        if event.type == pygame.VIDEORESIZE:
            TOTAL_WIDTH, TOTAL_HEIGHT = event.size
            WIDTH = TOTAL_WIDTH
            HEIGHT = TOTAL_HEIGHT - SCOREBOARD_HEIGHT
            
            screen = pygame.display.set_mode((WIDTH, TOTAL_HEIGHT), pygame.RESIZABLE)
            screen.fill(RGBA)
            draw_lines()
            draw_figures()
            draw_scoreboard()
            # ensures the winning line remains visible even after window resizing if the game is over
            if game_over:
                check_win(1)
                check_win(2)

        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:

            mouseX = event.pos[0] #X cordinate 
            mouseY = event.pos[1] #Y cordinate

            if mouseY > SCOREBOARD_HEIGHT:
                cell_w = WIDTH / 3
                cell_h = HEIGHT / 3
                clicked_row = int((mouseY - SCOREBOARD_HEIGHT) // cell_h)
                clicked_col = int(mouseX // cell_w)
                
                if available_square(clicked_row, clicked_col):
                    if player == 1:
                        mark_square(clicked_row, clicked_col, 1)
                        click_sound.play()
                        if check_win(player):
                            game_over = True
                            p1_wins += 1 # tracking scoreboard
                            pygame.mixer.music.stop()
                            victory_sound.play()
                        elif is_board_full():
                            game_over = True
                            draws += 1 # tracking draws
                        player = 2 

                    elif player == 2:
                        mark_square(clicked_row, clicked_col, 2)
                        click_sound.play()
                        if check_win(player):
                            game_over = True
                            p2_wins += 1 # tracking scoreboard
                            pygame.mixer.music.stop()
                            victory_sound.play()
                        elif is_board_full():
                            game_over = True
                            draws += 1 # tracking draws
                        player = 1 

                    draw_figures()       
                    draw_scoreboard() # updates the scoreboard on screen after each turn

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                restart()

    pygame.display.update()
