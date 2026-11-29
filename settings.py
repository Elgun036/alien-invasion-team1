
class Settings:
    """Game settings."""

    def __init__(self):
        
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (13, 12, 8)

        
        self.ship_speed = 5.0

        
        self.bullet_speed = 5.0
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (255, 255, 0)
        self.bullets_allowed = 3

        
        self.fps = 60


        self.alien_speed = 1.0
        self.fleet_drop_speed = 10
        self.fleet_direction = 1
        self.alien_points = 10