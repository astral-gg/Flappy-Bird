import pygame as pg

class Button():
	
	def __init__(self, image_path, pos, base_path, resize=False,scale=None):
		self.image = pg.image.load(image_path).convert_alpha()
		if resize:
			w, h = self.image.get_size()
			w, h = int(w*scale), int(h*scale)
			self.image = pg.transform.scale(self.image, (w,h))
		else:
			self.image = pg.transform.scale2x(self.image)
		self.x, self.y = pos
		self.rect = self.image.get_rect(center=(self.x, self.y))
		
		# Sound
		self.click_sound = pg.mixer.Sound(f"{base_path}/assets/audio/swoosh.ogg")
		self.click_sound.set_volume(0.4)
	
	def draw(self, screen):
		screen.blit(self.image, self.rect)