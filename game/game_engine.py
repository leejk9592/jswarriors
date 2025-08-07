import pygame
import json
import os
from datetime import datetime
from player import Player
from world_map import WorldMap
from ui import GameUI
from quest_system import QuestSystem

class GameEngine:
    def __init__(self, screen, width, height):
        self.screen = screen
        self.width = width
        self.height = height
        
        # 게임 상태
        self.game_state = "main_menu"  # main_menu, playing, inventory, menu, dialogue, quit_confirm, options, load_menu
        self.previous_state = None  # 이전 상태 기억용
        
        # 게임 시스템들
        self.world_map = WorldMap()  # 새 게임시에는 랜덤 시드로 생성
        self.player = Player(640, 360)  # 화면 중앙에서 시작
        self.ui = GameUI(width, height)
        self.quest_system = QuestSystem()
        
        # 카메라
        self.camera_x = 0
        self.camera_y = 0
        
    def handle_event(self, event):
        if self.game_state == "main_menu":
            return self.ui.handle_main_menu_event(event, self)
            
        elif self.game_state == "options":
            return self.ui.handle_options_event(event, self)
            
        elif self.game_state == "load_menu":
            return self.ui.handle_load_menu_event(event, self)
            
        elif self.game_state == "playing":
            self.player.handle_event(event)
            # ESC 키로 종료 확인 메뉴 열기
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self.game_state = "quit_confirm"
                
        elif self.game_state == "inventory":
            self.ui.handle_inventory_event(event)
            # 인벤토리에서 I키나 ESC키로 닫기
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_i or event.key == pygame.K_ESCAPE:
                    self.game_state = "playing"
                    
        elif self.game_state == "quit_confirm":
            if event.type == pygame.KEYDOWN:
                # 커서 이동
                if event.key == pygame.K_UP:
                    self.ui.selected_quit_index = (self.ui.selected_quit_index - 1) % 6
                elif event.key == pygame.K_DOWN:
                    self.ui.selected_quit_index = (self.ui.selected_quit_index + 1) % 6
                elif event.key == pygame.K_RETURN:
                    # Enter로 현재 선택된 항목 실행
                    if self.ui.selected_quit_index == 0:  # 저장하고 종료
                        self.save_game()
                        return "quit"
                    elif self.ui.selected_quit_index == 1:  # 저장하고 시작화면으로
                        self.save_game()
                        return "main_menu"
                    elif self.ui.selected_quit_index == 2:  # 불러오기
                        self.previous_state = "quit_confirm"  # 이전 상태 저장
                        self.game_state = "load_menu"
                        self.ui.selected_load_index = 0
                    elif self.ui.selected_quit_index == 3:  # 저장하지 않고 시작화면으로
                        return "main_menu"
                    elif self.ui.selected_quit_index == 4:  # 저장하지 않고 종료
                        return "quit"
                    elif self.ui.selected_quit_index == 5:  # 취소
                        self.game_state = "playing"
                # 단축키로 바로 선택 (커서도 이동)
                elif event.key == pygame.K_s:  # Save - 저장 후 종료
                    self.ui.selected_quit_index = 0
                    self.save_game()
                    return "quit"
                elif event.key == pygame.K_m:  # Main menu - 저장하고 시작화면으로
                    self.ui.selected_quit_index = 1
                    self.save_game()
                    return "main_menu"
                elif event.key == pygame.K_l:  # Load - 불러오기
                    self.ui.selected_quit_index = 2
                    self.previous_state = "quit_confirm"  # 이전 상태 저장
                    self.game_state = "load_menu"
                    self.ui.selected_load_index = 0
                elif event.key == pygame.K_n:  # No save - 저장하지 않고 시작화면으로
                    self.ui.selected_quit_index = 3
                    return "main_menu"
                elif event.key == pygame.K_q:  # Quit - 게임 종료
                    self.ui.selected_quit_index = 4
                    return "quit"
                elif event.key == pygame.K_ESCAPE:  # 취소
                    self.ui.selected_quit_index = 5
                    self.game_state = "playing"
        
        # 인벤토리 토글 (playing 상태에서만)
        if event.type == pygame.KEYDOWN and event.key == pygame.K_i:
            if self.game_state == "playing":
                self.game_state = "inventory"
                
        return None
    
    def update(self, dt):
        if self.game_state == "playing":
            self.player.update(dt)
            self.world_map.update(dt)
            self.quest_system.update(dt)
            
            # 카메라가 플레이어를 따라감
            self.camera_x = self.player.x - self.width // 2
            self.camera_y = self.player.y - self.height // 2
    
    def draw(self):
        if self.game_state == "main_menu":
            self.ui.draw_main_menu(self.screen)
        elif self.game_state == "options":
            self.ui.draw_options(self.screen)
        elif self.game_state == "load_menu":
            self.ui.draw_load_menu(self.screen, self.get_save_files())
        else:
            # 게임 플레이 화면
            # 배경색 (18세기 한국의 흙길 느낌)
            self.screen.fill((139, 119, 101))
            
            # 월드 맵 렌더링 (카메라 오프셋 적용)
            self.world_map.draw(self.screen, self.camera_x, self.camera_y)
            
            # 플레이어 렌더링 (카메라 오프셋 적용)
            self.player.draw(self.screen, self.camera_x, self.camera_y)
            
            # UI 렌더링 (항상 화면에 고정)
            self.ui.draw(self.screen, self.game_state, self.player)
            
            if self.game_state == "inventory":
                self.ui.draw_inventory(self.screen, self.player.inventory)
            elif self.game_state == "quit_confirm":
                self.ui.draw_quit_confirm(self.screen)
    
    def save_game(self):
        """게임 상태 저장 (날짜/시간별 파일명)"""
        try:
            # 현재 시간 정보
            now = datetime.now()
            
            # 저장할 데이터 구성
            save_data = {
                "timestamp": now.isoformat(),
                "display_time": now.strftime("%Y-%m-%d %H:%M:%S"),
                "world": {
                    "seed": self.world_map.world_seed
                },
                "player": {
                    "x": self.player.x,
                    "y": self.player.y,
                    "health": self.player.health,
                    "max_health": self.player.max_health,
                    "stamina": self.player.stamina,
                    "max_stamina": self.player.max_stamina,
                    "experience": self.player.experience,
                    "level": self.player.level,
                    "inventory": self.player.inventory,
                    "direction": self.player.direction
                },
                "camera": {
                    "x": self.camera_x,
                    "y": self.camera_y
                }
            }
            
            # 저장 디렉토리 생성
            save_dir = "saves"
            if not os.path.exists(save_dir):
                os.makedirs(save_dir)
            
            # 날짜/시간별 파일명 생성
            filename = f"save_{now.strftime('%Y%m%d_%H%M%S')}.json"
            save_path = os.path.join(save_dir, filename)
            
            with open(save_path, 'w', encoding='utf-8') as f:
                json.dump(save_data, f, ensure_ascii=False, indent=2)
            
            print(f"게임이 저장되었습니다: {save_data['display_time']}")
            return True
            
        except Exception as e:
            print(f"게임 저장 실패: {e}")
            return False
    
    def get_save_files(self):
        """저장 파일 목록 가져오기"""
        try:
            save_dir = "saves"
            if not os.path.exists(save_dir):
                return []
            
            save_files = []
            for filename in os.listdir(save_dir):
                if filename.endswith('.json') and filename.startswith('save_'):
                    file_path = os.path.join(save_dir, filename)
                    try:
                        with open(file_path, 'r', encoding='utf-8') as f:
                            save_data = json.load(f)
                        
                        save_files.append({
                            'filename': filename,
                            'path': file_path,
                            'display_time': save_data.get('display_time', 'Unknown'),
                            'timestamp': save_data.get('timestamp', ''),
                            'level': save_data.get('player', {}).get('level', 1)
                        })
                    except:
                        continue
            
            # 시간 순으로 정렬 (최신 순)
            save_files.sort(key=lambda x: x['timestamp'], reverse=True)
            return save_files
            
        except Exception as e:
            print(f"저장 파일 목록 가져오기 실패: {e}")
            return []
    
    def load_game_from_file(self, file_path):
        """특정 파일에서 게임 상태 로드"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                save_data = json.load(f)
            
            # 월드 상태 복원 (시드를 이용해 새로운 월드맵 생성)
            world_data = save_data.get("world", {})
            world_seed = world_data.get("seed", None)
            self.world_map = WorldMap(world_seed)  # 저장된 시드로 월드맵 재생성
            
            # 플레이어 상태 복원
            player_data = save_data["player"]
            self.player.x = player_data["x"]
            self.player.y = player_data["y"]
            self.player.health = player_data["health"]
            self.player.max_health = player_data["max_health"]
            self.player.stamina = player_data["stamina"]
            self.player.max_stamina = player_data["max_stamina"]
            self.player.experience = player_data["experience"]
            self.player.level = player_data["level"]
            self.player.inventory = player_data["inventory"]
            self.player.direction = player_data["direction"]
            
            # 카메라 상태 복원
            camera_data = save_data["camera"]
            self.camera_x = camera_data["x"]
            self.camera_y = camera_data["y"]
            
            print(f"게임이 로드되었습니다: {save_data.get('display_time', 'Unknown')}")
            return True
            
        except Exception as e:
            print(f"게임 로드 실패: {e}")
            return False