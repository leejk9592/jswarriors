class Quest:
    def __init__(self, id, title, description, objectives, rewards):
        self.id = id
        self.title = title
        self.description = description
        self.objectives = objectives  # 목표 리스트
        self.rewards = rewards
        self.completed = False
        self.active = True
        
        # 목표 완료 상태
        self.objective_status = [False] * len(objectives)
    
    def update_objective(self, objective_index):
        if objective_index < len(self.objective_status):
            self.objective_status[objective_index] = True
            
            # 모든 목표 완료 시 퀘스트 완료
            if all(self.objective_status):
                self.completed = True
                self.active = False
    
    def is_completed(self):
        return self.completed

class QuestSystem:
    def __init__(self):
        self.quests = {}
        self.active_quests = []
        self.completed_quests = []
        
        # 18세기말 한국 배경 퀘스트들 초기화
        self.initialize_korean_quests()
    
    def initialize_korean_quests(self):
        # 시작 퀘스트: 마을 탐험
        starter_quest = Quest(
            id="explore_village",
            title="마을 둘러보기",
            description="새로운 마을에 도착했다. 주변을 둘러보며 마을 사람들과 인사해보자.",
            objectives=[
                "한옥 3채 방문하기",
                "마을 사람 5명과 대화하기",
                "개천가에서 물 마시기"
            ],
            rewards={
                "experience": 100,
                "은전": 10,
                "약초": 2
            }
        )
        
        # 검사의 첫 번째 임무
        first_mission = Quest(
            id="first_investigation",
            title="의문스러운 소문",
            description="마을에 이상한 소문이 돌고 있다. 밤마다 들리는 기이한 소리의 정체를 밝혀야 한다.",
            objectives=[
                "마을 어른들과 대화하여 정보 수집",
                "밤에 마을 순찰하기",
                "수상한 흔적 조사하기"
            ],
            rewards={
                "experience": 250,
                "은전": 25,
                "검": 1
            }
        )
        
        # 퀘스트 등록
        self.add_quest(starter_quest)
        self.add_quest(first_mission)
        
        # 시작 퀘스트 활성화
        self.activate_quest("explore_village")
    
    def add_quest(self, quest):
        self.quests[quest.id] = quest
    
    def activate_quest(self, quest_id):
        if quest_id in self.quests:
            quest = self.quests[quest_id]
            if quest not in self.active_quests:
                self.active_quests.append(quest)
                quest.active = True
    
    def complete_quest(self, quest_id):
        if quest_id in self.quests:
            quest = self.quests[quest_id]
            quest.completed = True
            quest.active = False
            
            if quest in self.active_quests:
                self.active_quests.remove(quest)
                self.completed_quests.append(quest)
            
            return quest.rewards
        return {}
    
    def update_quest_objective(self, quest_id, objective_index):
        if quest_id in self.quests:
            quest = self.quests[quest_id]
            quest.update_objective(objective_index)
            
            if quest.is_completed():
                return self.complete_quest(quest_id)
        return {}
    
    def get_active_quests(self):
        return self.active_quests
    
    def get_completed_quests(self):
        return self.completed_quests
    
    def update(self, dt):
        # 퀘스트 시스템 업데이트 (시간 기반 이벤트 등)
        pass
    
    def get_quest_log_text(self):
        """UI에 표시할 퀘스트 로그 텍스트 반환"""
        log_lines = []
        
        for quest in self.active_quests:
            log_lines.append(f"[진행중] {quest.title}")
            for i, objective in enumerate(quest.objectives):
                status = "✓" if quest.objective_status[i] else "○"
                log_lines.append(f"  {status} {objective}")
            log_lines.append("")  # 빈 줄
        
        return log_lines