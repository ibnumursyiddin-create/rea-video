"""Second key poses for the animatic: the same camera and set as each storyboard panel, different acting.

python poses.py 1a 6a 12b --out panels [--w 1280 --samples 12]
"""
import argparse, os
import build as b

# per pose: overrides for a character or prop, "skip" for things not there yet
POSES = {
    "1a": dict(tutul=dict(loc=(-3.1, .2, .06), turn=1.0, eyes="open", mth="smile", L=(.42, -.4, .6), R=(-.4, .25, .6), lean=.05)),
    "2a": dict(batu=dict(R=(-.66, -.1, .5), mth="flat", brows=0), tutul=dict(look=(.1, -.45), mth="open")),
    "3a": dict(tutul=dict(look=(.05, -.5), brows=.2, eyes="wide", mth="open", head=(.12, 0, 0))),
    "4a": dict(tub=dict(foam=0), bottle=dict(loc=(-.78, -.12, 1.3), rot=(0, 1.0, 0)), tutul=dict(mth="smile", look=(.35, -.1)), skip=("soap", "bubbles")),
    "5a": dict(tutul=dict(loc=(0, .1, .02), eyes="open", mth="smile", look=(0, -.15), L=(.5, -.4, .95), R=(-.5, -.4, .95), head=(0, 0, 0)), skip=("suds", "bubbles")),
    "6a": dict(tub=dict(foam=1), tutul=dict(eyes="open", look=(.25, -.4), brows=-.1, mth="smile", ears=0)),
    "7a": dict(tub=dict(foam=2), tutul=dict(loc=(0, .1, .26), brows=1.0), melati=dict(loc=(2.9, .0, 1.1), mth="flat", L=(.34, -.08, .62), R=(-.34, -.08, .62)), salju=dict(beak=0, L=(.45, -.05, .4), R=(-.45, -.05, .4))),
    "8a": dict(tub=dict(loc=(-.9, 0, 0), tilt=-.05), tutul=dict(loc=(-.9, .1, .28), tilt=0, look=(.1, -.4), mth="flat", ears=.5, L=(.55, -.35, 1.1), R=(-.55, -.35, 1.1)), skip=("trail",)),
    "9a": dict(salju=dict(loc=(-2.5, -.45, .4), lean=-.3, eyes="open", L=(.6, -.2, .7), R=(-.6, -.2, .7)), melati=dict(loc=(.7, .3, .95), mth="flat", tilt=0)),
    "10a": dict(tub=dict(loc=(-1.9, .1, .12), tilt=.2), tutul=dict(loc=(-1.95, .1, .4), tilt=.2, eyes="wide", look=(.3, 0)), batu=dict(look=(-.35, 0)), skip=("suds",)),
    "10c": dict(batu=dict(eyes="shut"), tub=dict(tilt=0, loc=(-.15, .1, 0)), tutul=dict(tilt=0, loc=(-.25, .1, .26), eyes="wide", mth="flat", L=(.55, -.35, 1.1), R=(-.55, -.35, 1.1)), skip=("suds",)),
    "11a": dict(batu=dict(mth="flat", look=(-.3, .1), R=(-.66, -.1, .5)), tutul=dict(mth="open", look=(.45, -.05), brows=1.0)),
    "11c": dict(batu=dict(mth="open", brows=.4), tutul=dict(mth="smile", brows=.1, ears=0, look=(.5, 0), head=(0, .1, .12))),
    "12b": dict(tutul=dict(R=(-.66, -.2, 1.0), eyes="shut"), melati=dict(R=(-.46, -.12, 1.0), eyes="open"), salju=dict(L=(.56, -.1, .66), beak=.4), batu=dict(L=(.8, -.14, .98), eyes="shut")),
}


def apply(pose):
    skip = pose.get("skip", ()); real = {}
    def wrap(name):
        f = real[name] = getattr(b, name)
        def g(*a, **k):
            if name in pose:
                o = dict(pose[name])
                if a and "loc" in o: a = (o.pop("loc"),) + a[1:]
                if len(a) > 1 and "rot" in o: a = (a[0], o.pop("rot")) + a[2:]
                k.update(o)
            if name in skip and (name != "suds" or a[1] is None): return None
            if "soap" in skip and any(getattr(x, "name", "") == "soap" for x in a): return None
            return f(*a, **k)
        setattr(b, name, g)
    for n in ("tutul", "melati", "salju", "batu", "tub", "bottle", "suds", "bubbles", "trail", "tube", "ball"): wrap(n)
    return real


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("pose", nargs="+"); p.add_argument("--out", default="panels"); p.add_argument("--w", type=int, default=1280); p.add_argument("--samples", type=int, default=12); a = p.parse_args(); os.makedirs(a.out, exist_ok=True)
    for name in a.pose:
        b.reset(); real = apply(POSES[name]); view = b.panel(int(name[:-1]))
        for k, f in real.items(): setattr(b, k, f)
        b.render(f"{a.out}/pose_{name}.png", view, a)
