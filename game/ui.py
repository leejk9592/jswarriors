import pygame

class GameUI:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        
        # 폰트 초기화
        pygame.font.init()
        # 한글 지원 폰트 사용 (시스템 기본 폰트에서 한글 지원하는 것 찾기)
        korean_font_names = ['malgun gothic', 'arial unicode ms', 'gulim', 'dotum', 'batang']
        
        self.font_small = None
        self.font_medium = None  
        self.font_large = None
        
        # 한글 폰트 찾기
        for font_name in korean_font_names:
            try:
                self.font_small = pygame.font.SysFont(font_name, 24)
                self.font_medium = pygame.font.SysFont(font_name, 32)
                self.font_large = pygame.font.SysFont(font_name, 48)
                # 한글 테스트
                test_surface = self.font_small.render("테스트", True, (255, 255, 255))
                if test_surface.get_width() > 0:
                    break
            except:
                continue
        
        # 한글 폰트를 찾지 못한 경우 기본 폰트 사용
        if self.font_small is None:
            self.font_small = pygame.font.Font(None, 24)
            self.font_medium = pygame.font.Font(None, 32)
            self.font_large = pygame.font.Font(None, 48)
        
        # UI 색상 테마 (18세기 한국 전통색)
        self.colors = {
            'bg': (40, 40, 40, 180),        # 반투명 배경
            'text': (255, 255, 255),        # 흰색 텍스트
            'health': (220, 20, 20),        # 빨간색 체력
            'stamina': (20, 220, 20),       # 초록색 스태미나
            'border': (139, 119, 101),      # 갈색 테두리
            'gold': (255, 215, 0)           # 금색
        }
        
        # 인벤토리 상태
        self.selected_item_index = 0
        
        # 메뉴 상태
        self.selected_menu_index = 0
        self.selected_options_index = 0
        self.selected_quit_index = 0  # 종료 확인 메뉴 커서
        self.selected_load_index = 0  # 불러오기 메뉴 커서
        
        # 파일 삭제 상태
        self.show_delete_confirmation = False
        self.file_to_delete = None
        self.delete_confirmation_index = 0  # 0: 아니오, 1: 예
    
    def draw(self, screen, game_state, player):
        if game_state == "playing":
            self.draw_hud(screen, player)
        
        # 게임 상태에 따른 추가 UI
        if game_state == "inventory":
            self.draw_inventory_overlay(screen)
    
    def draw_hud(self, screen, player):
        # 체력바
        health_width = 200
        health_height = 20
        health_x = 20
        health_y = 20
        
        # 체력바 배경
        pygame.draw.rect(screen, (60, 60, 60), (health_x, health_y, health_width, health_height))
        
        # 체력바
        current_health_width = int((player.health / player.max_health) * health_width)
        pygame.draw.rect(screen, self.colors['health'], 
                        (health_x, health_y, current_health_width, health_height))
        
        # 체력 텍스트 (바 오른쪽에)
        health_text = f"체력: {player.health}/{player.max_health}"
        text_surface = self.font_small.render(health_text, True, self.colors['text'])
        screen.blit(text_surface, (health_x + health_width + 10, health_y + 2))
        
        # 스태미나바
        stamina_y = health_y + 50
        pygame.draw.rect(screen, (60, 60, 60), (health_x, stamina_y, health_width, health_height))
        
        current_stamina_width = int((player.stamina / player.max_stamina) * health_width)
        pygame.draw.rect(screen, self.colors['stamina'],
                        (health_x, stamina_y, current_stamina_width, health_height))
        
        stamina_text = f"기력: {player.stamina}/{player.max_stamina}"
        text_surface = self.font_small.render(stamina_text, True, self.colors['text'])
        screen.blit(text_surface, (health_x + health_width + 10, stamina_y + 2))
        
        # 레벨과 경험치
        level_text = f"레벨: {player.level}  경험치: {player.experience}"
        text_surface = self.font_small.render(level_text, True, self.colors['text'])
        screen.blit(text_surface, (health_x, stamina_y + 30))
        
        # 은전 (돈)
        gold_text = f"은전: {player.inventory.get('은전', 0)}냥"
        text_surface = self.font_small.render(gold_text, True, self.colors['gold'])
        screen.blit(text_surface, (self.width - 150, 20))
        
        # 조작 안내
        controls = [
            "방향키: 이동",
            "WASD: 스킬",
            "I: 인벤토리",
            "ESC: 종료"
        ]
        
        for i, control in enumerate(controls):
            text_surface = self.font_small.render(control, True, self.colors['text'])
            screen.blit(text_surface, (self.width - 150, self.height - 80 + i * 25))
    
    def draw_inventory_overlay(self, screen):
        # 반투명 배경
        overlay = pygame.Surface((self.width, self.height))
        overlay.fill((0, 0, 0))
        overlay.set_alpha(128)
        screen.blit(overlay, (0, 0))
        
        # 인벤토리 제목
        title_text = "인벤토리"
        title_surface = self.font_large.render(title_text, True, self.colors['text'])
        title_x = (self.width - title_surface.get_width()) // 2
        screen.blit(title_surface, (title_x, 100))
    
    def draw_inventory(self, screen, inventory):
        # 인벤토리 창 배경
        inv_width = 400
        inv_height = 300
        inv_x = (self.width - inv_width) // 2
        inv_y = (self.height - inv_height) // 2
        
        # 배경 그리기
        pygame.draw.rect(screen, (50, 40, 30), (inv_x, inv_y, inv_width, inv_height))
        pygame.draw.rect(screen, self.colors['border'], (inv_x, inv_y, inv_width, inv_height), 3)
        
        # 아이템 목록
        y_offset = inv_y + 50
        for i, (item_name, quantity) in enumerate(inventory.items()):
            # 선택된 아이템 하이라이트
            if i == self.selected_item_index:
                pygame.draw.rect(screen, (100, 80, 60), 
                               (inv_x + 10, y_offset + i * 30 - 2, inv_width - 20, 26))
            
            # 아이템 텍스트
            item_text = f"{item_name}: {quantity}"
            if item_name == "은전":
                item_text += "냥"
            elif item_name in ["검", "한복"]:
                item_text += "개"
            elif item_name == "약초":
                item_text += "단"
                
            text_surface = self.font_medium.render(item_text, True, self.colors['text'])
            screen.blit(text_surface, (inv_x + 20, y_offset + i * 30))
        
        # 인벤토리 조작 안내
        help_text = "방향키: 선택, I: 닫기"
        help_surface = self.font_small.render(help_text, True, self.colors['text'])
        screen.blit(help_surface, (inv_x + 20, inv_y + inv_height - 30))
    
    def draw_quit_confirm(self, screen):
        """종료 확인 다이얼로그"""
        # 반투명 배경
        overlay = pygame.Surface((self.width, self.height))
        overlay.fill((0, 0, 0))
        overlay.set_alpha(180)
        screen.blit(overlay, (0, 0))
        
        # 메뉴 박스 (불러오기 옵션 추가로 높이 증가)
        box_width = 600
        box_height = 480
        box_x = (self.width - box_width) // 2
        box_y = (self.height - box_height) // 2
        
        # 배경 박스
        pygame.draw.rect(screen, (60, 50, 40), (box_x, box_y, box_width, box_height))
        pygame.draw.rect(screen, self.colors['border'], (box_x, box_y, box_width, box_height), 3)
        
        # 제목
        title_text = "메뉴"
        title_surface = self.font_large.render(title_text, True, self.colors['text'])
        title_x = box_x + (box_width - title_surface.get_width()) // 2
        screen.blit(title_surface, (title_x, box_y + 30))
        
        # 옵션들
        options = [
            "저장하고 종료",
            "저장하고 시작화면으로",
            "불러오기",
            "저장하지 않고 시작화면으로",
            "저장하지 않고 종료",
            "취소"
        ]
        
        shortcuts = ["S", "M", "L", "N", "Q", "ESC"]
        
        y_start = box_y + 120
        for i, (option, shortcut) in enumerate(zip(options, shortcuts)):
            # 선택된 항목 하이라이트
            color = self.colors['gold'] if i == self.selected_quit_index else self.colors['text']
            
            if i == self.selected_quit_index:
                # 선택된 항목에 화살표와 배경
                pygame.draw.rect(screen, (80, 70, 60), 
                               (box_x + 30, y_start + i * 55 - 8, box_width - 60, 45))
                option_text = f"▶ {option} ({shortcut})"
            else:
                option_text = f"  {option} ({shortcut})"
                
            option_surface = self.font_medium.render(option_text, True, color)
            option_x = box_x + 50
            screen.blit(option_surface, (option_x, y_start + i * 55))
        
        # 안내 텍스트
        help_text = "↑↓: 커서 이동   Enter: 선택   단축키로 바로 선택"
        help_surface = self.font_small.render(help_text, True, self.colors['gold'])
        help_x = box_x + (box_width - help_surface.get_width()) // 2
        screen.blit(help_surface, (help_x, box_y + box_height - 50))
    
    def draw_main_menu(self, screen):
        """메인 메뉴 화면"""
        # 배경
        screen.fill((20, 30, 40))  # 어두운 배경
        
        # 제목
        title_text = "조선의 검사"
        subtitle_text = "18세기말 한국 RPG"
        
        title_surface = self.font_large.render(title_text, True, self.colors['gold'])
        subtitle_surface = self.font_medium.render(subtitle_text, True, self.colors['text'])
        
        title_x = (self.width - title_surface.get_width()) // 2
        subtitle_x = (self.width - subtitle_surface.get_width()) // 2
        
        screen.blit(title_surface, (title_x, 150))
        screen.blit(subtitle_surface, (subtitle_x, 200))
        
        # 메뉴 옵션들
        menu_options = [
            "게임 시작",
            "불러오기", 
            "옵션 설정",
            "나가기"
        ]
        
        menu_y_start = 300
        for i, option in enumerate(menu_options):
            # 선택된 항목 하이라이트
            color = self.colors['gold'] if i == self.selected_menu_index else self.colors['text']
            if i == self.selected_menu_index:
                # 선택된 항목에 화살표 표시
                arrow = "▶ "
                option_text = arrow + option
            else:
                option_text = "  " + option
                
            option_surface = self.font_large.render(option_text, True, color)
            option_x = (self.width - option_surface.get_width()) // 2
            screen.blit(option_surface, (option_x, menu_y_start + i * 60))
        
        # 조작 안내
        help_text = "↑↓: 선택   Enter: 확인"
        help_surface = self.font_small.render(help_text, True, self.colors['text'])
        help_x = (self.width - help_surface.get_width()) // 2
        screen.blit(help_surface, (help_x, self.height - 50))
    
    def draw_options(self, screen):
        """옵션 설정 화면"""
        # 배경
        screen.fill((20, 30, 40))
        
        # 제목
        title_text = "옵션 설정"
        title_surface = self.font_large.render(title_text, True, self.colors['gold'])
        title_x = (self.width - title_surface.get_width()) // 2
        screen.blit(title_surface, (title_x, 100))
        
        # 옵션들 (나중에 구현)
        options = [
            "사운드 설정 (미구현)",
            "화면 설정 (미구현)",
            "키 설정 (미구현)",
            "뒤로 가기"
        ]
        
        options_y_start = 250
        for i, option in enumerate(options):
            color = self.colors['gold'] if i == self.selected_options_index else self.colors['text']
            if i == self.selected_options_index:
                option_text = "▶ " + option
            else:
                option_text = "  " + option
                
            option_surface = self.font_medium.render(option_text, True, color)
            option_x = (self.width - option_surface.get_width()) // 2
            screen.blit(option_surface, (option_x, options_y_start + i * 50))
        
        # 조작 안내
        help_text = "↑↓: 선택   Enter: 확인   ESC: 뒤로"
        help_surface = self.font_small.render(help_text, True, self.colors['text'])
        help_x = (self.width - help_surface.get_width()) // 2
        screen.blit(help_surface, (help_x, self.height - 50))
    
    def handle_main_menu_event(self, event, game_engine):
        """메인 메뉴 이벤트 처리"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.selected_menu_index = (self.selected_menu_index - 1) % 4
            elif event.key == pygame.K_DOWN:
                self.selected_menu_index = (self.selected_menu_index + 1) % 4
            elif event.key == pygame.K_RETURN:
                if self.selected_menu_index == 0:  # 게임 시작
                    game_engine.game_state = "playing"
                elif self.selected_menu_index == 1:  # 불러오기
                    game_engine.previous_state = "main_menu"  # 이전 상태 저장
                    game_engine.game_state = "load_menu"
                    self.selected_load_index = 0  # 커서 초기화
                elif self.selected_menu_index == 2:  # 옵션 설정
                    game_engine.game_state = "options"
                elif self.selected_menu_index == 3:  # 나가기
                    return "quit"
        return None
    
    def handle_options_event(self, event, game_engine):
        """옵션 메뉴 이벤트 처리"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.selected_options_index = (self.selected_options_index - 1) % 4
            elif event.key == pygame.K_DOWN:
                self.selected_options_index = (self.selected_options_index + 1) % 4
            elif event.key == pygame.K_RETURN:
                if self.selected_options_index == 0:  # 사운드 설정
                    print("사운드 설정 (미구현)")
                elif self.selected_options_index == 1:  # 화면 설정
                    print("화면 설정 (미구현)")
                elif self.selected_options_index == 2:  # 키 설정
                    print("키 설정 (미구현)")
                elif self.selected_options_index == 3:  # 뒤로 가기
                    game_engine.game_state = "main_menu"
            elif event.key == pygame.K_ESCAPE:
                game_engine.game_state = "main_menu"
        return None
    
    def draw_load_menu(self, screen, save_files):
        """불러오기 메뉴 화면"""
        # 배경
        screen.fill((20, 30, 40))
        
        # 제목
        title_text = "저장된 게임 불러오기"
        title_surface = self.font_large.render(title_text, True, self.colors['gold'])
        title_x = (self.width - title_surface.get_width()) // 2
        screen.blit(title_surface, (title_x, 80))
        
        if not save_files:
            # 저장 파일이 없을 때
            no_save_text = "저장된 게임이 없습니다"
            no_save_surface = self.font_medium.render(no_save_text, True, self.colors['text'])
            no_save_x = (self.width - no_save_surface.get_width()) // 2
            screen.blit(no_save_surface, (no_save_x, 250))
            
            back_text = "ESC: 뒤로 가기"
            back_surface = self.font_small.render(back_text, True, self.colors['text'])
            back_x = (self.width - back_surface.get_width()) // 2
            screen.blit(back_surface, (back_x, self.height - 50))
            return
        
        # 저장 파일 목록
        y_start = 150
        max_display = 8  # 최대 8개까지 표시
        
        # 스크롤 처리
        start_index = max(0, self.selected_load_index - max_display + 1)
        if self.selected_load_index < max_display:
            start_index = 0
        
        displayed_files = save_files[start_index:start_index + max_display]
        
        for i, save_file in enumerate(displayed_files):
            actual_index = start_index + i
            is_selected = actual_index == self.selected_load_index
            
            # 선택된 항목 하이라이트
            if is_selected:
                pygame.draw.rect(screen, (60, 50, 40), 
                               (50, y_start + i * 60 - 5, self.width - 100, 55))
                pygame.draw.rect(screen, self.colors['border'], 
                               (50, y_start + i * 60 - 5, self.width - 100, 55), 2)
            
            # 파일 정보 표시
            display_text = f"레벨 {save_file['level']} - {save_file['display_time']}"
            color = self.colors['gold'] if is_selected else self.colors['text']
            
            if is_selected:
                display_text = "▶ " + display_text
            else:
                display_text = "  " + display_text
            
            text_surface = self.font_medium.render(display_text, True, color)
            screen.blit(text_surface, (70, y_start + i * 60))
        
        # 스크롤 인디케이터
        if len(save_files) > max_display:
            scroll_text = f"{self.selected_load_index + 1} / {len(save_files)}"
            scroll_surface = self.font_small.render(scroll_text, True, self.colors['text'])
            screen.blit(scroll_surface, (self.width - 150, 120))
        
        # 조작 안내
        help_text = "↑↓: 선택   Enter: 불러오기   Delete: 삭제   ESC: 뒤로"
        help_surface = self.font_small.render(help_text, True, self.colors['text'])
        help_x = (self.width - help_surface.get_width()) // 2
        screen.blit(help_surface, (help_x, self.height - 50))
        
        # 삭제 확인 다이얼로그
        if self.show_delete_confirmation:
            self.draw_delete_confirmation(screen)
    
    def draw_delete_confirmation(self, screen):
        """파일 삭제 확인 다이얼로그"""
        # 더 어두운 배경
        overlay = pygame.Surface((self.width, self.height))
        overlay.fill((0, 0, 0))
        overlay.set_alpha(200)
        screen.blit(overlay, (0, 0))
        
        # 확인 박스 (좌우 더 확대)
        box_width = 650
        box_height = 250
        box_x = (self.width - box_width) // 2
        box_y = (self.height - box_height) // 2
        
        pygame.draw.rect(screen, (60, 50, 40), (box_x, box_y, box_width, box_height))
        pygame.draw.rect(screen, self.colors['border'], (box_x, box_y, box_width, box_height), 3)
        
        # 제목
        title_text = "파일을 삭제하시겠습니까?"
        title_surface = self.font_large.render(title_text, True, self.colors['text'])
        title_x = box_x + (box_width - title_surface.get_width()) // 2
        screen.blit(title_surface, (title_x, box_y + 30))
        
        # 파일 정보
        if self.file_to_delete:
            file_info = f"레벨 {self.file_to_delete['level']} - {self.file_to_delete['display_time']}"
            file_surface = self.font_medium.render(file_info, True, self.colors['gold'])
            file_x = box_x + (box_width - file_surface.get_width()) // 2
            screen.blit(file_surface, (file_x, box_y + 90))
        
        # 선택 옵션
        options = ["아니오", "예, 삭제합니다"]
        y_start = box_y + 140
        
        # 각 옵션의 위치와 크기 계산
        option_positions = []
        for i, option in enumerate(options):
            option_text = f"▶ {option}"  # 최대 크기로 측정
            text_surface = self.font_medium.render(option_text, True, self.colors['text'])
            text_width = text_surface.get_width()
            text_height = text_surface.get_height()
            
            # 옵션별 x 위치 (더 넓은 박스에서 균등 분배)
            if i == 0:  # "아니오"
                option_x = box_x + 120
            else:  # "예, 삭제합니다"
                option_x = box_x + 380
            
            option_positions.append({
                'x': option_x,
                'width': text_width + 20,  # 여유 공간
                'height': text_height + 10
            })
        
        for i, option in enumerate(options):
            color = self.colors['gold'] if i == self.delete_confirmation_index else self.colors['text']
            pos = option_positions[i]
            
            if i == self.delete_confirmation_index:
                # 선택된 항목 하이라이트 (텍스트에 맞게 조정)
                pygame.draw.rect(screen, (80, 70, 60), 
                               (pos['x'] - 10, y_start - 8, pos['width'], pos['height']))
                option_text = f"▶ {option}"
            else:
                option_text = f"  {option}"
            
            option_surface = self.font_medium.render(option_text, True, color)
            screen.blit(option_surface, (pos['x'], y_start))
        
        # 안내 텍스트
        help_text = "←→: 선택   Enter: 확인   ESC: 취소"
        help_surface = self.font_small.render(help_text, True, self.colors['text'])
        help_x = box_x + (box_width - help_surface.get_width()) // 2
        screen.blit(help_surface, (help_x, box_y + box_height - 40))

    def handle_load_menu_event(self, event, game_engine):
        """불러오기 메뉴 이벤트 처리"""
        if event.type == pygame.KEYDOWN:
            # 삭제 확인 다이얼로그 처리
            if self.show_delete_confirmation:
                if event.key == pygame.K_LEFT:
                    self.delete_confirmation_index = 0
                elif event.key == pygame.K_RIGHT:
                    self.delete_confirmation_index = 1
                elif event.key == pygame.K_RETURN:
                    if self.delete_confirmation_index == 1:  # 예, 삭제
                        import os
                        try:
                            os.remove(self.file_to_delete['path'])
                            print(f"파일이 삭제되었습니다: {self.file_to_delete['display_time']}")
                            # 삭제된 파일 인덱스 조정
                            save_files = game_engine.get_save_files()
                            if self.selected_load_index >= len(save_files) and len(save_files) > 0:
                                self.selected_load_index = len(save_files) - 1
                        except Exception as e:
                            print(f"파일 삭제 실패: {e}")
                    
                    # 확인 다이얼로그 닫기
                    self.show_delete_confirmation = False
                    self.file_to_delete = None
                    self.delete_confirmation_index = 0
                elif event.key == pygame.K_ESCAPE:
                    # 확인 다이얼로그 취소
                    self.show_delete_confirmation = False
                    self.file_to_delete = None
                    self.delete_confirmation_index = 0
                return None
            
            # 일반 불러오기 메뉴 처리
            save_files = game_engine.get_save_files()
            
            if not save_files:
                # 저장 파일이 없으면 ESC만 처리
                if event.key == pygame.K_ESCAPE:
                    # 이전 상태로 돌아가기
                    if game_engine.previous_state == "quit_confirm":
                        game_engine.game_state = "quit_confirm"
                        game_engine.previous_state = None
                    else:
                        game_engine.game_state = "main_menu"
                return None
            
            if event.key == pygame.K_UP:
                self.selected_load_index = (self.selected_load_index - 1) % len(save_files)
            elif event.key == pygame.K_DOWN:
                self.selected_load_index = (self.selected_load_index + 1) % len(save_files)
            elif event.key == pygame.K_RETURN:
                # 선택된 파일 로드
                if 0 <= self.selected_load_index < len(save_files):
                    selected_file = save_files[self.selected_load_index]
                    if game_engine.load_game_from_file(selected_file['path']):
                        game_engine.game_state = "playing"
                        game_engine.previous_state = None  # 이전 상태 리셋
                    else:
                        print("게임 로드에 실패했습니다.")
            elif event.key == pygame.K_DELETE:
                # 선택된 파일 삭제
                if 0 <= self.selected_load_index < len(save_files):
                    selected_file = save_files[self.selected_load_index]
                    self.show_delete_confirmation = True
                    self.file_to_delete = selected_file
                    self.delete_confirmation_index = 0  # 기본값은 "아니오"
            elif event.key == pygame.K_ESCAPE:
                # 이전 상태로 돌아가기
                if game_engine.previous_state == "quit_confirm":
                    game_engine.game_state = "quit_confirm"
                    game_engine.previous_state = None
                else:
                    game_engine.game_state = "main_menu"
        
        return None
    
    def handle_inventory_event(self, event):
        # 인벤토리에서 아이템 선택
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.selected_item_index = max(0, self.selected_item_index - 1)
            elif event.key == pygame.K_DOWN:
                self.selected_item_index = min(3, self.selected_item_index + 1)  # 아이템 수에 따라 조정