import pygame as pg
from math import log10
import json

class ScoreSystem():
	
	def __init__(self,base_path,size):
		# player score
		self._player_score = None
		self._n_digits = None
		
		try:
			with open(f"{base_path}/score.json","r") as file:
				data = json.load(file)
				self.highest_score = max(data["score"])
		except FileNotFoundError:
			self.highest_score = 0
			
		# Asset Loading
		self.gw, self.gh = size
		self.base_path = f"{base_path}/assets/sprites/score_board"
		
		# Score Board
		self._score_board = pg.image.load(f"{self.base_path}/score_board.png").convert_alpha()
		self._score_board = pg.transform.scale(self._score_board, (260,128))
		
		# Score board Surface
		self.score_board_surface = pg.Surface(self._score_board.get_size())
		self.score_board_surface.set_colorkey((0,0,0))
		self.score_board_surface.blit(self._score_board, (0,0))
		self.score_board_surface_rect = self.score_board_surface.get_rect(center=(self.gw//2,232))
		
		# Medals
		self.gold_medal = pg.image.load(f"{self.base_path}/gold.png").convert_alpha()
		self.gold_medal = pg.transform.scale2x(self.gold_medal)
		
		self.bronze_medal = pg.image.load(f"{self.base_path}/bronze.png").convert_alpha()
		self.bronze_medal = pg.transform.scale2x(self.bronze_medal)
		
		self.silver_medal = pg.image.load(f"{self.base_path}/silver.png").convert_alpha()
		self.silver_medal = pg.transform.scale2x(self.silver_medal)
		
		self.platinum_medal = pg.image.load(f"{self.base_path}/platinum.png").convert_alpha()
		self.platinum_medal = pg.transform.scale2x(self.platinum_medal)
		
		self.medal_rect = self.gold_medal.get_rect(center=(58,70))
		
		# New Badge
		self.new_badge = pg.image.load(f"{self.base_path}/new.png").convert_alpha()
		self.new_badge_rect = self.new_badge.get_rect(center=(170,30))
		
		# Digits
		self.small_digits = []
		self.digits = []
		image_path = f"{self.base_path}/numbers"
		for n in range(0,10):
			image = pg.image.load(f"{image_path}/{n}.png").convert_alpha()
			width, height = image.get_size()
			width, height = int(width * 1.5), int(height * 1.5)
			image = pg.transform.scale(image, (width, height))
			self.digits.append(image)
		
		for n in range(0,10):
			image = pg.image.load(f"{image_path}/{n}.png").convert_alpha()
			width, height = image.get_size()
			width, height = int(width * 0.5), int(height * 0.5)
			image = pg.transform.scale(image, (width, height))
			self.small_digits.append(image)
		
		self.highest_score_surface, self.highest_score_rect = self.score_surface(self.highest_score, (220,90))
		
		# Live displayed Cached after building
		self.score_display = None
		self.score_display_rect = None
	
	def score_surface(self, score,pos):
		n = 1 if score == 0 else int(log10(abs(score))) + 1
		surface = pg.Surface((self.small_digits[0].get_width()*n,self.small_digits[0].get_height()), pg.SRCALPHA)
		surface = self.convert_score_to_surface(score,surface,for_board=True)
		surface_rect = surface.get_rect(center=pos)
		
		return surface, surface_rect
		
	def convert_score_to_surface(self, score, surface, for_board=False):
		if not for_board:
			nums = [int(n) for n in str(score)]
			for idx in range(len(nums)):
				num_img = self.digits[int(nums[idx])]
				y = self.digits[0].get_height()//2
				
				if nums[idx] != 1:
					x = num_img.get_width()//2 + num_img.get_width() * idx
				else:
				    width = num_img.get_width() + (self.digits[0].get_width() - num_img.get_width())
				    x = width * idx + width//2
				
				num_rect = num_img.get_rect()
				num_rect.center = (x, y)
				
				surface.blit(num_img, num_rect)
			return surface
		
		else:
			nums = [int(n) for n in str(score)]
			for idx in range(len(nums)):
				num_img = self.small_digits[int(nums[idx])]
				y = self.small_digits[0].get_height()//2
				
				if nums[idx] != 1:
					x = num_img.get_width()//2 + num_img.get_width() * idx
				else:
				    width = num_img.get_width() + (self.small_digits[0].get_width() - num_img.get_width())
				    x = width * idx + width//2
				
				num_rect = num_img.get_rect()
				num_rect.center = (x, y)
				
				surface.blit(num_img, num_rect)
			return surface
		
	def make_surface(self, score):
		# Live score display
		n = 1 if score == 0 else int(log10(abs(score))) + 1
		if n != self._n_digits:
			score_display = pg.Surface((self.digits[0].get_width()*n, self.digits[0].get_height()), pg.SRCALPHA)
			score_display.set_colorkey((0,0,0))
			score_display_rect = score_display.get_rect(center=(self.gw//2, score_display.get_height()))
			self._n_digits = n
		else:
			score_display = self.score_display
			score_display.fill("black")
			score_display_rect = self.score_display_rect
		
		score_display = self.convert_score_to_surface(score, score_display)
		
		return score_display, score_display_rect
	
	def show_score(self, player_score, screen):
		if player_score != self._player_score:
			self.score_display, self.score_display_rect = self.make_surface(player_score)
			self._player_score = player_score
		screen.blit(self.score_display, self.score_display_rect)
	
	def regen_highest_score_surfaces(self, new_score):
		self.highest_score = new_score
		self.highest_score_surface, self.highest_score_rect = self.score_surface(new_score, (220,90))
	
	def show_scoreboard(self, screen, score):
		self.score_board_surface.blit(self._score_board, (0,0))
		
		if score > 10:
			self.score_board_surface.blit(self.bronze_medal, self.medal_rect)
		if score > 20:
			self.score_board_surface.blit(self.silver_medal, self.medal_rect)
		if score > 30:
			self.score_board_surface.blit(self.gold_medal, self.medal_rect)
		if score > 40:
			self.score_board_surface.blit(self.platinum_medal, self.medal_rect)
		
		if score > self.highest_score:
			self.score_board_surface.blit(self.new_badge, self.new_badge_rect)
		
		current_score_surface, current_score_rect = self.score_surface(score,(220,50))
		self.score_board_surface.blit(current_score_surface, current_score_rect)
		
		self.score_board_surface.blit(self.highest_score_surface, self.highest_score_rect)
		screen.blit(self.score_board_surface, self.score_board_surface_rect)