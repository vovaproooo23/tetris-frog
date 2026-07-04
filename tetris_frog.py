# -*- coding: utf-8 -*-
import pygame
import random
import math
import sys

# Инициализация Pygame
pygame.init()

# Размеры
BLOCK_SIZE = 30
COLS = 10
ROWS = 20
WINDOW_WIDTH = COLS * BLOCK_SIZE + 200
WINDOW_HEIGHT = ROWS * BLOCK_SIZE

# Цвета
COLORS = {
    'bg': (34, 139, 34),
    'grid': (0, 100, 0),
    'I': (0, 255, 255),
    'O': (255, 255, 0),
    'T': (128, 0, 128),
    'S': (0, 255, 0),
    'Z': (255, 0, 0),
    'J': (0, 0, 255),
    'L': (255, 165, 0),
    'text': (255, 255, 200),
    'frog_body': (60, 180, 60),
    'frog_belly': (100, 220, 100),
    'frog_eye': (255, 255, 255),
    'frog_pupil': (0, 0, 0),
    'frog_leg': (40, 160, 40)
}

# Фигуры Тетриса
SHAPES = {
    'I': [[1, 1, 1, 1]],
    'O': [[1, 1], [1, 1]],
    'T': [[0, 1, 0], [1, 1, 1]],
    'S': [[0, 1, 1], [1, 1, 0]],
    'Z': [[1, 1, 0], [0, 1, 1]],
    'J': [[1, 0, 0], [1, 1, 1]],
    'L': [[0, 0, 1], [1, 1, 1]]
}

class Frog:
    def __init__(self, x, y, size=30):
        self.x = x
        self.y = y
        self.size = size
        self.jump_offset = 0
        self.jump_speed = 0
        self.is_jumping = False
        self.croak_timer = 0
        self.eye_blink = 0
        self.direction = 1
        self.move_timer = random.randint(0, 100)
        
    def jump(self):
        if not self.is_jumping:
            self.is_jumping = True
            self.jump_speed = -8
            self.croak_timer = 20
            
    def update(self, paused=False):
        if paused:
            return
            
        if self.is_jumping:
            self.jump_offset += self.jump_speed
            self.jump_speed += 0.5
            if self.jump_offset >= 0:
                self.jump_offset = 0
                self.is_jumping = False
                self.jump_speed = 0
        
        self.eye_blink = max(0, self.eye_blink - 0.5)
        if random.random() < 0.001:
            self.eye_blink = 5
            
        if self.croak_timer > 0:
            self.croak_timer -= 1
            
        self.move_timer += 1
        if self.move_timer > 100:
            self.direction *= -1
            self.move_timer = 0
        
        self.x += self.direction * 0.3
        
        if self.x < 30:
            self.x = 30
            self.direction = 1
        elif self.x > WINDOW_WIDTH - 30:
            self.x = WINDOW_WIDTH - 30
            self.direction = -1
            
    def draw(self, screen):
        x = self.x
        y = self.y + self.jump_offset
        s = self.size // 2
        
        pygame.draw.ellipse(screen, (20, 80, 20),
                          (x - s + 5, y + s - 5, s * 2 - 10, s // 3))
        
        leg_offset = s // 2
        for offset_x in [-leg_offset, leg_offset]:
            for offset_y in [leg_offset, leg_offset + 5]:
                pygame.draw.ellipse(screen, COLORS['frog_leg'],
                                  (x + offset_x - 5, y + offset_y - 3,
                                   10, 8))
                for i in [-2, 2]:
                    pygame.draw.circle(screen, COLORS['frog_leg'],
                                     (x + offset_x + i, y + offset_y + 5), 3)
        
        pygame.draw.ellipse(screen, COLORS['frog_body'],
                          (x - s, y - s//2, s * 2, s))
        
        pygame.draw.ellipse(screen, COLORS['frog_belly'],
                          (x - s//2, y - s//4, s, s//2))
        
        for offset_x in [-s//2, s//2]:
            pygame.draw.ellipse(screen, COLORS['frog_leg'],
                              (x + offset_x - 4, y + s//4,
                               8, 10))
            for i in [-2, 2]:
                pygame.draw.circle(screen, COLORS['frog_leg'],
                                 (x + offset_x + i, y + s//4 + 8), 2)
        
        eye_size = s // 3
        for offset in [-s//2 + 2, s//2 - 2]:
            pygame.draw.circle(screen, COLORS['frog_body'],
                             (x + offset, y - s//2 + 5), eye_size + 2)
            pygame.draw.circle(screen, COLORS['frog_eye'],
                             (x + offset, y - s//2 + 5), eye_size)
            pupil_offset = 2 if self.eye_blink < 3 else 0
            pygame.draw.circle(screen, COLORS['frog_pupil'],
                             (x + offset + pupil_offset, 
                              y - s//2 + 5 + pupil_offset),
                             eye_size // 2)
        
        if self.croak_timer > 0:
            pygame.draw.ellipse(screen, (200, 50, 50),
                              (x - s//2, y + s//6,
                               s, s//3))
            pygame.draw.ellipse(screen, (150, 30, 30),
                              (x - s//2, y + s//6,
                               s, s//6))
        else:
            pygame.draw.arc(screen, (0, 0, 0),
                          (x - s//2 + 5, y - s//8,
                           s - 10, s//3),
                          0, math.pi, 2)
        
        for _ in range(4):
            spot_x = x + random.randint(-s//2, s//2)
            spot_y = y + random.randint(-s//3, s//4)
            pygame.draw.circle(screen, (40, 140, 40),
                             (spot_x, spot_y), random.randint(2, 5))

class Tetris:
    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("tetris-frog")
        
        self.frogs = []
        for i in range(12):
            x = random.randint(50, WINDOW_WIDTH - 50)
            y = random.randint(50, WINDOW_HEIGHT - 50)
            self.frogs.append(Frog(x, y, random.randint(25, 40)))
        
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        
        self.reset_game()
        
    def reset_game(self):
        self.board = [[0] * COLS for _ in range(ROWS)]
        self.current_piece = None
        self.current_pos = [0, 0]
        self.score = 0
        self.lines_cleared = 0
        self.game_over = False
        self.fall_speed = 500
        self.fast_fall_speed = 50
        self.paused = False
        self.is_fast_falling = False
        
        self.move_left_pressed = False
        self.move_right_pressed = False
        self.move_repeat_delay = 150
        self.move_repeat_interval = 50
        self.last_move_time = 0
        self.move_direction = 0
        
        self.spawn_piece()
        
    def spawn_piece(self):
        shape_name = random.choice(list(SHAPES.keys()))
        self.current_piece = [row[:] for row in SHAPES[shape_name]]
        self.current_color = shape_name
        self.current_pos = [COLS // 2 - len(self.current_piece[0]) // 2, 0]
        
        if self.collision():
            self.game_over = True
            
    def collision(self):
        for row in range(len(self.current_piece)):
            for col in range(len(self.current_piece[row])):
                if self.current_piece[row][col]:
                    board_row = self.current_pos[1] + row
                    board_col = self.current_pos[0] + col
                    
                    if (board_row >= ROWS or 
                        board_col < 0 or 
                        board_col >= COLS or 
                        board_row < 0):
                        return True
                    
                    if board_row >= 0 and self.board[board_row][board_col]:
                        return True
        return False
        
    def lock_piece(self):
        for row in range(len(self.current_piece)):
            for col in range(len(self.current_piece[row])):
                if self.current_piece[row][col]:
                    board_row = self.current_pos[1] + row
                    board_col = self.current_pos[0] + col
                    if board_row >= 0:
                        self.board[board_row][board_col] = self.current_color
        
        self.clear_lines()
        self.spawn_piece()
        
    def clear_lines(self):
        lines_cleared = 0
        for row in range(ROWS - 1, -1, -1):
            if all(self.board[row]):
                del self.board[row]
                self.board.insert(0, [0] * COLS)
                lines_cleared += 1
                self.score += 100 * lines_cleared
                
                for frog in self.frogs:
                    frog.jump()
                
        self.lines_cleared += lines_cleared
        
    def move(self, dx, dy):
        self.current_pos[0] += dx
        self.current_pos[1] += dy
        
        if self.collision():
            self.current_pos[0] -= dx
            self.current_pos[1] -= dy
            
            if dy > 0:
                self.lock_piece()
                self.is_fast_falling = False
            return False
        return True
        
    def rotate(self):
        old_piece = [row[:] for row in self.current_piece]
        self.current_piece = [list(row) for row in zip(*self.current_piece[::-1])]
        
        if self.collision():
            self.current_piece = old_piece
            
    def hard_drop(self):
        while self.move(0, 1):
            pass
            
    def draw_frog_background(self):
        self.screen.fill(COLORS['bg'])
        
        for frog in self.frogs:
            frog.update(self.paused)
            frog.draw(self.screen)
        
        for row in range(ROWS):
            for col in range(COLS):
                pygame.draw.rect(self.screen, COLORS['grid'],
                               (col * BLOCK_SIZE, row * BLOCK_SIZE,
                                BLOCK_SIZE, BLOCK_SIZE), 1)
        
    def draw_board(self):
        for row in range(ROWS):
            for col in range(COLS):
                if self.board[row][col]:
                    color = COLORS.get(self.board[row][col], (100, 100, 100))
                    self.draw_block(col, row, color)
        
        if self.current_piece and not self.game_over and not self.paused:
            for row in range(len(self.current_piece)):
                for col in range(len(self.current_piece[row])):
                    if self.current_piece[row][col]:
                        x = (self.current_pos[0] + col) * BLOCK_SIZE
                        y = (self.current_pos[1] + row) * BLOCK_SIZE
                        color = COLORS.get(self.current_color, (100, 100, 100))
                        self.draw_block(x // BLOCK_SIZE, y // BLOCK_SIZE, color)
        
    def draw_block(self, col, row, color):
        x = col * BLOCK_SIZE
        y = row * BLOCK_SIZE
        
        pygame.draw.rect(self.screen, color,
                        (x, y, BLOCK_SIZE - 1, BLOCK_SIZE - 1))
        
        pygame.draw.line(self.screen, (255, 255, 255),
                        (x, y), (x + BLOCK_SIZE, y), 2)
        pygame.draw.line(self.screen, (255, 255, 255),
                        (x, y), (x, y + BLOCK_SIZE), 2)
        pygame.draw.line(self.screen, (0, 0, 0),
                        (x + BLOCK_SIZE, y), (x + BLOCK_SIZE, y + BLOCK_SIZE), 2)
        pygame.draw.line(self.screen, (0, 0, 0),
                        (x, y + BLOCK_SIZE), (x + BLOCK_SIZE, y + BLOCK_SIZE), 2)
        
    def draw_info(self):
        info_x = WINDOW_WIDTH - 180
        
        title_text = self.font.render("tetris-frog", True, (255, 255, 100))
        self.screen.blit(title_text, (info_x, 10))
        
        score_text = self.font.render(f"Score: {self.score}", True, COLORS['text'])
        self.screen.blit(score_text, (info_x, 50))
        
        lines_text = self.font.render(f"Lines: {self.lines_cleared}", True, COLORS['text'])
        self.screen.blit(lines_text, (info_x, 90))
        
        frog_text = self.small_font.render(f"Frogs: {len(self.frogs)}", True, COLORS['text'])
        self.screen.blit(frog_text, (info_x, 130))
        
        controls = [
            "Controls:",
            "Arrows - move",
            "Up - rotate",
            "Down - fast fall",
            "Space - drop",
            "P - pause",
            "R - restart"
        ]
        
        y = 180
        for line in controls:
            text = self.small_font.render(line, True, (200, 255, 200))
            self.screen.blit(text, (info_x, y))
            y += 25
        
        if self.paused:
            s = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
            s.fill((0, 0, 0, 128))
            self.screen.blit(s, (0, 0))
            
            pause_text = self.font.render("PAUSE", True, (255, 255, 0))
            pause_rect = pause_text.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2 - 30))
            self.screen.blit(pause_text, pause_rect)
            
            continue_text = self.small_font.render("Press P to continue", True, (255, 255, 255))
            continue_rect = continue_text.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2 + 20))
            self.screen.blit(continue_text, continue_rect)
        
        if self.game_over:
            s = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
            s.fill((0, 0, 0, 180))
            self.screen.blit(s, (0, 0))
            
            go_text = self.font.render("GAME OVER!", True, (255, 0, 0))
            go_rect = go_text.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2 - 30))
            self.screen.blit(go_text, go_rect)
            
            restart_text = self.small_font.render("Press R to restart", True, (255, 255, 255))
            restart_rect = restart_text.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2 + 20))
            self.screen.blit(restart_text, restart_rect)
            
    def run(self):
        running = True
        last_fall = pygame.time.get_ticks()
        
        while running:
            current_time = pygame.time.get_ticks()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    
                    if event.key == pygame.K_r:
                        self.reset_game()
                        continue
                    
                    if event.key == pygame.K_p and not self.game_over:
                        self.paused = not self.paused
                        continue
                    
                    if not self.game_over and not self.paused:
                        if event.key == pygame.K_LEFT:
                            self.move_left_pressed = True
                            self.move_direction = -1
                            self.move(-1, 0)
                            self.last_move_time = current_time
                        elif event.key == pygame.K_RIGHT:
                            self.move_right_pressed = True
                            self.move_direction = 1
                            self.move(1, 0)
                            self.last_move_time = current_time
                        elif event.key == pygame.K_DOWN:
                            self.is_fast_falling = True
                            self.move(0, 1)
                        elif event.key == pygame.K_UP:
                            self.rotate()
                        elif event.key == pygame.K_SPACE:
                            self.hard_drop()
                
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_LEFT:
                        self.move_left_pressed = False
                        if not self.move_right_pressed:
                            self.move_direction = 0
                    elif event.key == pygame.K_RIGHT:
                        self.move_right_pressed = False
                        if not self.move_left_pressed:
                            self.move_direction = 0
                    elif event.key == pygame.K_DOWN:
                        self.is_fast_falling = False
            
            if self.move_direction != 0 and not self.paused and not self.game_over:
                if current_time - self.last_move_time > self.move_repeat_delay:
                    self.move(self.move_direction, 0)
                    self.last_move_time = current_time - self.move_repeat_delay + self.move_repeat_interval
            
            if not self.game_over and not self.paused:
                current_fall_speed = self.fast_fall_speed if self.is_fast_falling else self.fall_speed
                
                if current_time - last_fall > current_fall_speed:
                    self.move(0, 1)
                    last_fall = current_time
            
            self.draw_frog_background()
            self.draw_board()
            self.draw_info()
            
            pygame.display.flip()
            self.clock.tick(60)
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Tetris()
    game.run()