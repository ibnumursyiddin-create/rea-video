"""Storyboard texts of the gentle cut: the earlier texts, with the calmer moments described anew."""
import importlib
def load(e):
    old=importlib.import_module({1:'pdata'}.get(e,f'pdata_e{e}')).Q; p=importlib.import_module(f'plan_s{e}'); Q={k:(NEW[e][k] if k in NEW[e] else old[k]) for k in p.S}; L=p.L
    return [(p.LEN[n],*Q[n][:3],[("All" if L[k][0]=="Semua" else L[k][0],L[k][3] or L[k][1],L[k][2]) for k,_,_ in p.SAY[n]],Q[n][3],Q[n][4]) for n in p.S],p.O
B="Music box"
NEW={1:dict(
 trot=("A bathtub!","Munchkin trots in, spots the tub under the Rainbow Tree and lights up.","Wide, dissolving to medium.","Soft steps, music box","Munchkin trots into the garden from the left, stops, and lights up in delight at an empty round wooden tub with a blue soap bottle beside it"),
 idea=("The idea","Munchkin rubs both paws together, ears down, eyes on the soap.","Close-up on Munchkin and the bottle.","Music box, very quiet","Close-up of Munchkin rubbing both paws together and looking at the blue soap bottle"),
 swell=("There is more of it","Foam climbs slowly over the rim. Munchkin watches, curious and pleased.","Same framing as the bath, so the foam is the only change.","Soft bubbles","White foam rises slowly over the rim of a wooden tub; Munchkin watches it with a curious smile"),
 peak=("Foam mountain","Munchkin rises on a hill of foam, beaming. Giggleblossom sets Chillybean straight.","Wide, low. The hill fills the centre.","A slow breath of air, tiny pops","A soft hill of white foam covers the tub with Munchkin's happy head on top; Chillybean, Pebblepuff, Splashyfin, Sparklebug and Giggleblossom watch in wonder"),
 snow=("Snow!","Chillybean thinks winter has come early.","Medium, low.","Little bells","Chillybean stands on a carpet of white foam while flakes of foam float down all around"),
 slide=("The tub drifts off","The tub glides away over the soapy grass like a little boat.","Low side angle, moving with the tub.","A soft, long whoosh","A foamy wooden tub glides slowly across the grass with Munchkin smiling inside, leaving a trail of foam"),
 ride=("Slide along","Chillybean slides down the foam trail. Splashyfin floats beside.","Slow tracking, medium-wide.","Gentle air, a happy line","Chillybean belly-slides slowly along a trail of white foam; Splashyfin floats beside"),
 roll=("I am coming","Pebblepuff says it calmly, curls up and rolls along.","Medium, then slow tracking.","Low, soft rolling","Pebblepuff smiles calmly, curls into a ball and rolls gently across the grass"),
 bonk=("Soft as a pillow","The tub nudges Pebblepuff and stops. Puffs of foam float up.","Medium side-on. The camera stops with the tub.","One soft thump, tiny pops","A foamy wooden tub gently nudges Pebblepuff and stops; puffs of foam float up into the air")),
2:dict(
 fly=("Off to call everyone","Giggleblossom floats away. Nobody is watching the pie.","Medium, she drifts to the right.","A soft whoosh","Giggleblossom hovers on a puff of cloud, talks happily, then floats off to the right"),
 count=("One, two, ten","Munchkin tries counting. Three numbers are plenty.","Medium close. Slow push in.",B,"Munchkin looks closely at a steaming pie and lifts one paw as if counting"),
 bit=("Just a little","Nobody is looking now.","Close-up on Munchkin.","Music box, quieter","Munchkin looks sideways with a small smile beside a steaming pie"),
 reach=("Closer","One paw creeps towards the crust. No words.","Slow push in to the paw.","Almost silent","Munchkin slowly reaches one paw towards a steaming pie"),
 ouch=("That was hot","The crust is still hot. Munchkin sits down and holds the paw.","Medium. A slow dissolve instead of a jump.","A breath of air, soft and slow music","Munchkin sits on the grass and holds one paw with a small frown"),
 hurt=("My paw hurts a little","It only hurts a little, but it does hurt.","Medium. Slow push in.","Slow music box","Munchkin sits on the grass and looks at one sore paw with sad eyes"),
 roll=("Waiting is a game","Pebblepuff rolls, Chillybean slides, Sparklebug floats above.","Slow tracking, medium-wide.","Low, soft rolling","Pebblepuff rolls slowly like a ball across the grass, Chillybean slides beside, Sparklebug flies above"),
 play=("Bubble time","Splashyfin blows bubbles and everyone forgets the clock.","Wide, eye level.","Tiny pops","Munchkin walks among bubbles, Splashyfin blows a big rainbow bubble, Giggleblossom laughs")),
3:dict(
 tempt=("Only a little one","Nobody is looking.","Close-up, the scarf end hanging into frame.","Music box, very quiet","Munchkin rubs both paws together; the end of a knitted scarf and one loose thread hang nearby"),
 pull=("Tug","One paw, one slow tug. The scarf gets shorter. No words.","Same close-up. Hold.","Three soft plucks","Munchkin slowly pulls a red and white thread and the knitted scarf above gets shorter"),
 runy=("Off we go","Munchkin trots off with the yarn. There is always more of it.","Slow tracking, medium-wide.","Soft steps, music box","Munchkin trots through the village trailing a long red and white yarn"),
 tickle=("Why does it tickle?","Chillybean giggles. The scarf is getting shorter.","Medium. Slow push in.","A light rustle","Chillybean sways and smiles while the striped scarf unravels into a long yarn"),
 around=("Round the village","Past the houses and past the tree, and the yarn goes along.","Wide, still.","Soft steps","Munchkin walks through the village; red and white yarn winds around cottages and a giant tree"),
 stuck=("Stuck","Splashyfin floats by and gets wrapped up like a present.","Medium.","Soft plucks, small bubbles","Splashyfin is wrapped in red and white yarn"),
 web=("What a tangle","The whole village is one big web, with Munchkin in the middle.","Wide. Slow push in.","Music box, quieter","Munchkin sits in a village covered in red and white yarn; Giggleblossom, Splashyfin and Pebblepuff are wrapped in it"),
 bare=("Where is my scarf?","The last stitch slips away.","Medium. Slow push in.","A breath of air, slow music","Chillybean without a scarf looks down as the last bit of yarn slips away"),
 cold=("A bit chilly","Without a scarf even a sunny day is chilly.","Medium close.","Soft wind","Chillybean without a scarf stands quietly while small snowflakes drift past"),
 wind=("Best winder in the village","Pebblepuff curls up and rolls, and the yarn winds itself on.","Slow tracking, medium-wide.","Low, soft rolling","Pebblepuff rolls slowly through the village while yarn winds around the round body; Munchkin walks behind and Sparklebug flies above"),
 warm=("Warm again","Chillybean sways with joy.","Medium. Slow push in.","Twinkles","Chillybean sways with joy in the striped scarf, small sparkles around")),
4:dict(
 runh=("Where to hide?","Munchkin trots through the village and looks around.","Slow tracking, medium.","Soft steps","Munchkin trots through the village, looking around"),
 tub=("In the tub","Splashyfin slips into the bathtub from Episode 1.","Medium.","A small, soft splash","Splashyfin slips into a round wooden bathtub full of water"),
 ballh=("Behind the ball","Chillybean slides in behind the yarn ball from Episode 3.","Medium.","A soft whoosh","Chillybean slides up to a big ball of red and white yarn"),
 tree=("Up in the leaves","Sparklebug floats into the Rainbow Tree. The lights still show.","Medium, high.","Rustling leaves","Sparklebug floats up into the leaves of a giant rainbow tree and hides, two glowing lights still visible"),
 idea=("The best place","Munchkin spots Pebblepuff, big, round and fast asleep.","Medium two-shot.","Music box, a small snore","Munchkin looks at Pebblepuff, who is asleep with eyes closed"),
 squeeze=("Move over","Munchkin settles in behind and leans a little.","Medium. Slow push in.","A small snore","Munchkin peeks out from behind Pebblepuff, who sleeps with eyes closed"),
 cheer=("Nobody found me","Munchkin is so happy that Pebblepuff opens one sleepy eye.","Medium. Still.",B,"Munchkin beams and bounces softly behind Pebblepuff, who wakes up with half-closed eyes"),
 wake=("Oh, it is noisy","Pebblepuff wakes up, surprised.","Medium close.","One soft thump","Pebblepuff looks up with wide eyes and a small round mouth"),
 rollp=("Rolling along","Half asleep, Pebblepuff topples over and rolls slowly away.","Slow tracking, medium-wide.","Low, soft rolling","Pebblepuff rolls slowly like a ball through the village, followed by Munchkin and Giggleblossom"),
 bubble=("Bubble cushion","Splashyfin blows a big bubble and catches Pebblepuff softly.","Medium-wide.","A long breath, twinkle","Splashyfin blows a giant bubble; Pebblepuff floats inside it with sleepy half-closed eyes"),
 sorry=("Too loud","Munchkin owns up. Pebblepuff is not angry, only sleepy.","Medium two-shot. Still, let the faces work.","Slow music box","Munchkin apologises on the grass; Pebblepuff looks on with sleepy eyes"),
 fresh=("Good as new","Pebblepuff wakes up happy and ready to play.","Medium. Slow push in.","Twinkles","Pebblepuff sways with joy in the morning light, small sparkles around"))}
# sound notes of shots whose picture text stays the same, matched to the calm soundtrack
SND={1:dict(berry="Music box",sticky="Music box",rule="Music box, quieter",drop="A single soft plink",pour="Three soft glugs, bubbles",bath="Music box, bubble pops",snow="Music box",lost="Soft twinkles, a breath of air",ride="Gentle air",sorry="Slow music box, a twinkle",clean="Bubble pops, a twinkle",again="A single plink, then soft pops",enough="Music box, bubble pops",bye="Music box, bubble pops"),
2:dict(baked="Twinkle",told="Music box",sniff="Twinkle",found="Soft steps",must="Music box, slower",ask="Twinkle",check="Music box",water="Running water, soft bubbles",sorry="Slow music box",gone="Twinkle",ready="Music box",eat="Soft pops, a twinkle",bye="Music box, a twinkle"),
3:dict(proud="Twinkle, music box",spot="Soft steps",rule="Music box",long="Small pops",follow="Twinkle",oh="Slow music box",sorry="Slow music box, a twinkle",gather="Music box",big="Twinkle",knit="Soft clicks, a twinkle",ask="Twinkle",bye="Music box, a twinkle"),
4:dict(hide="Twinkle",find1="Twinkle",find2="Twinkle",find3="Twinkle",quiet="Music box, very quiet",tiptoe="One soft note a step, a small snore",blanket="A breath of air, a small snore",dim="A few twinkles, a small snore",sleepy="A yawn, a small snore",bye="Music box, a twinkle")}
_load=load
def load(e):
    p=importlib.import_module(f'plan_s{e}'); P,o=_load(e); return [(*r[:5],SND[e].get(n,r[5]),r[6]) for n,r in zip(p.S,P)],o
