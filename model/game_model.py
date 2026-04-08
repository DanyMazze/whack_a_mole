class Hole:
    def __init__(self, hole_number):
        self.hole_number = hole_number
        self.is_active = False
    
    def toggle(self):
        self.is_active = not self.is_active

class GameModel:
    NUM_HOLES = 9
    def __init__(self):
        self.holes = [Hole(i) for i in range(self.NUM_HOLES)]

    def toggle_hole(self, hole_number):
        if 0 <= hole_number < self.NUM_HOLES:
            self.holes[hole_number].toggle()