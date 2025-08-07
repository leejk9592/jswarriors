import pygame
import sys
from game_engine import GameEngine

class KoreanWitcherRPG:
    def __init__(self):
        pygame.init()
        self.WIDTH = 1280
        self.HEIGHT = 720
        self.FPS = 60
        
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("조선의 검사 - 18세기말 한국 RPG")
        self.clock = pygame.time.Clock()
        
        self.game_engine = GameEngine(self.screen, self.WIDTH, self.HEIGHT)
    
    def run(self):
        running = True
        while running:
            dt = self.clock.tick(self.FPS) / 1000.0  # Delta time in seconds
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    
                # 게임 엔진에서 이벤트 처리하고 신호 확인
                result = self.game_engine.handle_event(event)
                if result == "quit":
                    running = False
                elif result == "main_menu":
                    # 시작화면으로 돌아가기 (게임 상태 초기화)
                    self.game_engine.game_state = "main_menu"
            
            self.game_engine.update(dt)
            self.game_engine.draw()
            
            pygame.display.flip()
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = KoreanWitcherRPG()
    game.run()