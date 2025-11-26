class Settings:
    """Một class để lưu trữ tất cả các cài đặt của Alien Invasion."""

    def __init__(self):
        """Khởi tạo các cài đặt tĩnh của game."""
        # Cài đặt màn hình
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)

        # Cài đặt tàu
        self.ship_limit = 3

        # Cài đặt đạn
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3

        # Cài đặt Alien
        self.fleet_drop_speed = 10

        # Tỷ lệ tăng tốc độ game
        self.speedup_scale = 1.1
        # Tỷ lệ tăng điểm thưởng
        self.score_scale = 1.5

        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        """Khởi tạo các cài đặt thay đổi trong quá trình chơi."""
        self.ship_speed = 1.5
        self.bullet_speed = 3.0
        self.alien_speed = 1.0

        # fleet_direction: 1 là sang phải, -1 là sang trái
        self.fleet_direction = 1
        
        # Điểm thưởng (Mới)
        self.alien_points = 50

    def increase_speed(self):
        """Tăng các cài đặt tốc độ và điểm thưởng."""
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale
        
        # Tăng điểm thưởng (Mới)
        self.alien_points = int(self.alien_points * self.score_scale)