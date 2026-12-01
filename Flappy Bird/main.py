import pygame as pg
import sys
from scrolling_layer import Scrolling_layer
import random
from bird import Bird
from pipe import Pipe
import os
from button import Button
from score import ScoreSystem
import json
import tween

os.environ["PYGAME_BLEND_ALPHA_SDL2"] = "1"

pg.init()
pg.mixer.init()
font = pg.font.Font(None,42)

def show_txt(txt, display, pos):
	text = font.render(txt, True, "white")
	display.blit(text, pos)

class Game():
	
	def __init__(self):
		# Game Variables
		self.game_running = False
		self.start = False # Not use
		
		# File
		self.BASE = os.path.dirname(os.path.abspath(__file__))
		
		# Main display or Screen
		self.screen = pg.display.set_mode(vsync=1)
		self.width, self.height = self.screen.get_size()
		
		# Smaller display for performance
		self.game_window = pg.Surface((288,512))
		self.gw, self.gh = self.game_window.get_size()
		self.clock = pg.time.Clock()
		
		# Screen Shinenigens
		self.factor = min(self.width/288, self.height/512)
		self.scaled_w, self.scaled_h = 288 * self.factor, 512 * self.factor
		self.x, self.y = (self.width - self.scaled_w)//2, (self.height - self.scaled_h)//2
		rect = pg.Rect(self.x,self.y,self.scaled_w,self.scaled_h)
		self.view = self.screen.subsurface(rect)
		
		# Intializing Game Classes and oading Game assets at the time of launch so they dont get reloaded once states machine get involved
		self.base = Scrolling_layer(f"{self.BASE}/assets/sprites/game_images/base.png",(0,self.gh - 112),self.gw, self.gh, dx=155)
		self.background_day = Scrolling_layer(f"{self.BASE}/assets/sprites/game_images/background-day.png",(0,0),self.gw,self.gh,dx=30)
		self.background_night = Scrolling_layer(f"{self.BASE}/assets/sprites/game_images/background-night.png",(0,0),self.gw,self.gh,dx=30)
		
		# Player
		self.player = Bird((25,240), self.base.rect.y ,f"{self.BASE}/assets")
		
		# Pipe
		self.normal_image = pg.image.load(f"{self.BASE}/assets/sprites/game_images/pipe-green.png").convert_alpha()
		self.inverted_image = pg.transform.flip(self.normal_image, False, True)
		
		# Buttons
		self.restart_button = Button(f"{self.BASE}/assets/sprites/button/play.png",(self.gw//2, 340), self.BASE)
		self.start_button = Button(f"{self.BASE}/assets/sprites/button/play.png",(self.gw//2, 340), self.BASE)
		
		# Misc assets
		self.game_over = pg.image.load(f"{self.BASE}/assets/sprites/game_images/gameover.png").convert_alpha()
		self.game_over_rect = self.game_over.get_rect(center=(self.gw//2, 125))
		
		# Score System
		self.score_system = ScoreSystem(self.BASE,(self.gw, self.gh))
		
	def run(self):
		day = random.choice([True, False])
		pipe_group = pg.sprite.Group()
		number_pipes = 4
		spacing = 192
		starting_x = self.gw
		highest_score = 0
		
		# Misc Variables
		was_alive_prev_frame = False
		
		# White fade - Effect
		white_fade_overlay = pg.Surface(self.game_window.get_size()).convert()
		white_fade_overlay.fill("white")
		white_fade_overlay.set_alpha(0)
		white_fade_tween = tween.Tween(255,0,0.7,tween.ease_out)
		
		# Game Over - Effect
		game_over_drop_down = tween.Tween(-125,125,0.2,tween.ease_out)
		
		# Score Board - Effect
		score_board_slide_up = tween.Tween(700,180,0.4,tween.ease_out)
		
		# Restart Button - Effect
		restart_button_slide_up = tween.Tween(700,340,0.4,tween.ease_out)
		
		for pipe in range(number_pipes):
			pipe_group.add(Pipe((starting_x + pipe * spacing,256), self.gw, self.gh, self.player.image.get_height(), self.normal_image, self.inverted_image, pipe, spacing))
		
		save_score = False
		run = True
		
		while run:
			dt = min(0.04, self.clock.tick(60)/1000)
			
			for event in pg.event.get():
				if event.type == pg.QUIT:
					run = False
					sys.exit()
				
				if event.type == pg.FINGERDOWN and self.player.alive:
					self.player.flap = True
					
				if event.type == pg.FINGERDOWN:
					x,y = (event.x * self.width - self.x)//self.factor, (event.y * self.height - self.y)//self.factor
					
					if not self.player.alive:
						
						if self.restart_button.rect.collidepoint((x,y)) and restart_button_slide_up.finished:
							day = random.choice([True, False])
							
							if highest_score < self.player.score:
								self.score_system.regen_highest_score_surfaces(self.player.score)
								
							self.player.reset()
							save_score = False
							for pipe in pipe_group:
								pipe.reset()
							self.game_running = True
						
					if self.start_button.rect.collidepoint((x,y)):
						self.start = True
						self.game_running = True
			
			if not white_fade_tween.finished:
				white_fade_tween.update(dt)
				white_fade_overlay.set_alpha(white_fade_tween.value)
			
			# Update or Animate
			self.player.animate()
			
			if self.player.alive:
				if day:
					self.background_day.update(dt)
				else:
					self.background_night.update(dt)
				
				self.base.update(dt)
				if self.start:
					pipe_group.update(dt)
			
			if self.start:
				if self.player.alive:
					was_alive_prev_frame = self.player.update(dt,was_alive_prev_frame)
				else:
					self.player.update(dt, False)
			
			# Draw
			if day:
				self.background_day.draw(self.game_window)
			else:
				self.background_night.draw(self.game_window)
			
			for pipe in pipe_group:
				if self.start:
					pipe.draw(self.game_window)
				
			self.player.draw(self.game_window)
			self.base.draw(self.game_window)
			if self.player.alive:
				self.score_system.show_score(self.player.score, self.game_window)
			
			if not self.player.alive and self.player.landed:
				# Restart Button
				if not restart_button_slide_up.finished:
					restart_button_slide_up.update(dt)
					restart_button_slide_up_y = restart_button_slide_up.value
					self.restart_button.rect.centery = restart_button_slide_up_y
				self.restart_button.draw(self.game_window)
				
				# Game Over 
				if not game_over_drop_down.finished:
					game_over_drop_down.update(dt)
					game_over_y = game_over_drop_down.value
					self.game_over_rect.y = game_over_y
				else:
					game_over_y = 125
					self.game_over_rect.y = game_over_y
				self.game_window.blit(self.game_over, self.game_over_rect)
				
				# Score Board
				if not score_board_slide_up.finished:
					score_board_slide_up.update(dt)
					score_board_y = score_board_slide_up.value
					self.score_system.score_board_surface_rect.y = score_board_y
				else:
					self.score_system.score_board_surface_rect.y = 180
				self.score_system.show_scoreboard(self.game_window,self.player.score)
				
				if not save_score:
					try:
						data = None
						with open(f"{self.BASE}/score.json","r") as file:
							data = json.load(file)
							highest_score = max(data["score"])
							
						with open(f"{self.BASE}/score.json","w") as file:
							data["score"].append(self.player.score)
							json.dump(data, file)
							
					except FileNotFoundError:
						with open(f"{self.BASE}/score.json","w") as file:
							data = {"score": [self.player.score]}
							json.dump(data, file)
					
					save_score = True
			
			if not self.start:
				self.start_button.draw(self.game_window)
				
			# Collision Checks
			for pipe in pipe_group:
				if pipe.rect.colliderect(self.player.rect) or pipe.inverted_rect.colliderect(self.player.rect):
					if self.player.alive:
						self.player.hit_sound.play()
						self.player.die_sound.play()
						was_alive_prev_frame = True
						
					self.player.alive = False	
					self.game_running = False
				
				if not pipe.scored:
					if pipe.rect.centerx < self.player.rect.centerx:
						pipe.scored = True
						self.player.score += 1
						self.player.point_sound.play()
			
			# Applying Effects - Reset
			if was_alive_prev_frame:
				white_fade_tween.reset()
				game_over_drop_down.reset()
				score_board_slide_up.reset()
				restart_button_slide_up.reset()
				was_alive_prev_frame = False
			
			self.game_window.blit(white_fade_overlay, (0,0))
					
			# Scale game_window to view or screen
			pg.transform.scale(self.game_window, self.view.get_size(), self.view)
			
			pg.display.flip()
		pg.quit()


if __name__ == "__main__":
	game = Game()
	game.run()