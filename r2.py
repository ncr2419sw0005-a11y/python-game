import pygame
import math
import random
import os

# --- 設定 ---
WIDTH, HEIGHT = 800, 600
FPS = 60
CENTER = (WIDTH // 2, HEIGHT // 2)
RADIUS = 200
TIME_LIMIT = 30.0

# 色定義 (ネオンカラー化)
COLORS = {
    "WOOD": (50, 255, 100),
    "FIRE": (255, 80, 80),
    "EARTH": (255, 220, 50),
    "METAL": (220, 220, 255),
    "WATER": (80, 150, 255)
}
ELEMENTS = ["WOOD", "FIRE", "EARTH", "METAL", "WATER"]

CYCLE_CREATE = {"WOOD": "FIRE", "FIRE": "EARTH", "EARTH": "METAL", "METAL": "WATER", "WATER": "WOOD"}
CYCLE_CONTROL = {"WOOD": "EARTH", "EARTH": "WATER", "WATER": "FIRE", "FIRE": "METAL", "METAL": "WOOD"}

# --- クラス定義 ---

class Particle:
    """爆発エフェクト用"""
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.vx = random.uniform(-5, 5)
        self.vy = random.uniform(-5, 5)
        self.life = random.randint(20, 40)
        self.size = random.randint(3, 8)

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.life -= 1
        self.size = max(0, self.size - 0.1)

    def draw(self, screen):
        if self.life > 0:
            s = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
            pygame.draw.circle(s, (*self.color, min(255, self.life * 10)), (self.size, self.size), self.size)
            screen.blit(s, (self.x - self.size, self.y - self.size))

class Orb:
    def __init__(self, element, angle):
        self.element = element
        self.angle = angle
        self.radius = 40
        self.color = COLORS[element]
        self.pulse = 0

    def update(self, speed):
        self.angle += speed
        if self.angle >= 360: self.angle -= 360
        self.pulse = (self.pulse + 0.1) % (math.pi * 2)

    def draw(self, screen):
        rad = math.radians(self.angle)
        x = CENTER[0] + math.cos(rad) * RADIUS
        y = CENTER[1] + math.sin(rad) * RADIUS
        
        # 脈動エフェクト
        pulse_size = math.sin(self.pulse) * 5
        
        # 光彩
        s = pygame.Surface((100, 100), pygame.SRCALPHA)
        pygame.draw.circle(s, (*self.color, 50), (50, 50), self.radius + 10 + pulse_size)
        screen.blit(s, (x - 50, y - 50))

        # 本体
        pygame.draw.circle(screen, self.color, (int(x), int(y)), self.radius)
        
        # 文字
        font = pygame.font.SysFont("arial", 28, bold=True)
        text = font.render(self.element[0], True, (0, 0, 0))
        tr = text.get_rect(center=(int(x), int(y)))
        screen.blit(text, tr)
        return x, y

class PentagramRushV2:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Pentagram-Rush V2: JUICE EDITION")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("arial", 32)
        self.big_font = pygame.font.SysFont("arial", 60, bold=True)
        
        self.orbs = [Orb(e, i * (360 / 5)) for i, e in enumerate(ELEMENTS)]
        self.particles = []
        self.shake = 0
        
        self.reset_game()
        self.state = "MENU"

    def reset_game(self):
        self.score = 0
        self.time_left = TIME_LIMIT
        self.combo = 0
        self.rotation_speed = 0.5
        self.target_element = random.choice(ELEMENTS)
        self.mode = random.choice(["CREATE", "CONTROL"])
        self.shake = 0
        self.fever = 0 # 0 to 100

    def get_correct_answer(self):
        if self.mode == "CREATE":
            for parent, child in CYCLE_CREATE.items():
                if child == self.target_element: return parent
        else:
            for winner, loser in CYCLE_CONTROL.items():
                if loser == self.target_element: return winner
        return None

    def create_explosion(self, x, y, color):
        for _ in range(15):
            self.particles.append(Particle(x, y, color))

    def run(self):
        while True:
            # 画面シェイク処理 (描画オフセット)
            shake_x = random.randint(-self.shake, self.shake) if self.shake > 0 else 0
            shake_y = random.randint(-self.shake, self.shake) if self.shake > 0 else 0
            if self.shake > 0: self.shake -= 1

            self.screen.fill((10, 10, 15)) # 背景色

            # --- 入力処理 ---
            clicked = False
            mx, my = pygame.mouse.get_pos()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); return
                if event.type == pygame.MOUSEBUTTONDOWN:
                    clicked = True
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        if self.state == "MENU" or self.state == "RESULT":
                            self.reset_game()
                            self.state = "PLAY"

            # --- ゲームロジック ---
            if self.state == "PLAY":
                self.time_left -= 1 / FPS
                if self.time_left <= 0:
                    self.state = "RESULT"

                # フィーバー演出 (画面全体が少し明るくなる)
                is_fever = self.combo >= 10
                if is_fever:
                    self.rotation_speed = 2.0 # 一定の高速回転
                    pygame.draw.rect(self.screen, (20, 0, 0), (0,0,WIDTH,HEIGHT), 1)

                hit = False
                if clicked:
                    for orb in self.orbs:
                        rad = math.radians(orb.angle)
                        ox = CENTER[0] + math.cos(rad) * RADIUS
                        oy = CENTER[1] + math.sin(rad) * RADIUS
                        dist = math.hypot(mx - (ox+shake_x), my - (oy+shake_y))

                        if dist < orb.radius + 10:
                            hit = True
                            correct = self.get_correct_answer()
                            if orb.element == correct:
                                # 正解演出
                                self.combo += 1
                                self.shake = 10 # 画面を揺らす
                                self.create_explosion(ox, oy, orb.color) # 爆発
                                
                                pts = 100 * (2 if is_fever else 1) + (self.combo * 10)
                                self.score += pts
                                
                                if not is_fever:
                                    self.rotation_speed = min(4.0, self.rotation_speed + 0.2)
                                
                                self.target_element = random.choice(ELEMENTS)
                                self.mode = random.choice(["CREATE", "CONTROL"])
                            else:
                                # 失敗演出
                                self.combo = 0
                                self.shake = 20 # 激しく揺らす
                                self.rotation_speed = 0.5
                                self.score = max(0, self.score - 100)
                
                # 時間外クリック判定 (空振り)
                if clicked and not hit:
                     self.score -= 10

            # --- 描画処理 (シェイク適用) ---
            surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            
            # 1. リンク線
            orb_points = []
            for orb in self.orbs:
                orb.update(self.rotation_speed if self.state == "PLAY" else 0.2)
                rad = math.radians(orb.angle)
                ox = CENTER[0] + math.cos(rad) * RADIUS
                oy = CENTER[1] + math.sin(rad) * RADIUS
                orb_points.append((ox, oy))
            if len(orb_points) > 2:
                pygame.draw.lines(surf, (50, 50, 80), True, orb_points, 3)

            # 2. オーブとターゲット
            for i, orb in enumerate(self.orbs):
                # オーブ描画は直接screenへ (シェイク座標加算)
                ox = orb_points[i][0] + shake_x
                oy = orb_points[i][1] + shake_y
                
                # 光るエフェクト
                pygame.draw.circle(self.screen, (*orb.color, 100), (int(ox), int(oy)), orb.radius + 5)
                pygame.draw.circle(self.screen, orb.color, (int(ox), int(oy)), orb.radius)
                text = self.font.render(orb.element[0], True, (0,0,0))
                self.screen.blit(text, (ox - 10, oy - 15))

            # 中央ターゲット
            cx, cy = CENTER[0] + shake_x, CENTER[1] + shake_y
            pygame.draw.circle(self.screen, (20, 20, 30), (cx, cy), 90)
            if self.state == "PLAY":
                col = COLORS[self.target_element]
                pygame.draw.circle(self.screen, col, (cx, cy), 80, 5)
                
                mode_str = "GROW IT!" if self.mode == "CREATE" else "KILL IT!"
                mode_col = (100, 255, 100) if self.mode == "CREATE" else (255, 100, 100)
                
                t_surf = self.big_font.render(self.target_element[0], True, col)
                m_surf = self.font.render(mode_str, True, mode_col)
                self.screen.blit(t_surf, t_surf.get_rect(center=(cx, cy - 10)))
                self.screen.blit(m_surf, m_surf.get_rect(center=(cx, cy + 40)))

            # 3. パーティクル更新・描画
            for p in self.particles[:]:
                p.update()
                if p.life <= 0: self.particles.remove(p)
                else:
                    pygame.draw.circle(self.screen, p.color, (int(p.x + shake_x), int(p.y + shake_y)), int(p.size))

            # 4. UI (Score, Time, Combo)
            if self.state == "PLAY":
                # Time Bar
                bar_w = (self.time_left / TIME_LIMIT) * WIDTH
                col = (0, 255, 100) if self.time_left > 10 else (255, 50, 50)
                pygame.draw.rect(self.screen, col, (0, 0, bar_w, 20))
                
                # Text
                sc_surf = self.font.render(f"SCORE: {int(self.score)}", True, (255, 255, 255))
                cb_surf = self.big_font.render(f"{self.combo} COMBO", True, (255, 255, 0) if self.combo > 5 else (100, 100, 100))
                self.screen.blit(sc_surf, (20, 40))
                if self.combo > 1:
                    self.screen.blit(cb_surf, (20, 80))

            elif self.state == "MENU":
                t = self.big_font.render("PENTAGRAM RUSH", True, (255, 255, 255))
                s = self.font.render("Press SPACE to START", True, (200, 200, 200))
                self.screen.blit(t, t.get_rect(center=(WIDTH//2, HEIGHT//2 - 50)))
                self.screen.blit(s, s.get_rect(center=(WIDTH//2, HEIGHT//2 + 50)))
            
            elif self.state == "RESULT":
                t = self.big_font.render("TIME UP!", True, (255, 50, 50))
                sc = self.big_font.render(f"Final Score: {int(self.score)}", True, (255, 255, 255))
                r = self.font.render("Press SPACE to Retry", True, (200, 200, 200))
                self.screen.blit(t, t.get_rect(center=(WIDTH//2, HEIGHT//2 - 80)))
                self.screen.blit(sc, sc.get_rect(center=(WIDTH//2, HEIGHT//2)))
                self.screen.blit(r, r.get_rect(center=(WIDTH//2, HEIGHT//2 + 80)))

            pygame.display.flip()
            self.clock.tick(FPS)

if __name__ == "__main__":
    PentagramRushV2().run()