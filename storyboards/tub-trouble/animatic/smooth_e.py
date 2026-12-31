"""smooth.py's 48 fps engine for Episodes 2-4: set EP in the environment."""
import os; EP=os.environ['EP']; exec(open('smooth_s.py').read())
WALK=(25,58) if not os.path.exists('walk.txt') else tuple(int(v) for v in open('walk.txt').read().split())
exec(open('help_e.py').read()); SWT={}; exec(open(f'shots_se{EP}.py').read()); N3=[n for n,_,_ in SHOTS]
def shot(n,t):
    f=SH3[N3.index(n)]; T=SWT.get(n); V=.3
    if T is None or abs(t-T)>=V: newframe(); return f(t,LEN[n],SAY[n]).im
    newframe(); SIDE[0]=0; a=f(t,LEN[n],SAY[n]).im; k=dict(CNT); SIDE[0]=1; b=f(t,LEN[n],SAY[n]).im; SIDE[0]=None; w=ez((t-T+V)/(2*V)); return a*(1-w)+b*w
