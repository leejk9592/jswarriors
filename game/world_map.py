import pygame
import random
import math

class WorldChunk:
    def __init__(self, chunk_x, chunk_y, chunk_size=32, world_seed=None):
        self.chunk_x = chunk_x
        self.chunk_y = chunk_y
        self.chunk_size = chunk_size  # 청크당 타일 수
        self.tile_size = 32
        
        # 월드 시드 처리
        if world_seed is None:
            import time
            self.world_seed = int(time.time() * 1000) % 1000000
        else:
            self.world_seed = world_seed
        
        # 지형 타입 정의
        self.GRASS = 0
        self.DIRT_ROAD = 1
        self.TREE = 2
        self.ROCK = 3
        self.HOUSE = 4
        self.RIVER = 5
        
        # 청크 타일 생성
        self.tiles = [[self.GRASS for _ in range(chunk_size)] for _ in range(chunk_size)]
        self.generate_chunk_terrain()
    
    def generate_chunk_terrain(self):
        # 청크별 지형 생성 (월드 좌표 기반)
        world_x = self.chunk_x * self.chunk_size
        world_y = self.chunk_y * self.chunk_size
        
        # 기본 풀밭으로 초기화
        for y in range(self.chunk_size):
            for x in range(self.chunk_size):
                self.tiles[y][x] = self.GRASS
        
        # 도로 생성 (세계 중심을 기준으로)
        self.generate_roads(world_x, world_y)
        
        # 건물, 나무, 바위 배치
        self.place_objects(world_x, world_y)
        
        # 강 생성
        self.place_rivers(world_x, world_y)
    
    def generate_roads(self, world_x, world_y):
        # 도로 생성용 고정 랜덤 생성기
        road_seed = hash((self.world_seed, "roads", self.chunk_x, self.chunk_y)) % 10000
        road_random = random.Random(road_seed)
        
        # 메인 도로들 (세계 좌표 기준)
        for y in range(self.chunk_size):
            for x in range(self.chunk_size):
                global_x = world_x + x
                global_y = world_y + y
                
                # 세로 메인 도로 (x = 0, 100, 200, ... 마다)
                if global_x % 100 == 0:
                    self.tiles[y][x] = self.DIRT_ROAD
                elif abs(global_x % 100) == 1:
                    # 고정된 시드로 결정론적 생성
                    pos_seed = hash((self.world_seed, global_x, global_y)) % 1000
                    if (pos_seed / 1000) < 0.4:
                        self.tiles[y][x] = self.DIRT_ROAD
                
                # 가로 메인 도로 (y = 0, 100, 200, ... 마다)
                if global_y % 100 == 0:
                    self.tiles[y][x] = self.DIRT_ROAD
                elif abs(global_y % 100) == 1:
                    # 고정된 시드로 결정론적 생성
                    pos_seed = hash((self.world_seed, global_x, global_y, "h")) % 1000
                    if (pos_seed / 1000) < 0.4:
                        self.tiles[y][x] = self.DIRT_ROAD
                
                # 작은 마을 길들
                if global_x % 50 == 25 and global_y % 50 < 30:
                    pos_seed = hash((self.world_seed, global_x, global_y, "v_road")) % 1000
                    if (pos_seed / 1000) < 0.6:
                        self.tiles[y][x] = self.DIRT_ROAD
                if global_y % 50 == 25 and global_x % 50 < 30:
                    pos_seed = hash((self.world_seed, global_x, global_y, "h_road")) % 1000
                    if (pos_seed / 1000) < 0.6:
                        self.tiles[y][x] = self.DIRT_ROAD
    
    def place_objects(self, world_x, world_y):
        # 청크별 오브젝트 배치 (월드 시드 + 청크 좌표로 고유 시드 생성)
        chunk_seed = hash((self.world_seed, self.chunk_x, self.chunk_y)) % 10000
        chunk_random = random.Random(chunk_seed)
        
        # 한옥 배치 (도로 교차점 근처)
        for y in range(self.chunk_size):
            for x in range(self.chunk_size):
                global_x = world_x + x
                global_y = world_y + y
                
                # 도로 교차점 근처에 한옥
                if (abs(global_x % 100) < 15 and abs(global_y % 100) < 15 and
                    self.tiles[y][x] == self.GRASS and chunk_random.random() < 0.1):
                    self.tiles[y][x] = self.HOUSE
        
        # 나무 배치 (고정된 시드로)
        tree_count = chunk_random.randint(15, 25)
        for _ in range(tree_count):
            x = chunk_random.randint(0, self.chunk_size - 1)
            y = chunk_random.randint(0, self.chunk_size - 1)
            if self.tiles[y][x] == self.GRASS:
                self.tiles[y][x] = self.TREE
        
        # 바위 배치 (고정된 시드로)
        rock_count = chunk_random.randint(5, 10)
        for _ in range(rock_count):
            x = chunk_random.randint(0, self.chunk_size - 1)
            y = chunk_random.randint(0, self.chunk_size - 1)
            if self.tiles[y][x] == self.GRASS:
                self.tiles[y][x] = self.ROCK
    
    def place_rivers(self, world_x, world_y):
        # 대각선 강 패턴
        for y in range(self.chunk_size):
            for x in range(self.chunk_size):
                global_x = world_x + x
                global_y = world_y + y
                
                # 대각선 강 (200칸마다 반복되는 패턴)
                river_x = (global_x + global_y) % 200
                if 45 <= river_x <= 55:
                    self.tiles[y][x] = self.RIVER

class WorldMap:
    def __init__(self, world_seed=None):
        self.tile_size = 32
        self.chunk_size = 32  # 청크당 타일 수
        self.chunks = {}  # 로드된 청크들
        self.max_loaded_chunks = 9  # 메모리에 유지할 최대 청크 수 (3x3 영역)
        
        # 월드 시드 설정
        if world_seed is None:
            import time
            self.world_seed = int(time.time() * 1000) % 1000000  # 현재 시간 기반 시드
        else:
            self.world_seed = world_seed
        
        # 지형 타입 정의 (호환성을 위해)
        self.GRASS = 0
        self.DIRT_ROAD = 1
        self.TREE = 2
        self.ROCK = 3
        self.HOUSE = 4
        self.RIVER = 5
    
    def get_chunk_coords(self, world_x, world_y):
        """월드 좌표를 청크 좌표로 변환"""
        chunk_x = math.floor(world_x / (self.chunk_size * self.tile_size))
        chunk_y = math.floor(world_y / (self.chunk_size * self.tile_size))
        return chunk_x, chunk_y
    
    def load_chunk(self, chunk_x, chunk_y):
        """청크 로드"""
        chunk_key = (chunk_x, chunk_y)
        if chunk_key not in self.chunks:
            self.chunks[chunk_key] = WorldChunk(chunk_x, chunk_y, self.chunk_size, self.world_seed)
            print(f"청크 로드: ({chunk_x}, {chunk_y})")
        return self.chunks[chunk_key]
    
    def unload_distant_chunks(self, center_chunk_x, center_chunk_y):
        """중심 청크에서 멀리 떨어진 청크들 언로드"""
        chunks_to_remove = []
        
        for (chunk_x, chunk_y) in self.chunks.keys():
            distance = max(abs(chunk_x - center_chunk_x), abs(chunk_y - center_chunk_y))
            if distance > 2:  # 중심에서 2칸 이상 떨어진 청크 제거
                chunks_to_remove.append((chunk_x, chunk_y))
        
        for chunk_key in chunks_to_remove:
            del self.chunks[chunk_key]
            print(f"청크 언로드: {chunk_key}")
    
    def get_tile_at(self, world_x, world_y):
        """월드 좌표에서 타일 타입 가져오기"""
        chunk_x, chunk_y = self.get_chunk_coords(world_x, world_y)
        chunk = self.load_chunk(chunk_x, chunk_y)
        
        # 청크 내 로컬 좌표 계산
        local_x = int((world_x / self.tile_size) % self.chunk_size)
        local_y = int((world_y / self.tile_size) % self.chunk_size)
        
        if 0 <= local_x < self.chunk_size and 0 <= local_y < self.chunk_size:
            return chunk.tiles[local_y][local_x]
        return self.GRASS
    
    def update(self, dt):
        pass
    
    def draw(self, screen, camera_x, camera_y):
        """화면에 보이는 청크들만 렌더링"""
        # 현재 카메라 위치의 청크 계산
        center_chunk_x, center_chunk_y = self.get_chunk_coords(camera_x + screen.get_width()//2, 
                                                               camera_y + screen.get_height()//2)
        
        # 화면에 보이는 청크 범위 계산
        chunk_range = 2  # 중심 청크 주변 2칸까지
        
        # 필요한 청크들 로드
        for dy in range(-chunk_range, chunk_range + 1):
            for dx in range(-chunk_range, chunk_range + 1):
                chunk_x = center_chunk_x + dx
                chunk_y = center_chunk_y + dy
                chunk = self.load_chunk(chunk_x, chunk_y)
                
                # 청크 렌더링
                self.draw_chunk(screen, chunk, camera_x, camera_y)
        
        # 멀리 떨어진 청크들 언로드
        if len(self.chunks) > self.max_loaded_chunks:
            self.unload_distant_chunks(center_chunk_x, center_chunk_y)
    
    def draw_chunk(self, screen, chunk, camera_x, camera_y):
        """개별 청크 렌더링"""
        chunk_world_x = chunk.chunk_x * self.chunk_size * self.tile_size
        chunk_world_y = chunk.chunk_y * self.chunk_size * self.tile_size
        
        # 화면에 보이는 타일 범위 계산
        start_x = max(0, int((camera_x - chunk_world_x) // self.tile_size))
        end_x = min(self.chunk_size, int((camera_x + screen.get_width() - chunk_world_x) // self.tile_size + 1))
        start_y = max(0, int((camera_y - chunk_world_y) // self.tile_size))
        end_y = min(self.chunk_size, int((camera_y + screen.get_height() - chunk_world_y) // self.tile_size + 1))
        
        for y in range(start_y, end_y):
            for x in range(start_x, end_x):
                if 0 <= x < self.chunk_size and 0 <= y < self.chunk_size:
                    tile_type = chunk.tiles[y][x]
                    
                    # 월드 좌표 계산
                    world_x = chunk_world_x + x * self.tile_size
                    world_y = chunk_world_y + y * self.tile_size
                    
                    # 화면 좌표 계산
                    screen_x = world_x - camera_x
                    screen_y = world_y - camera_y
                    
                    # 화면 범위 체크
                    if (-self.tile_size <= screen_x <= screen.get_width() and
                        -self.tile_size <= screen_y <= screen.get_height()):
                        
                        # 타일 그리기
                        color = self.get_tile_color(tile_type)
                        pygame.draw.rect(screen, color, 
                                       (screen_x, screen_y, self.tile_size, self.tile_size))
                        
                        # 특별한 타일들 추가 렌더링
                        if tile_type == self.HOUSE:
                            self.draw_hanok(screen, screen_x, screen_y)
                        elif tile_type == self.TREE:
                            self.draw_tree(screen, screen_x, screen_y)
                        elif tile_type == self.ROCK:
                            self.draw_rock(screen, screen_x, screen_y)
    
    def get_tile_color(self, tile_type):
        colors = {
            self.GRASS: (34, 139, 34),
            self.DIRT_ROAD: (160, 82, 45),
            self.TREE: (34, 139, 34),
            self.ROCK: (128, 128, 128),
            self.HOUSE: (139, 119, 101),
            self.RIVER: (30, 144, 255)
        }
        return colors.get(tile_type, (0, 0, 0))
    
    def draw_hanok(self, screen, x, y):
        roof_points = [(x + 16, y + 5), (x + 5, y + 15), (x + 27, y + 15)]
        pygame.draw.polygon(screen, (139, 69, 19), roof_points)
        pygame.draw.rect(screen, (222, 184, 135), (x + 8, y + 15, 16, 12))
        pygame.draw.rect(screen, (101, 67, 33), (x + 13, y + 20, 6, 7))
    
    def draw_tree(self, screen, x, y):
        pygame.draw.rect(screen, (101, 67, 33), (x + 14, y + 20, 4, 8))
        pygame.draw.circle(screen, (0, 100, 0), (x + 16, y + 16), 8)
    
    def draw_rock(self, screen, x, y):
        pygame.draw.ellipse(screen, (105, 105, 105), (x + 8, y + 16, 16, 12))