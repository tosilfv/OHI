"""Distance-based foot anchoring and the approved six-pose walking state machine."""
from .config import W

SPEED=170.
RIGHT=('left_contact','left_support','right_contact','right_support')
CYCLE=('left_contact','left_support','prepare_near','right_contact','right_support','prepare_far')
LEFT=CYCLE[3:]+CYCLE[:3]
ANCHORS=((139,94),(126,76),(135,105),(140,73))
DISTANCES=tuple(a-b for a,b in ANCHORS)
# Plant the same right foot before the first left step. Coordinates on 213px sprite.
# stand toe -> preparation toe -> first contact rear toe.
START_ANCHORS={1:(120.,116.,73.),-1:(129.5,107.5,75.5)}
PREP={1:'prepare_far',-1:'prepare_near'}
NAMES=('stand',)+RIGHT+tuple(PREP.values())
PREP_TIME=.085
# Original four-frame transitions remain unchanged in total distance and time.
# Split only support -> next contact at the measured planted toe of the lift image.
LINKS={('left_contact','left_support'):(139.,94.,1.),
       ('left_support','prepare_near'):(126.,107.5,.5),
       ('prepare_near','right_contact'):(107.5,76.,.5),
       ('right_contact','right_support'):(135.,105.,1.),
       ('right_support','prepare_far'):(140.,116.,.5),
       ('prepare_far','left_contact'):(116.,73.,.5)}
HEAD_BOUNDS={'stand': (-15.5, 21.0), 'left_contact': (-16.0, 21.0), 'left_support': (-15.5, 21.5), 'right_contact': (-16.0, 21.5), 'right_support': (-17.0, 20.5), 'prepare_far': (-19.0, 23.5), 'prepare_near': (-14.5, 23.5)}

class Walker:
    def __init__(self):
        self.x=500.; self.direction=1; self.speed=SPEED
        self.pose_name='stand'; self.phase='idle'; self.i=-1; self.elapsed=0.; self.edge=False
    def order(self): return CYCLE if self.direction==1 else LEFT
    def pose(self): return self.pose_name
    def head_out(self):
        left,right=HEAD_BOUNDS[self.pose_name]
        if self.direction==1: return self.x+left>=W
        return self.x-left<=0
    def _begin(self,direction):
        self.direction=direction; self.edge=False; self.phase='prep'; self.elapsed=0.; self.i=-1
        a,b,_=START_ANCHORS[direction]
        self.x+=direction*(a-b); self.pose_name=PREP[direction]
    def _move(self,pose,distance):
        self.x+=self.direction*distance; self.pose_name=pose
        if self.head_out(): self.edge=True; self.phase='edge'; self.elapsed=0.
    def update(self,direction,dt):
        if self.phase=='edge':
            if direction and direction!=self.direction:
                self.phase='idle'; self.pose_name='stand'; self._begin(direction)
            return
        if self.phase=='idle':
            if direction: self._begin(direction)
            return # Show the preparation pose on the very first update.
        self.elapsed+=max(0.,dt)
        while self.phase in ('prep','loop'):
            interval=PREP_TIME if self.phase=='prep' else sum(DISTANCES)/(4*self.speed)*LINKS[(self.pose_name,self.order()[(self.i+1)%6])][2]
            if self.elapsed+1e-10<interval: break
            self.elapsed=max(0.,self.elapsed-interval)
            if self.phase=='prep':
                _,b,c=START_ANCHORS[self.direction]; self.i=0; self.phase='loop'
                self._move(self.order()[0],b-c)
            else:
                # Complete the step at its support pose; then stand or restart.
                if self.pose_name in ('left_support','right_support') and direction!=self.direction:
                    # Stand on the planted foot: toe coordinates of the support and idle images.
                    support_toe={'left_support':126.,'right_support':140.}[self.pose_name]
                    idle_toe=120. if self.pose_name=='right_support' else 129.5
                    self.x+=self.direction*(support_toe-idle_toe)
                    self.pose_name='stand'; self.phase='idle'; self.elapsed=0.
                    if direction: self._begin(direction)
                    break
                next_i=(self.i+1)%6; next_pose=self.order()[next_i]
                a,b,_=LINKS[(self.pose_name,next_pose)]; self.i=next_i; self._move(next_pose,a-b)

