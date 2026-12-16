"""Campfire sounds. No wind, music, or extra ambience."""
from .config import AUDIO_ASSETS


class CampAudio:
    def __init__(self, pg, rng):
        self.rng = rng
        self.sounds = []
        try:
            if not pg.mixer.get_init():
                pg.mixer.init()
            self.sounds = [pg.mixer.Sound(str(AUDIO_ASSETS / f'crackle_{i}.wav')) for i in range(8)]
            for sound in self.sounds:
                sound.set_volume(.18)
            real_path = AUDIO_ASSETS / 'campfire.ogg'
            if not real_path.exists():
                real_path = AUDIO_ASSETS / 'campfire.wav'
            if real_path.exists():
                self.real_fire = pg.mixer.Sound(str(real_path))
                self.real_fire.set_volume(.035)
                self.real_fire.play(loops=-1)
                self.sounds = []
        except (pg.error, OSError):
            pass
        self.next_crackle = rng.uniform(2, 5)

    def update(self, elapsed):
        if elapsed >= self.next_crackle:
            if self.sounds:
                self.rng.choice(self.sounds).play()
            self.next_crackle = elapsed + self.rng.uniform(4.0, 10.0)
