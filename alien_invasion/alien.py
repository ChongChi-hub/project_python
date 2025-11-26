import pygame
from pygame.sprite import Sprite

class Alien(Sprite):
    """Class đại diện cho một alien trong hạm đội."""

    def __init__(self, ai_game):
        """Khởi tạo alien và đặt vị trí ban đầu."""
        super().__init__()
        self.screen = ai_game.screen

        # Tải hình ảnh alien
        # LƯU Ý: Bạn cần có file 'alien.png' trong thư mục images
        self.image = pygame.image.load('images/alien.png').convert_alpha()
        self.rect = self.image.get_rect()

        # Đặt alien mới ở gần góc trên bên trái màn hình
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        # Lưu vị trí chính xác của alien theo số thực
        self.x = float(self.rect.x)