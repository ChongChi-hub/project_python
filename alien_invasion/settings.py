class Settings:
    """Một class để lưu trữ tất cả các cài đặt của Alien Invasion."""

    def __init__(self):
        """Khởi tạo các cài đặt của game."""
        # Cài đặt màn hình
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)

        # Cài đặt con tàu
        self.ship_speed = 1.5  # Tốc độ di chuyển 1.5 pixel/khung hình
        
        # Cài đặt đạn (Bullet settings) - MỚI
        self.bullet_speed = 1.0
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 100 # Giới hạn số đạn trên màn hình (để game không bị lag)