class GameStats:
    """Theo dõi các thống kê của Alien Invasion."""

    def __init__(self, ai_game):
        """Khởi tạo các thống kê."""
        self.settings = ai_game.settings
        self.reset_stats()
        
        # Game bắt đầu ở trạng thái KHÔNG hoạt động
        self.game_active = False
        
        # Điểm cao nhất không được reset
        self.high_score = 0

    def reset_stats(self):
        """Khởi tạo lại các thống kê thay đổi trong game."""
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1