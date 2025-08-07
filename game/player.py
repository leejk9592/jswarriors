import pygame

class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 32
        self.height = 32
        self.speed = 200  # pixels per second
        
        # RPG 스탯
        self.health = 100
        self.max_health = 100
        self.stamina = 100
        self.max_stamina = 100
        self.experience = 0
        self.level = 1
        
        # 인벤토리 (간단한 아이템 리스트)
        self.inventory = {
            "은전": 50,
            "검": 1,
            "약초": 3,
            "한복": 1
        }
        
        # 이동 방향
        self.direction = "down"  # up, down, left, right
        self.moving = False
        
        # 키 입력 상태
        self.keys = {
            "up": False,
            "down": False,
            "left": False,
            "right": False
        }
    
    def handle_event(self, event):
        # 이동은 화살표 키로만 제한 (WASD는 스킬용으로 예약)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.keys["up"] = True
            elif event.key == pygame.K_DOWN:
                self.keys["down"] = True
            elif event.key == pygame.K_LEFT:
                self.keys["left"] = True
            elif event.key == pygame.K_RIGHT:
                self.keys["right"] = True
            # WASD 키는 미래 스킬 시스템을 위해 예약됨
            elif event.key == pygame.K_w:
                self.handle_skill_key('W')
            elif event.key == pygame.K_a:
                self.handle_skill_key('A')
            elif event.key == pygame.K_s:
                self.handle_skill_key('S')
            elif event.key == pygame.K_d:
                self.handle_skill_key('D')
                
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_UP:
                self.keys["up"] = False
            elif event.key == pygame.K_DOWN:
                self.keys["down"] = False
            elif event.key == pygame.K_LEFT:
                self.keys["left"] = False
            elif event.key == pygame.K_RIGHT:
                self.keys["right"] = False
    
    def handle_skill_key(self, key):
        # 스킬 키 처리 (미래 구현을 위한 placeholder)
        print(f"스킬 키 {key} 눌림 - 아직 구현되지 않음")
    
    def update(self, dt):
        # 이동 처리
        dx = 0
        dy = 0
        self.moving = False
        
        if self.keys["up"]:
            dy -= self.speed * dt
            self.direction = "up"
            self.moving = True
        if self.keys["down"]:
            dy += self.speed * dt
            self.direction = "down"
            self.moving = True
        if self.keys["left"]:
            dx -= self.speed * dt
            self.direction = "left"
            self.moving = True
        if self.keys["right"]:
            dx += self.speed * dt
            self.direction = "right"
            self.moving = True
        
        # 대각선 이동 시 속도 조정
        if dx != 0 and dy != 0:
            dx *= 0.707  # 1/√2
            dy *= 0.707
        
        # 위치 업데이트
        self.x += dx
        self.y += dy
    
    def draw(self, screen, camera_x, camera_y):
        # 카메라 오프셋 적용한 화면상 위치
        screen_x = self.x - camera_x
        screen_y = self.y - camera_y
        
        # 사람 모양으로 렌더링
        self.draw_human_character(screen, screen_x, screen_y)
    
    def get_player_color(self):
        # 초록 배경에서 잘 보이는 빨간색으로 변경
        return (220, 20, 20)  # 밝은 빨간색
    
    def draw_human_character(self, screen, screen_x, screen_y):
        # 18세기 조선시대 사람 모양으로 그리기
        center_x = screen_x + self.width // 2
        center_y = screen_y + self.height // 2
        
        # 색상 정의 (전통 한복 색상)
        skin_color = (255, 220, 177)  # 살색
        hair_color = (50, 50, 50)     # 검은 머리
        hanbok_top = (150, 50, 50)    # 짙은 빨간색 저고리
        hanbok_bottom = (70, 130, 180) # 청색 치마/바지
        
        # 머리 (원)
        head_radius = 6
        head_y = screen_y + 8
        pygame.draw.circle(screen, skin_color, (center_x, head_y), head_radius)
        
        # 머리카락 (작은 호)
        pygame.draw.arc(screen, hair_color, 
                       (center_x - head_radius, head_y - head_radius, 
                        head_radius * 2, head_radius * 2), 
                       0, 3.14, 2)
        
        # 몸통과 하의 크기 정의
        body_width = 12
        body_height = 10
        body_y = screen_y + 14
        bottom_width = 14
        bottom_height = 8
        bottom_y = body_y + body_height
        
        # 방향에 따른 몸체 및 팔다리 그리기
        arm_color = hanbok_top
        leg_color = hanbok_bottom
        
        if self.direction == "left":
            # 왼쪽을 바라볼 때 - 측면 모습
            # 몸통을 좁게 (측면)
            pygame.draw.rect(screen, hanbok_top, (center_x - 3, body_y, 6, body_height))
            pygame.draw.rect(screen, hanbok_bottom, (center_x - 4, bottom_y, 8, bottom_height))
            
            # 팔 (앞뒤로 배치)
            pygame.draw.rect(screen, arm_color, (center_x - 6, body_y + 2, 3, 6))  # 뒤팔
            pygame.draw.rect(screen, arm_color, (center_x + 1, body_y + 2, 3, 6))  # 앞팔
            
            # 다리 (앞뒤로)
            legs_y = bottom_y + bottom_height
            pygame.draw.rect(screen, leg_color, (center_x - 2, legs_y, 2, 6))  # 뒤다리
            pygame.draw.rect(screen, leg_color, (center_x + 1, legs_y, 2, 6))  # 앞다리
            
        elif self.direction == "right":
            # 오른쪽을 바라볼 때 - 측면 모습
            # 몸통을 좁게 (측면)
            pygame.draw.rect(screen, hanbok_top, (center_x - 3, body_y, 6, body_height))
            pygame.draw.rect(screen, hanbok_bottom, (center_x - 4, bottom_y, 8, bottom_height))
            
            # 팔 (앞뒤로 배치)
            pygame.draw.rect(screen, arm_color, (center_x - 4, body_y + 2, 3, 6))  # 앞팔
            pygame.draw.rect(screen, arm_color, (center_x + 3, body_y + 2, 3, 6))  # 뒤팔
            
            # 다리 (앞뒤로)
            legs_y = bottom_y + bottom_height
            pygame.draw.rect(screen, leg_color, (center_x - 3, legs_y, 2, 6))  # 앞다리
            pygame.draw.rect(screen, leg_color, (center_x, legs_y, 2, 6))  # 뒤다리
            
        elif self.direction == "up":
            # 위를 바라볼 때 - 뒷모습
            # 몸통 정면
            pygame.draw.rect(screen, hanbok_top, (center_x - body_width//2, body_y, body_width, body_height))
            pygame.draw.rect(screen, hanbok_bottom, (center_x - bottom_width//2, bottom_y, bottom_width, bottom_height))
            
            # 팔 (양옆으로)
            pygame.draw.rect(screen, arm_color, (center_x - 8, body_y + 2, 4, 6))  # 왼팔
            pygame.draw.rect(screen, arm_color, (center_x + 4, body_y + 2, 4, 6))  # 오른팔
            
            # 다리 (나란히)
            legs_y = bottom_y + bottom_height
            pygame.draw.rect(screen, leg_color, (center_x - 4, legs_y, 3, 6))  # 왼다리
            pygame.draw.rect(screen, leg_color, (center_x + 1, legs_y, 3, 6))  # 오른다리
            
        else:  # down
            # 아래를 바라볼 때 - 정면
            # 몸통 정면
            pygame.draw.rect(screen, hanbok_top, (center_x - body_width//2, body_y, body_width, body_height))
            pygame.draw.rect(screen, hanbok_bottom, (center_x - bottom_width//2, bottom_y, bottom_width, bottom_height))
            
            # 팔 (양옆으로)
            pygame.draw.rect(screen, arm_color, (center_x - 8, body_y + 2, 4, 6))  # 왼팔
            pygame.draw.rect(screen, arm_color, (center_x + 4, body_y + 2, 4, 6))  # 오른팔
            
            # 다리 (나란히)
            legs_y = bottom_y + bottom_height
            pygame.draw.rect(screen, leg_color, (center_x - 4, legs_y, 3, 6))  # 왼다리
            pygame.draw.rect(screen, leg_color, (center_x + 1, legs_y, 3, 6))  # 오른다리
        
        # 방향 표시를 위한 얼굴 (작은 점으로 눈 표시)
        if self.direction == "up":
            # 위를 바라볼 때 - 눈이 위쪽에
            pygame.draw.circle(screen, (0, 0, 0), (center_x - 2, head_y - 1), 1)  # 왼눈
            pygame.draw.circle(screen, (0, 0, 0), (center_x + 2, head_y - 1), 1)  # 오른눈
        elif self.direction == "down":
            # 아래를 바라볼 때 - 눈이 중앙에
            pygame.draw.circle(screen, (0, 0, 0), (center_x - 2, head_y), 1)     # 왼눈
            pygame.draw.circle(screen, (0, 0, 0), (center_x + 2, head_y), 1)     # 오른눈
        elif self.direction == "left":
            # 왼쪽을 바라볼 때 - 눈이 왼쪽으로
            pygame.draw.circle(screen, (0, 0, 0), (center_x - 3, head_y), 1)     # 보이는 눈
        else:  # right
            # 오른쪽을 바라볼 때 - 눈이 오른쪽으로
            pygame.draw.circle(screen, (0, 0, 0), (center_x + 3, head_y), 1)     # 보이는 눈