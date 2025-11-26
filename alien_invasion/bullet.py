import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):
    """Một class để quản lý đạn được bắn ra từ con tàu."""

    def __init__(self, ai_game):
        """Tạo một đối tượng đạn tại vị trí hiện tại của con tàu."""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.color = self.settings.bullet_color

        # Tạo rect của đạn ở vị trí (0, 0) rồi di chuyển nó đến đúng vị trí tàu
        self.rect = pygame.Rect(0, 0, self.settings.bullet_width,
            self.settings.bullet_height)
        self.rect.midtop = ai_game.ship.rect.midtop

        # Lưu vị trí đạn dưới dạng số thực (float)
        self.y = float(self.rect.y)

    def update(self):
        """Di chuyển đạn lên trên màn hình."""
        # Cập nhật vị trí thập phân của đạn
        self.y -= self.settings.bullet_speed
        # Cập nhật lại vị trí rect
        self.rect.y = self.y

    def draw_bullet(self):
        """Vẽ đạn lên màn hình."""
        pygame.draw.rect(self.screen, self.color, self.rect)