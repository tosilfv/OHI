import unittest
from ohi.config import W, SEAT_X, WALK_Y
from ohi.movement import PREP, START_ANCHORS, PREP_TIME, LINKS, DISTANCES
from ohi.player import Ohi

def self_test():
    p=Ohi(); assert p.pose()=='sitting'
    p.update(1,1); assert p.x==SEAT_X
    p.enter(); assert p.pose()=='stand' and p.y==WALK_Y
    p.enter(); assert p.pose()=='sitting'
    for direction in (1,-1):
        p=Ohi(); p.enter(); p.x=W/2
        p.update(direction,0); assert p.pose()==PREP[direction]
        a,b,c=START_ANCHORS[direction]; x=p.x
        assert W/2+direction*a==x+direction*b
        p.update(direction,PREP_TIME); assert p.pose()==p.order()[0]
        assert x+direction*b==p.x+direction*c
        seen=[]
        for k in range(120):
            old=p.pose(); x=p.x; p.update(direction,1/120)
            if old==p.pose(): assert p.x==x
            else:
                a,b,_=LINKS[(old,p.pose())]
                assert x+direction*a==p.x+direction*b
                seen.append(p.pose())
        assert seen[:3]==list(p.order()[1:4])
        p.update(0,2); assert p.pose()=='stand'
        x=p.x; p.update(0,1); assert p.x==x
        for k in range(2000):
            p.update(direction,1/60)
            if p.edge: break
        assert p.edge and p.head_out()
        x=p.x; p.update(direction,1); assert p.x==x
        p.update(-direction,0); assert p.pose()==PREP[-direction]
        for k in range(60): p.update(-direction,1/60)
        assert 0<p.x<W
    assert sum(a-b for a,b,_ in LINKS.values())==sum(DISTANCES)
    assert sum(t for _,_,t in LINKS.values())==4
    print('OK: istuminen, välitön aloitus, vasen ensin, tukipisteet, pysähtyminen, reunat ja paluu.')



class MovementTests(unittest.TestCase):
    def test_version_14_invariants(self):
        self_test()

    def test_tap_starts_immediately(self):
        for direction in (-1, 1):
            with self.subTest(direction=direction):
                p = Ohi(); p.enter(); p.x = W / 2
                p.update(direction, 0)
                self.assertEqual(p.pose(), PREP[direction])
                self.assertNotEqual(p.x, W / 2)

    def test_static_pose_does_not_slide(self):
        p = Ohi(); p.enter(); p.x = W / 2
        for _ in range(160):
            old = (p.pose(), p.x)
            p.update(1, 1 / 120)
            if p.pose() == old[0]:
                self.assertEqual(p.x, old[1])
