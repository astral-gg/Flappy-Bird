import pygame as pg
import random

class Bird(pg.sprite.Sprite):
	
	def __init__(self, pos, ground, base_path):
		super().__init__()
		
		# Position
		self.ox, self.oy = pos
		self.x, self.y = pos
		
		# Asset
		self.colors = ["blue","red","yellow"]
		self.images = self.load_assets(base_path)
		self.rotated_image = None
		
		# Animation and state
		self.alive = True
		self.flap = False
		self.score = 0
		self.current_frame = 0
		self.frame_counter = 0
		self.max_frame = 9
		
		# Image
		self.color = random.choice(self.colors)
		self.image = self.images[self.color][self.current_frame]
		self.rect = self.image.get_rect(center=pos)
		
		# Movement
		self.gravity = 900
		self.vel = 0
		self.ground = ground - self.image.get_height()
		self.landed = False
		self.temp = 0
		
		# Sounds
		self.flap_sound = pg.mixer.Sound(f"{base_path}/audio/wing.ogg")
		self.flap_sound.set_volume(0.6)
		
		self.die_sound = pg.mixer.Sound(f"{base_path}/audio/die.ogg")
		self.die_sound.set_volume(0.4)
		
		self.point_sound = pg.mixer.Sound(f"{base_path}/audio/point.ogg")
		self.point_sound.set_volume(0.2)
		
		self.hit_sound = pg.mixer.Sound(f"{base_path}/audio/hit.ogg")
		self.hit_sound.set_volume(0.3)
		
		# Score
		self.score = 0
		
	def draw(self, screen):
		if self.rotated_image:
			screen.blit(self.rotated_image, self.rect)
		else:
			screen.blit(self.image, self.rect)
		
	def update(self,dt,was_alive_prev_fame):
		if not self.landed:
			self.rotated_image = self.image
			
		if self.alive or self.rect.y - 3 < self.ground:
			self.vel += self.gravity * dt
			self.temp = self.vel * dt
			self.rect.y += self.temp
				
		if self.flap and self.alive:
			self.vel = -358
			self.flap_sound.play()
			self.flap = False
		
		if self.rect.centery < 0:
			if self.alive:
				self.hit_sound.play()
				self.die_sound.play()
			self.alive = False
			was_alive_prev_fame = True
			
		if self.rect.centery > self.ground and not self.landed:
			if self.alive:
				self.hit_sound.play()
				self.die_sound.play()
			self.alive = False
			self.landed = True
			was_alive_prev_fame = True
			
		return was_alive_prev_fame
	
	def animate(self):
		if self.alive:
			self.frame_counter += 1
			if self.frame_counter == self.max_frame:
				self.current_frame += 1
				self.frame_counter = 0
			
			if self.current_frame > 2:
				self.current_frame = 0
		
		self.image = self.images[self.color][self.current_frame]
			
	
	def load_assets(self, base_path):
		images = {}
		for color in self.colors:
			downflap = pg.image.load(f"{base_path}/sprites/bird/{color}bird-downflap.png").convert_alpha()
			midflap = pg.image.load(f"{base_path}/sprites/bird/{color}bird-midflap.png").convert_alpha()
			upflap = pg.image.load(f"{base_path}/sprites/bird/{color}bird-upflap.png").convert_alpha()
			
			images[color] = {
			0: downflap,
			1: midflap,
			2: upflap
			}
		
		return images
	
	def reset(self):
		self.score = 0
		self.vel = 0
		self.rect.centerx, self.rect.centery = self.ox, self.oy
		self.alive = True
		self.flap = False
		self.landed = False
		self.current_frame = 0
		self.frame_counter = 0
		self.color = random.choice(self.colors)