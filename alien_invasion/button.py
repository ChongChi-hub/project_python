import pygame.font

class Button:
    def __init__(self, ai_game, msg):
        """Khởi tạo các thuộc tính của nút."""
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        
        # Thiết lập kích thước và thuộc tính của nút
        self.width, self.height = 200, 50
        self.button_color = (0, 255, 0) # Màu xanh lá
        self.text_color = (255, 255, 255) # Màu chữ trắng
        self.font = pygame.font.SysFont(None, 48)
        
        # Xây dựng đối tượng rect của nút và căn giữa
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.center = self.screen_rect.center
        
        # Chuẩn bị thông điệp của nút
        self._prep_msg(msg)

    def _prep_msg(self, msg):
        """Chuyển msg thành hình ảnh render và căn giữa nút."""
        self.msg_image = self.font.render(msg, True, self.text_color,
                self.button_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw_button(self):
        """Vẽ nút trống rồi vẽ thông điệp lên."""
        self.screen.fill(self.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)