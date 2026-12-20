import pygame
import random
import math
import os

# --- 基础设置 ---
WIDTH, HEIGHT = 900, 1000
UI_HEIGHT = 220
PLAY_HEIGHT = HEIGHT - UI_HEIGHT
GRID_SIZE = 2
COLS = WIDTH // GRID_SIZE
ROWS = PLAY_HEIGHT // GRID_SIZE

# 颜色（8 种）
BLACK = (10, 10, 10)
WHITE = (255, 255, 255)
GRAY = (40, 40, 40)
COLORS = [
    (50, 130, 255),   # 0 BFS 蓝
    (0, 200, 100),    # 1 DFS 绿
    (230, 60, 60),    # 2 随机 红
    (230, 220, 40),   # 3 贪心 黄
    (160, 80, 220),   # 4 双向BFS 紫
    (255, 140, 0),    # 5 A* 橙
    (255, 105, 180),  # 6 Prim 粉
    (0, 255, 255)     # 7 边界追踪 青
]

# 算法信息
ALGO_NAMES = [
    "广度优先 BFS", "深度优先 DFS", "随机算法", "贪心算法",
    "双向BFS", "A* 搜索", "Prim生成树", "边界追踪"
]
ALGO_DESCS = [
    "均匀平稳地推进", "疯狂突刺延伸", "随缘随机生长", "朝中心狂飙",
    "两端夹击包围", "狂轰乱炸中心", "树杈式蔓延", "撕裂敌方边界"
]

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("算法大战：全面领土控制 (8算法)")
clock = pygame.time.Clock()

# ==================== 中文字体加载 ====================
def get_chinese_font(size, bold=False):
    """寻找系统中可用的中文字体"""
    # Windows 常见字体
    font_paths = [
        "C:/Windows/Fonts/msyh.ttc",          # 微软雅黑
        "C:/Windows/Fonts/simhei.ttf",        # 黑体
        "C:/Windows/Fonts/simsun.ttc",        # 宋体
        "/System/Library/Fonts/PingFang.ttc", # Mac 苹方
        "/System/Library/Fonts/STHeiti Light.ttc", # Mac 黑体
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", # Linux 思源黑体
        "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc"          # Linux 文泉驿微米黑
    ]
    
    # 遍历查找存在的字体文件
    for path in font_paths:
        if os.path.exists(path):
            try:
                f = pygame.font.Font(path, size)
                if bold:
                    f.set_bold(True)
                return f
            except:
                continue
    
    # 兜底方案：如果找不到任何中文字体，使用默认字体（仍会显示方框，但不报错）
    f = pygame.font.Font(None, size)
    if bold:
        f.set_bold(True)
    return f

# 字体实例化（解决方框问题）
font_big = get_chinese_font(48, bold=True)
font_mid = get_chinese_font(24, bold=True)
font_small = get_chinese_font(16)
font_tiny = get_chinese_font(14)

# ==================== 数据结构 ====================
grid = [[-1 for _ in range(COLS)] for _ in range(ROWS)]
data_structs = {i: [] for i in range(8)}
special_data = {i: [] for i in range(8)}  # 双向BFS专用

STATE = 0 # 0:选人数, 1:选算法, 2:战斗
selected_count = 0
selected_algos = []

# ==================== 初始化与重置 ====================
def reset_game():
    global grid, data_structs, special_data
    grid = [[-1 for _ in range(COLS)] for _ in range(ROWS)]
    data_structs = {i: [] for i in range(8)}
    special_data = {i: [] for i in range(8)}

def is_in_circle(x, y):
    cx, cy = WIDTH // 2, PLAY_HEIGHT // 2
    return (x - cx) ** 2 + (y - cy) ** 2 < (PLAY_HEIGHT // 2 - 20) ** 2

def add_seed(x, y, algo_id):
    if 0 <= x < COLS and 0 <= y < ROWS and grid[y][x] == -1 and is_in_circle(x, y):
        grid[y][x] = algo_id
        data_structs[algo_id].append((x, y))
        if algo_id == 4:
            special_data[4].append((x, y))

def spawn_initial_seeds():
    cx, cy = COLS // 2, ROWS // 2
    positions = [(cx - 40, cy), (cx + 40, cy), (cx, cy - 40), (cx, cy + 40),
                 (cx - 80, cy), (cx + 80, cy), (cx, cy - 80), (cx, cy + 80)]
    for i, algo_id in enumerate(selected_algos):
        if i < len(positions):
            add_seed(positions[i][0], positions[i][1], algo_id)
            if algo_id == 4 and len(data_structs[4]) > 0:
                # 双向BFS的反向种子
                x, y = data_structs[4][0]
                rx, ry = COLS - 1 - x, ROWS - 1 - y
                if is_in_circle(rx, ry) and grid[ry][rx] == -1:
                    special_data[4].append((rx, ry))
                    grid[ry][rx] = 4

# ==================== 通用扩张函数 ====================
def generic_expand(x, y, algo_id, dx, dy):
    nx, ny = x + dx, y + dy
    if 0 <= nx < COLS and 0 <= ny < ROWS and grid[ny][nx] == -1 and is_in_circle(nx, ny):
        grid[ny][nx] = algo_id
        data_structs[algo_id].append((nx, ny))
        return True
    return False

# ==================== 8 种算法实现 ====================
def step_bfs(algo_id):
    if data_structs[algo_id]:
        x, y = data_structs[algo_id].pop(0)
        for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            generic_expand(x, y, algo_id, dx, dy)

def step_dfs(algo_id):
    if data_structs[algo_id]:
        x, y = data_structs[algo_id].pop()
        for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            if generic_expand(x, y, algo_id, dx, dy):
                break

def step_random(algo_id):
    if data_structs[algo_id]:
        idx = random.randint(0, len(data_structs[algo_id]) - 1)
        x, y = data_structs[algo_id][idx]
        for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            if generic_expand(x, y, algo_id, dx, dy):
                break

def step_greedy(algo_id):
    if data_structs[algo_id]:
        cx, cy = COLS // 2, ROWS // 2
        best_idx, best_dist = 0, float('inf')
        for idx in range(max(0, len(data_structs[algo_id])-50), len(data_structs[algo_id])):
            x, y = data_structs[algo_id][idx]
            dist = (x - cx)**2 + (y - cy)**2
            if dist < best_dist:
                best_dist = dist
                best_idx = idx
        x, y = data_structs[algo_id].pop(best_idx)
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        random.shuffle(directions)
        for dx, dy in directions:
            nx, ny = x+dx, y+dy
            if 0 <= nx < COLS and 0 <= ny < ROWS and grid[ny][nx] == -1 and is_in_circle(nx, ny):
                grid[ny][nx] = algo_id
                data_structs[algo_id].append((nx, ny))
                break

def step_bidirectional_bfs(algo_id):
    """双向BFS：两个头同时扩张"""
    if data_structs[algo_id]:
        x, y = data_structs[algo_id].pop(0)
        for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            if generic_expand(x, y, algo_id, dx, dy):
                break
    if special_data[algo_id]:
        x, y = special_data[algo_id].pop(0)
        for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            nx, ny = x+dx, y+dy
            if 0 <= nx < COLS and 0 <= ny < ROWS and grid[ny][nx] == -1 and is_in_circle(nx, ny):
                grid[ny][nx] = algo_id
                special_data[algo_id].append((nx, ny))

def step_astar(algo_id):
    """A*：朝中心直线进攻"""
    if data_structs[algo_id]:
        cx, cy = COLS // 2, ROWS // 2
        best_idx, best_dist = 0, float('inf')
        for idx in range(max(0, len(data_structs[algo_id])-30), len(data_structs[algo_id])):
            x, y = data_structs[algo_id][idx]
            dist = (x - cx)**2 + (y - cy)**2
            if dist < best_dist:
                best_dist = dist
                best_idx = idx
        x, y = data_structs[algo_id].pop(best_idx)
        # 优先向中心方向扩张
        dx = 1 if x < cx else -1 if x > cx else 0
        dy = 1 if y < cy else -1 if y > cy else 0
        if dx != 0 and generic_expand(x, y, algo_id, dx, 0):
            pass
        elif dy != 0 and generic_expand(x, y, algo_id, 0, dy):
            pass
        else:
            for ddx, ddy in [(1,0),(-1,0),(0,1),(0,-1)]:
                if generic_expand(x, y, algo_id, ddx, ddy):
                    break

def step_prim(algo_id):
    """Prim：随机挑选一个点，连接最近邻居（偏向密度低）"""
    if data_structs[algo_id]:
        idx = random.randint(0, len(data_structs[algo_id]) - 1)
        x, y = data_structs[algo_id][idx]
        best_dir = (1, 0)
        min_neighbors = 4
        for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            nx, ny = x+dx, y+dy
            if 0 <= nx < COLS and 0 <= ny < ROWS and is_in_circle(nx, ny):
                cnt = 0
                for ddx, ddy in [(1,0),(-1,0),(0,1),(0,-1)]:
                    nnx, nny = nx+ddx, ny+ddy
                    if 0 <= nnx < COLS and 0 <= nny < ROWS and grid[nny][nnx] == algo_id:
                        cnt += 1
                if cnt < min_neighbors:
                    min_neighbors = cnt
                    best_dir = (dx, dy)
        generic_expand(x, y, algo_id, best_dir[0], best_dir[1])

def step_boundary(algo_id):
    """边界追踪：找边界最宽的格子扩张"""
    if data_structs[algo_id]:
        best_idx, max_bound = 0, -1
        for idx in range(len(data_structs[algo_id])):
            x, y = data_structs[algo_id][idx]
            boundary_count = 0
            for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
                nx, ny = x+dx, y+dy
                if 0 <= nx < COLS and 0 <= ny < ROWS and grid[ny][nx] == -1:
                    boundary_count += 1
            if boundary_count > max_bound:
                max_bound = boundary_count
                best_idx = idx
        x, y = data_structs[algo_id].pop(best_idx)
        for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            if generic_expand(x, y, algo_id, dx, dy):
                break

# ==================== 步进逻辑 ====================
def step_all():
    for algo_id in selected_algos:
        if algo_id == 0: step_bfs(0)
        elif algo_id == 1: step_dfs(1)
        elif algo_id == 2: step_random(2)
        elif algo_id == 3: step_greedy(3)
        elif algo_id == 4: step_bidirectional_bfs(4)
        elif algo_id == 5: step_astar(5)
        elif algo_id == 6: step_prim(6)
        elif algo_id == 7: step_boundary(7)

def get_stats():
    counts = [0] * 8
    for row in grid:
        for cell in row:
            if cell != -1:
                counts[cell] += 1
    total = sum(counts)
    pct = [(c / total * 100) if total > 0 else 0 for c in counts]
    return pct

# ==================== UI 绘制 ====================
def draw_circle_area():
    pygame.draw.circle(screen, BLACK, (WIDTH // 2, PLAY_HEIGHT // 2), PLAY_HEIGHT // 2 - 10)

def draw_ui(pct):
    screen.fill(GRAY, (0, PLAY_HEIGHT, WIDTH, UI_HEIGHT))
    bar_y = PLAY_HEIGHT + 15
    for i, algo_id in enumerate(selected_algos):
        # 最多 8 个显示位置，4行2列
        x = 20 + (i % 2) * 450
        y = bar_y + (i // 2) * 50
        name = font_mid.render(ALGO_NAMES[algo_id], True, COLORS[algo_id])
        desc = font_tiny.render(ALGO_DESCS[algo_id], True, (180, 180, 180))
        screen.blit(name, (x, y))
        screen.blit(desc, (x + 130, y + 8))
        pygame.draw.rect(screen, (80, 80, 80), (x + 250, y + 8, 130, 15))
        bar_width = int(130 * (pct[algo_id] / 100))
        pygame.draw.rect(screen, COLORS[algo_id], (x + 250, y + 8, bar_width, 15))
        pct_surf = font_mid.render(f"{pct[algo_id]:.1f}%", True, WHITE)
        screen.blit(pct_surf, (x + 390, y))

# ==================== 菜单界面 ====================
def draw_player_select():
    screen.fill((30, 30, 30))
    title = font_big.render("选择参赛算法数量", True, WHITE)
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 180))
    buttons = [
        {"text": "2人", "rect": pygame.Rect(80, 320, 180, 80)},
        {"text": "3人", "rect": pygame.Rect(280, 320, 180, 80)},
        {"text": "4人", "rect": pygame.Rect(480, 320, 180, 80)},
        {"text": "5-8人", "rect": pygame.Rect(680, 320, 180, 80)}
    ]
    for btn in buttons:
        pygame.draw.rect(screen, (80, 80, 80), btn["rect"], border_radius=10)
        text = font_mid.render(btn["text"], True, WHITE)
        screen.blit(text, (btn["rect"].x + 50, btn["rect"].y + 25))
    return buttons

def draw_algo_select():
    screen.fill((30, 30, 30))
    title = font_big.render(f"选择 {selected_count} 个算法", True, WHITE)
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 80))
    cards = []
    for i in range(8):
        rect = pygame.Rect(40 + (i % 4) * 210, 200 + (i // 4) * 250, 190, 200)
        pygame.draw.rect(screen, COLORS[i], rect, border_radius=10)
        name = font_mid.render(ALGO_NAMES[i].split()[-1], True, BLACK)
        screen.blit(name, (rect.x + 10, rect.y + 15))
        desc = font_small.render(ALGO_DESCS[i], True, BLACK)
        screen.blit(desc, (rect.x + 10, rect.y + 80))
        if i in selected_algos:
            pygame.draw.rect(screen, WHITE, rect, width=4, border_radius=10)
        cards.append({"id": i, "rect": rect})
    return cards

# ==================== 主循环 ====================
def main():
    global STATE, selected_count, selected_algos
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mx, my = pygame.mouse.get_pos()
                if STATE == 0:
                    for i, btn in enumerate(draw_player_select()):
                        if btn["rect"].collidepoint(mx, my):
                            if btn["text"] == "2人":
                                selected_count = 2
                            elif btn["text"] == "3人":
                                selected_count = 3
                            elif btn["text"] == "4人":
                                selected_count = 4
                            else:
                                selected_count = random.choice([5,6,7,8])
                            selected_algos = []
                            if selected_count == 8:
                                selected_algos = list(range(8))
                                reset_game()
                                spawn_initial_seeds()
                                STATE = 2
                            else:
                                STATE = 1
                elif STATE == 1:
                    for card in draw_algo_select():
                        if card["rect"].collidepoint(mx, my):
                            if card["id"] not in selected_algos:
                                selected_algos.append(card["id"])
                            if len(selected_algos) == selected_count:
                                reset_game()
                                spawn_initial_seeds()
                                STATE = 2
                elif STATE == 2:
                    gx, gy = mx // GRID_SIZE, my // GRID_SIZE
                    if grid[gy][gx] == -1:
                        new_algo = random.choice(selected_algos)
                        grid[gy][gx] = new_algo
                        data_structs[new_algo].append((gx, gy))

        if STATE == 0:
            draw_player_select()
        elif STATE == 1:
            draw_algo_select()
        elif STATE == 2:
            screen.fill(BLACK)
            draw_circle_area()
            for y in range(ROWS):
                for x in range(COLS):
                    val = grid[y][x]
                    if val != -1:
                        pygame.draw.rect(screen, COLORS[val], (x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE))
            for _ in range(50):
                step_all()
            pct = get_stats()
            draw_ui(pct)
            if sum(pct) > 99.5:
                winner = max(range(8), key=lambda i: pct[i])
                win_text = font_big.render(f"{ALGO_NAMES[winner]} 获胜！", True, WHITE)
                screen.blit(win_text, (WIDTH // 2 - win_text.get_width() // 2, PLAY_HEIGHT // 2 - 50))
        pygame.display.flip()
        clock.tick(60)
    pygame.quit()

if __name__ == "__main__":
    main()