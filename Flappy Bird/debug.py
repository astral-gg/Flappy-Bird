import pygame as pg
from pathlib import Path
import os

BASE = Path(__file__).parent

os.environ["PYGAME_BLEND_ALPHA_SDL2"] = "1"

pg.init()
font = pg.font.Font(size=45)

screen = pg.display.set_mode()
width, height = screen.get_size()
clock = pg.time.Clock()

bg = pg.image.load("assets/sprites/game_images/background-night.png").convert()
base = pg.image.load("assets/sprites/game_images/base.png").convert()
bird = pg.image.load("assets/sprites/bird/bluebird-midflap.png").convert_alpha()

game_window = pg.Surface((288,512))
game_window.fill("black")
game_window.blit(bg,(0,0))
game_window.blit(base, (0,400))

# Screen shenenigans
factor = min(width/288,height/512)
scaled_w, scaled_h = 288 * factor, 512 * factor
x, y = (width-scaled_w)//2, (height-scaled_h)//2
rect = pg.Rect(x,y,scaled_w,scaled_h)
view = screen.subsurface(rect)

run = True
while run:
	screen.fill("black")
	for event in pg.event.get():
		if event.type == pg.QUIT:
			run = False
	# Draw everything in game window
	game_window.blit(bird, (30-bird.get_width()//2,280-bird.get_height()//2))
	
	# Scale game_window to screen
	pg.transform.scale(game_window, view.get_size(), view)
	
	fps_text = font.render(f"FPS: {int(clock.get_fps())}", True, "white")
	screen.blit(fps_text, (0,0))
	pg.display.flip()
	clock.tick()

pg.quit()