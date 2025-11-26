import pygame
from pygame.sprite import Sprite

class Alien(Sprite):
    """Class đại diện cho một alien trong hạm đội."""

    def __init__(self, ai_game):
        """Khởi tạo alien và đặt vị trí ban đầu."""
        super().__init__()
        self.screen = ai_game.screen
        
        # --- QUAN TRỌNG: Cần lấy settings để biết tốc độ di chuyển ---
        self.settings = ai_game.settings 

        # Tải hình ảnh alien và resize
        self.image = pygame.image.load('images/alien.png').convert_alpha()
        self.image = pygame.transform.scale(self.image, (60, 60))
        self.rect = self.image.get_rect()

        # Đặt alien mới ở gần góc trên bên trái màn hình
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        # Lưu vị trí chính xác của alien theo số thực
        self.x = float(self.rect.x)

    def check_edges(self):
        """Trả về True nếu alien chạm mép màn hình."""
        screen_rect = self.screen.get_rect()
        if self.rect.right >= screen_rect.right or self.rect.left <= 0:
            return True
        return False

    def update(self):
        """Di chuyển alien sang phải hoặc trái."""
        # Di chuyển dựa trên tốc độ và hướng (direction)
        self.x += (self.settings.alien_speed * self.settings.fleet_direction)
        self.rect.x = self.x