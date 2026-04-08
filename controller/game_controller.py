
import math

import pygame

from model.game_model import GameModel

from view.game_view import GameView, hole_center, HOLE_RADIUS, WINDOW_WIDTH, WINDOW_HEIGHT


class GameController:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH,WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.model = GameModel()
        self.view = GameView(self.screen)
    
    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    self._handle_click(event.pos)
            self.view.draw(self.model)
            self.clock.tick(60)
    
    def _handle_click(self, pos):
        hole_index = self._hole_at(pos)
        if hole_index is not None:
            self.model.toggle_hole(hole_index)
    
    def _hole_at(self, pos):
        for hole in self.model.holes:
            cx, cy = hole_center(hole.hole_number)
            distance = math.sqrt((pos[0] - cx) ** 2 + (pos[1] - cy) ** 2)
            if distance <= HOLE_RADIUS:
                return hole.hole_number
        return None