"""Player state: sitting or standing, with the approved Walker."""
from .config import SEAT_X, SEAT_Y, WALK_Y
from .movement import Walker

class Ohi(Walker):
    def __init__(self):
        super().__init__()
        self.x, self.y = SEAT_X, SEAT_Y
        self.state = 'sitting'

    @property
    def face(self):
        return self.direction

    def pose(self):
        return 'sitting' if self.state == 'sitting' else super().pose()

    def enter(self):
        if self.state == 'sitting':
            self.state = 'standing'
            self.y = WALK_Y
            self.phase = 'idle'
            self.pose_name = 'stand'
            self.elapsed = 0.
        elif self.phase == 'idle' and abs(self.x-SEAT_X) <= 35:
            self.state = 'sitting'
            self.x, self.y = SEAT_X, SEAT_Y
            self.direction = 1
            self.phase = 'idle'
            self.pose_name = 'stand'
            self.i = -1
            self.elapsed = 0.
            self.edge = False

    def update(self, direction, dt):
        if self.state != 'sitting':
            super().update(direction, dt)


