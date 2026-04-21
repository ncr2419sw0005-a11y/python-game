import pygame
import numpy as np
import time

# --- 設定パラメータ (Game Constants) ---
WIDTH, HEIGHT = 900, 700  # 画面サイズ
TILE_SIZE = 10
GRID_W, GRID_H = WIDTH // TILE_SIZE, HEIGHT // TILE_SIZE
FPS = 60
SIMULATION_SPEED = 0.08  # 更新間隔(秒)

# 色定義 (Color Palette)
COLOR_BG = (10, 15, 20)           # 背景: 深淵
COLOR_GRID = (25, 30, 35)         # グリッド
COLOR_LIFE = (0, 255, 150)        # 生命: ネオングリーン
COLOR_DANGER = (255, 50, 80)      # 危険: 過密時の警告色
COLOR_STABLE = (50, 150, 255)     # 安定: クリア条件達成中の色
COLOR_TEXT = (220, 220, 220)

# ゲームバランス定数 (Balance Logic)
TOTAL_PIXELS = GRID_W * GRID_H
TARGET_MIN = 0.15   # 15% (クリア維持ライン下限)
TARGET_MAX = 0.45   # 45% (クリア維持ライン上限)
OVER_LIMIT = 0.80   # 80% (ゲームオーバーライン)
STABILITY_GOAL = 100 # クリアに必要な安定維持世代数

class EcoSparkGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Eco-Spark: Sustainable Ecosystem Simulator")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("arial", 18)
        self.large_font = pygame.font.SysFont("arial", 48, bold=True)
        
        self.reset_game()

    def reset_game(self):
        """ゲームの状態を初期化"""
        self.grid = np.zeros((GRID_H, GRID_W))
        self.running = True
        self.playing = False        # シミュレーション実行中か
        self.game_state = "EDIT"    # EDIT, PLAYing, CLEAR, OVER
        self.stability_counter = 0  # 安定期間カウンター
        self.generation = 0
        self.result_message = ""

    def update_grid(self):
        """セル・オートマトンの計算 (NumPyによる高速化)"""
        # トーラス構造（上下左右がつながっている）での近傍計算
        neighbor_sum = (
            np.roll(self.grid, 1, axis=0) + np.roll(self.grid, -1, axis=0) +
            np.roll(self.grid, 1, axis=1) + np.roll(self.grid, -1, axis=1) +
            np.roll(np.roll(self.grid, 1, axis=0), 1, axis=1) +
            np.roll(np.roll(self.grid, 1, axis=0), -1, axis=1) +
            np.roll(np.roll(self.grid, -1, axis=0), 1, axis=1) +
            np.roll(np.roll(self.grid, -1, axis=0), -1, axis=1)
        )
        
        # ルール適用 (B3/S23)
        # 1. 生存かつ近傍2or3 -> 生存 (それ以外は死滅)
        # 2. 死滅かつ近傍3 -> 誕生
        new_grid = np.zeros_like(self.grid)
        new_grid[(self.grid == 1) & ((neighbor_sum == 2) | (neighbor_sum == 3))] = 1
        new_grid[(self.grid == 0) & (neighbor_sum == 3)] = 1
        
        return new_grid

    def check_game_condition(self):
        """勝利・敗北条件の判定"""
        current_pop = np.sum(self.grid)
        ratio = current_pop / TOTAL_PIXELS

        # 1. ゲームオーバー判定
        if current_pop == 0:
            return "OVER", "EXTINCTION: All life has perished."
        if ratio >= OVER_LIMIT:
            return "OVER", "COLLAPSE: Ecosystem Oversaturated."

        # 2. 安定性チェック (クリア条件)
        if TARGET_MIN <= ratio <= TARGET_MAX:
            self.stability_counter += 1
            if self.stability_counter >= STABILITY_GOAL:
                return "CLEAR", "SUSTAINABILITY ACHIEVED!"
        else:
            # 範囲外に出たらカウンター減少（即リセットではなくペナルティ）
            self.stability_counter = max(0, self.stability_counter - 2)
            
        return "PLAYING", ""

    def draw_hud(self, ratio):
        """Head-Up Display (情報表示)"""
        # ステータスバー背景
        pygame.draw.rect(self.screen, (20, 20, 30), (0, HEIGHT-60, WIDTH, 60))
        
        # 1. 人口比率ゲージ
        bar_width = 300
        bar_height = 20
        bar_x = 20
        bar_y = HEIGHT - 40
        
        # 枠
        pygame.draw.rect(self.screen, (100, 100, 100), (bar_x, bar_y, bar_width, bar_height), 1)
        
        # 現在値バー
        fill_width = int(min(ratio, 1.0) * bar_width)
        color = COLOR_LIFE
        if ratio > TARGET_MAX: color = (255, 200, 50) # 警告
        if ratio > OVER_LIMIT: color = COLOR_DANGER # 危険
        pygame.draw.rect(self.screen, color, (bar_x, bar_y, fill_width, bar_height))
        
        # 目標範囲マーカー (緑のライン)
        target_x1 = bar_x + int(TARGET_MIN * bar_width)
        target_w = int((TARGET_MAX - TARGET_MIN) * bar_width)
        pygame.draw.rect(self.screen, (0, 255, 0), (target_x1, bar_y + bar_height + 2, target_w, 2))
        
        # テキスト
        stats = f"Pop: {ratio:.1%} | Gen: {self.generation}"
        self.screen.blit(self.font.render(stats, True, COLOR_TEXT), (bar_x, bar_y - 20))

        # 2. 安定化進行度 (クリアへのゲージ)
        stable_pct = self.stability_counter / STABILITY_GOAL
        s_bar_x = WIDTH - 320
        pygame.draw.rect(self.screen, (100, 100, 100), (s_bar_x, bar_y, bar_width, bar_height), 1)
        pygame.draw.rect(self.screen, COLOR_STABLE, (s_bar_x, bar_y, int(stable_pct * bar_width), bar_height))
        
        s_text = f"Stability Goal: {int(stable_pct*100)}%"
        self.screen.blit(self.font.render(s_text, True, COLOR_TEXT), (s_bar_x, bar_y - 20))

        # 3. 操作ガイド
        if self.game_state == "EDIT":
            msg = "PAUSED: Click to Draw Life | SPACE to Start | R to Random"
        elif self.game_state in ["OVER", "CLEAR"]:
            msg = "Press 'C' to Restart"
        else:
            msg = "Running..."
        
        center_x = WIDTH // 2 - self.font.size(msg)[0] // 2
        self.screen.blit(self.font.render(msg, True, (150, 150, 150)), (center_x, HEIGHT - 30))

    def run(self):
        while self.running:
            self.screen.fill(COLOR_BG)
            
            # --- 入力処理 ---
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                
                # キー操作
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        if self.game_state == "EDIT":
                            self.playing = not self.playing
                    if event.key == pygame.K_c:
                        self.reset_game()
                    if event.key == pygame.K_r and self.game_state == "EDIT":
                        self.grid = np.random.choice([0, 1], size=(GRID_H, GRID_W), p=[0.85, 0.15])

            # マウス操作 (編集中のみ)
            if pygame.mouse.get_pressed()[0] and self.game_state == "EDIT":
                pos = pygame.mouse.get_pos()
                if pos[1] < HEIGHT - 60: # UIエリア外
                    c, r = pos[0] // TILE_SIZE, pos[1] // TILE_SIZE
                    self.grid[r, c] = 1

            # --- ゲームロジック ---
            if self.playing and self.game_state == "EDIT":
                self.grid = self.update_grid()
                self.generation += 1
                
                # 状態判定
                state, msg = self.check_game_condition()
                if state != "PLAYING":
                    self.game_state = state
                    self.result_message = msg
                    self.playing = False # シミュレーション停止

                time.sleep(SIMULATION_SPEED)

            # --- 描画処理 ---
            # グリッド描画 (生存セルのみ)
            rows, cols = np.where(self.grid == 1)
            for r, c in zip(rows, cols):
                color = COLOR_STABLE if self.stability_counter > 20 else COLOR_LIFE
                if self.game_state == "OVER": color = (100, 100, 100) # 死んだ色
                
                rect = (c * TILE_SIZE, r * TILE_SIZE, TILE_SIZE - 1, TILE_SIZE - 1)
                pygame.draw.rect(self.screen, color, rect)

            # 結果表示オーバーレイ
            if self.game_state in ["CLEAR", "OVER"]:
                overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
                overlay.fill((0, 0, 0, 180))
                self.screen.blit(overlay, (0,0))
                
                res_color = COLOR_STABLE if self.game_state == "CLEAR" else COLOR_DANGER
                text = self.large_font.render(self.result_message, True, res_color)
                text_rect = text.get_rect(center=(WIDTH//2, HEIGHT//2))
                self.screen.blit(text, text_rect)

            # HUD描画
            current_ratio = np.sum(self.grid) / TOTAL_PIXELS
            self.draw_hud(current_ratio)

            pygame.display.flip()
            self.clock.tick(FPS)

        pygame.quit()

if __name__ == "__main__":
    game = EcoSparkGame()
    game.run()