import pygame as pg
import random

class Pipe(pg.sprite.Sprite):
	
	def __init__(self, pos, W, H, player_height, image, inverted_image, pipe_number, space):
		super().__init__()
		
		# Pipe position
		self.pipe_number = pipe_number
		self.x, self.y = pos
		self.W, self.H = W, H
		self.space = space
		
		# Center of gap
		self.hinge_point = random.randint(50, 350)
		
		# Player_height
		self.player_height_factor = int(player_height * 2.65)
		
		# Image
		self.image = image
		self.inverted_image = inverted_image
		
		# Rect
		self.normal_y = self.hinge_point + self.player_height_factor + self.image.get_height()//2
		self.rect = self.image.get_rect(center=(self.x, self.normal_y))
		self.inverted_y = self.hinge_point - (self.player_height_factor + self.image.get_height()//2)
		self.inverted_rect = self.inverted_image.get_rect(center=(self.x, self.inverted_y))
		
		# Movement
		self.vel = self.x
		self.dx = 155
		
		# Score
		self.scored = False
	
	def draw(self, screen):
		screen.blit(self.image, self.rect)
		screen.blit(self.inverted_image, self.inverted_rect)
		#pg.draw.circle(screen, color=(255,0,0),center=(self.x, self.hinge_point),radius=5)
	
	def update(self, dt):
		self.vel -= self.dx * dt
		
		if self.vel < -self.image.get_width():
			self.vel = self.space + self.W + 244
			self.scored = False
			
			# New gap
			self.induce_gap_change()
			
		
		self.rect.x = self.inverted_rect.x = round(self.vel)
	
	def induce_gap_change(self):
		self.hinge_point = random.randint(50, 350)
		self.normal_y = self.hinge_point + self.player_height_factor + self.image.get_height()//2
		self.inverted_y = self.hinge_point - (self.player_height_factor + self.image.get_height()//2)
			
		self.rect.centery = self.normal_y
		self.inverted_rect.centery = self.inverted_y
			
	def reset(self):
		self.scored = False
		self.vel = (self.W + self.space * self.pipe_number)
		self.induce_gap_change()
		#self.rect.centerx = self.inverted_rect.centerx = self.x