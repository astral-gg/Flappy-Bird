import pygame as pg

class Scrolling_layer():
	
	def __init__(self, file_path, pos, W,H, dx=120):
		self.W, self.H = W, H
		self.image = pg.image.load(file_path).convert()
		self.constant_pos = pos
		self.pos = pos
		self.x, self.y = self.pos
		self.rect = self.image.get_rect(topleft=self.pos)
		
		self.imageB = self.image.copy()
		self.rectB = self.imageB.get_rect()
		self.rectB.topleft = (W,H - self.image.get_height())
		
		self.dx = dx
		self.w, self.h = self.image.get_size()
	
	def draw(self, screen):
		screen.blit(self.image, self.rect)
		screen.blit(self.imageB, self.rectB)
	
	def update(self, dt):
		self.x -= self.dx * dt
		
		if self.x <= -self.w:
			self.x += self.W
		
		self.rect.x = round(self.x)
		self.rectB.x = self.rect.x + self.w