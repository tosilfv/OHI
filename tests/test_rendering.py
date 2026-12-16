import importlib.util
import os
import random
import unittest
from ohi.player import Ohi

@unittest.skipUnless(importlib.util.find_spec('pygame'), 'Pygame not installed')
class RenderingTests(unittest.TestCase):
    def test_headless_camp_render_and_audio(self):
        os.environ.setdefault('SDL_VIDEODRIVER', 'dummy')
        os.environ.setdefault('SDL_AUDIODRIVER', 'dummy')
        import pygame as pg
        from ohi.audio import CampAudio
        from ohi.rendering import CampRenderer
        pg.mixer.pre_init(22050, -16, 1, 512)
        pg.init()
        try:
            screen = pg.display.set_mode((824, 464))
            renderer = CampRenderer(pg, screen)
            rng = random.Random(42)
            audio = CampAudio(pg, rng)
            self.assertEqual(len(audio.sounds), 8)
            player = Ohi()
            renderer.draw(player, 0, [])
            player.enter()
            for direction in (1, -1):
                for _ in range(120):
                    player.update(direction, 1/60)
                    renderer.draw(player, 1, [])
            audio.update(20)
            self.assertEqual(screen.get_size(), (824, 464))
        finally:
            pg.quit()
