class Tween():
	
	def __init__(self, start_val, end_val, duration, func):
		self.start_val = start_val
		self.end_val = end_val
		self.duration = duration
		self.progess = 0
		self.eased_progess = 0
		self.ease_function = func
		
		self.value = start_val
		self.elapsed = 0
		
		self.finished = True
	
	def update(self, dt):
		if not self.finished:
			self.elapsed += dt
			self.progess = min(self.elapsed / self.duration, 1)
			self.eased_progess = self.ease_function(self.progess)
			
			self.value = self.start_val + (self.end_val - self.start_val) * self.eased_progess
			
			if self.eased_progess >= 1:
				self.value = self.end_val
				self.finished = True
	
	def reset(self):
		self.elapsed = 0
		self.value = self.start_val
		self.finished = False
		
def linear(progress):
	return progress
	
def ease_in(progress):
	return progress**2

def ease_out(progress):
	return 1 - (1 - progress)**2