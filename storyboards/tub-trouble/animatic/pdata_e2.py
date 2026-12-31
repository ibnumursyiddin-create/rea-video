import sys; sys.path.insert(0,'.')
from plan_e2 import *
Q=dict(
baked=("Fresh pie","Giggleblossom shows Pebblepuff the pie she has baked. It is still steaming.","Wide, eye level. Slow push in.","Soft bell, faint sizzle","A steaming berry pie on a wooden picnic table under the Rainbow Tree, Giggleblossom hovering on the left, Pebblepuff on the right"),
told=("Wait for it","Pebblepuff gives the rule, right beside the pie.","Medium. Still.","Faint sizzle","Pebblepuff stands beside a steaming berry pie on a wooden table and speaks calmly"),
fly=("Off to call everyone","Giggleblossom flies away. Nobody is watching the pie.","Medium, she leaves frame right.","Whoosh","Giggleblossom hovers on a puff of cloud, talks happily, then flies off to the right"),
sniff=("What is that smell?","The smell drifts through the forest and finds Munchkin.","Medium. Slow push in.","Two sniffs, a twinkle","Munchkin sits in the forest, looks up and sniffs as a ribbon of steam drifts past"),
found=("A pie!","Munchkin trots in and stops dead at the table.","Wide, eye level.","Quick steps, a pop","Munchkin trots up to a wooden picnic table with a steaming berry pie on it and lights up"),
smell=("So good","Both paws on the table, nose in the steam.","Medium. Slow push in.","A long sniff","Munchkin leans on the table with both paws and smells a steaming berry pie with delight"),
want=("I want some!","Munchkin can hardly stand still.","Medium close.","Small squeak","Munchkin beams at the berry pie, excited"),
must=("But the rule","Munchkin remembers what Pebblepuff said and holds both paws back.","Medium. A thought bubble pops up.","Two pops, music slows","Munchkin rubs both paws together beside a steaming pie, a thought bubble shows Pebblepuff"),
ask=("What are you doing?","Sparklebug flies in and finds Munchkin staring at a pie.","Medium.","A clock starts to tick","Sparklebug hovers beside Munchkin, who leans on the table and stares at a steaming pie"),
count=("One, two, ten!","Munchkin tries counting. Three numbers are plenty.","Medium close. Slow push in.","Tick, tock","Munchkin looks closely at a steaming pie and lifts one paw as if counting"),
check=("Is it cool yet?","Chillybean asks. Splashyfin looks at the steam and says no.","Medium two-shot beside the pie.","Hops, small bubbles","Chillybean waves both flippers and Splashyfin floats beside a steaming pie"),
bit=("Just a little","Nobody is looking now. The sly face comes out.","Close-up on Munchkin.","Sly marimba","Munchkin looks sideways with a sly smile beside a steaming pie"),
reach=("Closer","One paw creeps towards the crust. No words, only ticking.","Slow push in to the paw.","Ticks that climb in pitch","Munchkin slowly reaches one paw towards a steaming pie"),
ouch=("Ouch!","The crust is hot. Munchkin jumps back.","Medium. A quick shake.","Bonk, a rising yelp, sizzle","Munchkin jumps back from the steaming pie with wide eyes and both paws up"),
hurt=("My paw hurts","Munchkin sits down on the grass and holds the sore paw.","Medium. Slow push in.","Music returns, small and sad","Munchkin sits on the grass and holds a sore paw with sad eyes"),
okay=("Are you all right?","Chillybean comes running. The first question is not about the pie.","Medium two-shot.","Four quick steps","Chillybean hurries up to Munchkin, who sits on the grass holding a sore paw"),
water=("Cool water first","Splashyfin sprays cool water on the paw.","Medium two-shot. Still.","Running water, a twinkle","Splashyfin blows a gentle stream of cool water onto the sore paw of Munchkin"),
sorry=("I could not wait","Munchkin owns up. Pebblepuff does not scold, just offers to wait together.","Medium two-shot. Still, let the faces work.","Solo ukulele","Munchkin apologises with folded paws; Pebblepuff smiles and answers calmly"),
roll=("Waiting is a game","Pebblepuff rolls, Chillybean slides, Sparklebug cheers.","Tracking, medium-wide.","Stony rumble, theme at full speed","Pebblepuff rolls like a ball across the grass, Chillybean slides beside, Sparklebug flies above"),
play=("Bubble time","Splashyfin blows a giant bubble and everyone forgets the clock.","Wide, eye level.","A stream of pops","Munchkin plays among bubbles, Splashyfin blows a giant rainbow bubble, Giggleblossom laughs"),
gone=("The steam is gone","Giggleblossom looks at the pie. The last bit of steam fades.","Medium close on the pie.","Soft whoosh, twinkle","Giggleblossom looks at a berry pie as its last steam fades away"),
ready=("Time to eat","Pebblepuff says the words everybody has waited for.","Medium.","Two bells","Pebblepuff hops with joy beside a cool berry pie, Sparklebug above"),
eat=("So yummy!","All six share the pie.","Wide, eye level.","Happy munching","Munchkin, Giggleblossom, Sparklebug, Splashyfin, Chillybean and Pebblepuff share a berry pie around a picnic table"),
lesson=("Better when you wait","Munchkin says what the wait was worth.","Medium two-shot.","Twinkle","Munchkin holds a plate with a slice of pie and waves; Pebblepuff smiles"),
bye=("Wave goodbye","All six wave from the table.","Wide. Slow pull back.","Theme tag","Munchkin, Giggleblossom, Sparklebug, Splashyfin, Chillybean and Pebblepuff wave goodbye around a picnic table with a berry pie"))
P=[(LEN[n],Q[n][0],Q[n][1],Q[n][2],[("All" if L[k][0]=="Semua" else L[k][0],L[k][3] or L[k][1],L[k][2]) for k,_,_ in SAY[n]],Q[n][3],Q[n][4]) for n in S]
