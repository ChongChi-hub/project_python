import pygame

class Ship:
    """Class quản lý con tàu."""
    
    def __init__(self, ai_game):
        """Khởi tạo tàu và vị trí ban đầu."""
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = ai_game.screen.get_rect()

        # Tải hình ảnh tàu và lấy hình chữ nhật bao quanh nó (rect)
        self.image = pygame.image.load('images/ship.png').convert_alpha()
        
        # Resize ảnh 
        new_width = 60
        new_height = 48
        self.image = pygame.transform.scale(self.image, (new_width, new_height))
        
        self.rect = self.image.get_rect()

        # Đặt tàu ở giữa đáy màn hình
        self.rect.midbottom = self.screen_rect.midbottom

        # Lưu toạ độ ngang dưới dạng số thực (float) để tinh chỉnh vị trí chính xác hơn
        self.x = float(self.rect.x)

        # Cờ di chuyển
        self.moving_right = False
        self.moving_left = False

    def update(self):
        """Cập nhật vị trí tàu dựa trên trạng thái cờ di chuyển."""
        # Cập nhật giá trị x của tàu
        # Chỉ di chuyển nếu chưa chạm mép màn hình
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed

        # Cập nhật đối tượng rect từ self.x
        self.rect.x = self.x

    def blitme(self):
        """Vẽ tàu tại vị trí hiện tại."""
        self.screen.blit(self.image, self.rect)