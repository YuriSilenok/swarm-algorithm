import pygame
import sys

# Инициализация Pygame
pygame.init()

# Константы
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
TILE_SIZE = 40
PLAYER_RADIUS = 15

# Цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
WALL_COLOR = (100, 100, 100)
FLOOR_COLOR = (240, 240, 240)

# Создание экрана
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Floor Map with Players")
clock = pygame.time.Clock()

class Player:
    def __init__(self, x, y, color, radius=PLAYER_RADIUS):
        self.x = x
        self.y = y
        self.color = color
        self.radius = radius
        self.speed = 3
    
    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (self.x, self.y), self.radius)
        # Обводка для лучшей видимости
        pygame.draw.circle(surface, BLACK, (self.x, self.y), self.radius, 2)

class Game:
    def __init__(self):
        self.walls = []
        self.entrances = []
        self.players = []
        self.current_player_index = 0
        self.load_map("map.txt")
        self.setup_players()
    
    def load_map(self, filename):
        """Загружает карту из файла"""
        try:
            with open(filename, 'r') as file:
                lines = file.readlines()
                
            for y, line in enumerate(lines):
                row = []
                for x, char in enumerate(line.strip()):
                    if char == '#':  # Стена
                        self.walls.append((x * TILE_SIZE, y * TILE_SIZE))
                    elif char == 'E':  # Вход
                        self.entrances.append((x * TILE_SIZE + TILE_SIZE//2, 
                                             y * TILE_SIZE + TILE_SIZE//2))
                if row:
                    pass
                    
            print(f"Загружено {len(self.walls)} стен и {len(self.entrances)} входов")
            
        except FileNotFoundError:
            print(f"Файл {filename} не найден. Создаю тестовую карту.")
            self.create_test_map()
    
    def create_test_map(self):
        """Создает тестовую карту если файл не найден"""
        # Простая тестовая карта
        test_map = [
            "############",
            "#          #",
            "#  #    #  #",
            "#  #    #  #",
            "#  #    #  #",
            "#  E    E  #",
            "#  #    #  #",
            "#  #    #  #",
            "#  #    #  #",
            "#          #",
            "############"
        ]
        
        for y, line in enumerate(test_map):
            for x, char in enumerate(line):
                if char == '#':
                    self.walls.append((x * TILE_SIZE, y * TILE_SIZE))
                elif char == 'E':
                    self.entrances.append((x * TILE_SIZE + TILE_SIZE//2, 
                                         y * TILE_SIZE + TILE_SIZE//2))
    
    def setup_players(self):
        """Размещает игроков у первого входа"""
        if self.entrances:
            entrance_x, entrance_y = self.entrances[0]
            # Создаем трех игроков разных цветов у входа
            self.players.append(Player(entrance_x - 40, entrance_y, RED))
            self.players.append(Player(entrance_x, entrance_y, GREEN))
            self.players.append(Player(entrance_x + 40, entrance_y, BLUE))
    
    def draw(self, surface):
        """Отрисовка игры"""
        # Очистка экрана
        surface.fill(WHITE)
        
        # Отрисовка пола
        for y in range(0, SCREEN_HEIGHT, TILE_SIZE):
            for x in range(0, SCREEN_WIDTH, TILE_SIZE):
                pygame.draw.rect(surface, FLOOR_COLOR, (x, y, TILE_SIZE, TILE_SIZE), 1)
        
        # Отрисовка стен
        for wall_x, wall_y in self.walls:
            pygame.draw.rect(surface, WALL_COLOR, (wall_x, wall_y, TILE_SIZE, TILE_SIZE))
        
        # Отрисовка входов
        for entrance_x, entrance_y in self.entrances:
            pygame.draw.rect(surface, GREEN, 
                           (entrance_x - TILE_SIZE//4, entrance_y - TILE_SIZE//4, 
                            TILE_SIZE//2, TILE_SIZE//2))
        
        # Отрисовка игроков
        for i, player in enumerate(self.players):
            player.draw(surface)
            # Подсветка текущего игрока
            if i == self.current_player_index:
                pygame.draw.circle(surface, BLACK, (player.x, player.y), player.radius + 3, 2)
    
    def handle_player_movement(self):
        """
        МЕТОД ДЛЯ УПРАВЛЕНИЯ ИГРОКАМИ
        
        Управление:
        - Стрелки ВЛЕВО/ВПРАВО/ВВЕРХ/ВНИЗ: перемещение текущего игрока
        - ПРОБЕЛ: переключение на следующего игрока
        - TAB: переключение на предыдущего игрока
        
        Логика работы:
        1. Определяем текущего игрока по индексу self.current_player_index
        2. Обрабатываем нажатия клавиш для перемещения этого игрока
        3. Проверяем коллизии со стенами (не выходит ли за пределы карты)
        4. При нажатии ПРОБЕЛ/TAB меняем текущего игрока
        
        Пример реализации перемещения:
        keys = pygame.key.get_pressed()
        current_player = self.players[self.current_player_index]
        
        if keys[pygame.K_LEFT]:
            new_x = current_player.x - current_player.speed
            if not self.check_collision(new_x, current_player.y):
                current_player.x = new_x
        
        Аналогично для других направлений
        
        Для переключения игроков:
        if keys[pygame.K_SPACE] and not self.space_pressed:
            self.current_player_index = (self.current_player_index + 1) % len(self.players)
            self.space_pressed = True
        """
        pass  # Реализация будет добавлена позже

    def check_collision(self, x, y):
        """
        Проверяет коллизию с стенами
        """
        player_rect = pygame.Rect(x - PLAYER_RADIUS, y - PLAYER_RADIUS, 
                                PLAYER_RADIUS * 2, PLAYER_RADIUS * 2)
        
        for wall_x, wall_y in self.walls:
            wall_rect = pygame.Rect(wall_x, wall_y, TILE_SIZE, TILE_SIZE)
            if player_rect.colliderect(wall_rect):
                return True
        
        # Проверка границ экрана
        if (x - PLAYER_RADIUS < 0 or x + PLAYER_RADIUS > SCREEN_WIDTH or
            y - PLAYER_RADIUS < 0 or y + PLAYER_RADIUS > SCREEN_HEIGHT):
            return True
            
        return False

    def run(self):
        """Главный игровой цикл"""
        running = True
        
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
            
            # Здесь будет вызываться метод управления игроками
            # self.handle_player_movement()
            
            self.draw(screen)
            pygame.display.flip()
            clock.tick(60)

# Создание и запуск игры
if __name__ == "__main__":
    game = Game()
    game.run()
    pygame.quit()
    sys.exit()