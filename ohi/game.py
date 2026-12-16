"""Application entry point: input, game loop and orchestration."""
import random
from .audio import CampAudio
from .player import Ohi
from .rendering import CampRenderer


def main():
    import pygame as pg
    pg.mixer.pre_init(22050, -16, 1, 512)
    pg.init()
    screen = pg.display.set_mode((1236,696), pg.RESIZABLE)
    pg.display.set_caption('OHI – Lännessä on tilaa')
    renderer = CampRenderer(pg, screen)
    rng = random.Random()
    audio = CampAudio(pg, rng)
    p=Ohi(); clock=pg.time.Clock(); elapsed=0.; running=True
    sparks=[(rng.uniform(-13,13),rng.random(),rng.uniform(.65,1.3)) for _ in range(15)]
    try:
        while running:
            dt = min(clock.tick(60)/1000., .05)
            elapsed += dt
            pressed_direction = 0
            for e in pg.event.get():
                if e.type == pg.QUIT: running = False
                elif e.type == pg.KEYDOWN and e.key in (pg.K_RETURN, pg.K_KP_ENTER): p.enter()
                elif e.type == pg.KEYDOWN and e.key in (pg.K_LEFT, pg.K_RIGHT):
                    pressed_direction = 1 if e.key == pg.K_RIGHT else -1
            keys=pg.key.get_pressed()
            direction=int(keys[pg.K_RIGHT])-int(keys[pg.K_LEFT])
            p.update(direction or pressed_direction, dt)
            audio.update(elapsed)
            renderer.draw(p, elapsed, sparks)
    finally:
        pg.quit()
