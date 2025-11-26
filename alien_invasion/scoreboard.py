import pygame.font
from pygame.sprite import Group
from ship import Ship

class Scoreboard:
    """Một class để báo cáo thông tin điểm số."""

    def __init__(self, ai_game):
        """Khởi tạo các thuộc tính chấm điểm."""
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings
        self.stats = ai_game.stats

        # Cài đặt font chữ
        self.text_color = (30, 30, 30)
        self.font = pygame.font.SysFont(None, 48)

        # Chuẩn bị hình ảnh các bảng điểm
        self.prep_score()
        self.prep_high_score()
        self.prep_level()
        self.prep_ships()

    def prep_score(self):
        """Render điểm hiện tại."""
        rounded_score = round(self.stats.score, -1)
        score_str = "{:,}".format(rounded_score)
        self.score_image = self.font.render(score_str, True,
                self.text_color, self.settings.bg_color)

        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 20

    def prep_high_score(self):
        """Render điểm cao nhất (High Score)."""
        high_score = round(self.stats.high_score, -1)
        high_score_str = "{:,}".format(high_score)
        self.high_score_image = self.font.render(high_score_str, True,
                self.text_color, self.settings.bg_color)
        
        # Đặt điểm cao ở giữa, phía trên
        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.centerx = self.screen_rect.centerx
        self.high_score_rect.top = self.score_rect.top

    def check_high_score(self):
        """Kiểm tra xem có kỷ lục mới không."""
        if self.stats.score > self.stats.high_score:
            self.stats.high_score = self.stats.score
            self.prep_high_score()

    def prep_level(self):
        """Render level hiện tại."""
        level_str = str(self.stats.level)
        self.level_image = self.font.render(level_str, True,
                self.text_color, self.settings.bg_color)
        
        # Đặt level bên dưới điểm số
        self.level_rect = self.level_image.get_rect()
        self.level_rect.right = self.score_rect.right
        self.level_rect.top = self.score_rect.bottom + 10

    def prep_ships(self):
        """Hiển thị số mạng còn lại bằng hình ảnh tàu."""
        self.ships = Group()
        for ship_number in range(self.stats.ships_left):
            ship = Ship(self.ai_game)
            ship_width = ship.rect.width
            # Đặt ở góc trên bên trái
            ship.rect.x = 10 + ship_number * (ship_width + 10) 
            ship.rect.y = 10
            self.ships.add(ship)

    def show_score(self):
        """Vẽ tất cả lên màn hình."""
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self.ships.draw(self.screen)