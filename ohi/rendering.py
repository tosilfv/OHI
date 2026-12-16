"""Pygame rendering of the approved camp scene and player."""
import math
from .config import W, H, FIRE_X, FIRE_Y, SOLE_Y, CAMP_ASSETS, CHARACTER_ASSETS
from .movement import NAMES


class CampRenderer:
    def __init__(self, pg, screen):
        self.pg = pg
        self.screen = screen
        self.canvas = pg.Surface((W*2,H*2)).convert()
        self.bg = pg.image.load(str(CAMP_ASSETS/'camp.jpg')).convert()
        self.frames = {n:pg.image.load(str(CHARACTER_ASSETS/(n+'.png'))).convert_alpha() for n in NAMES}
        self.frames['sitting'] = pg.image.load(str(CHARACTER_ASSETS/'pose_3.png')).convert_alpha()
        self.mirrored = {n:pg.transform.flip(im,True,False) for n,im in self.frames.items()}
        self.flame = pg.image.load(str(CAMP_ASSETS/'flame.png')).convert_alpha()

    def draw(self, p, elapsed, sparks):
        pg, screen, canvas = self.pg, self.screen, self.canvas
        bg, frames, mirrored, flame = self.bg, self.frames, self.mirrored, self.flame
        canvas.blit(bg,(0,0))
        flicker = .94+.09*math.sin(elapsed*8)+.035*math.sin(elapsed*19)
        fw, fh = round(168*(1+.045*math.sin(elapsed*12))), round(103*flicker)
        f=pg.transform.smoothscale(flame,(fw,fh))
        canvas.blit(f,(FIRE_X-fw//2,FIRE_Y-fh))
        for x,phase,speed in sparks:
            t=(phase+elapsed*.25*speed)%1
            if t < .76:
                xx=FIRE_X+x*2+math.sin(t*7+phase*12)*t*20
                yy=FIRE_Y-77-t*145
                color=(255,round(90+120*(1-t)),round(35+45*(1-t)))
                pg.draw.circle(canvas,color,(round(xx),round(yy)),1 if t>.2 else 2)
        # Soft ground shadow follows the feet; the rock supplies the seated shadow.
        if p.state == 'standing':
            shade=pg.Surface((92,24),pg.SRCALPHA)
            pg.draw.ellipse(shade,(30,19,25,48),(0,0,92,24))
            canvas.blit(shade,(round(p.x*2)-46,round(p.y*2)-12))
        art=(frames if p.face>0 else mirrored)[p.pose()]
        canvas.blit(art,(round(p.x*2)-art.get_width()//2, round(p.y*2)-SOLE_Y))
        sw,sh=screen.get_size(); z=min(sw/(W*2),sh/(H*2))
        target=(max(1,round(W*2*z)),max(1,round(H*2*z)))
        screen.fill((10,9,16))
        screen.blit(pg.transform.smoothscale(canvas,target),((sw-target[0])//2,(sh-target[1])//2))
        pg.display.flip()
