import sys,os,pickle;sys.path[:0]=['/home/claude/w/cform2','/home/claude/w/cform','/home/claude/w/cosmicforms']
src=open('/home/claude/w/cform/inst.py').read();src=src[:src.index("if __name__=='__main__'")].replace('VOLTARIS','ASTRORAY').replace('Voltaris','Astroray').replace('voltaris','astroray')
exec(src)
from sheet2 import SHP as SH2
R2,B2,O2=pickle.load(open('/home/claude/w/cform2/fb.pkl','rb'))
N=['kindrake','murklume','loomi','synarel','fizli','arcore'];NMX=dict(kindrake='Stardrake',murklume='Eclume',loomi='Astromi',synarel='Galarel',fizli='Pulsli',arcore='Quasarc')
ALL=[(n,'c',NMX[n]) for n in N];NN=[a[2] for a in ALL];F={(n,'c'):R2[n][0] for n in N};P={(n,'c'):R2[n][1] for n in N};B={(n,'c'):B2[n] for n in N};O={(n,'c'):O2[n] for n in N};SHP={(n,'c'):SH2[n] for n in N}
def frame2(z,n,v):                                     # the middle breathes, the loose pieces ride up
    l,k=nd.label(z>0,np.ones((3,3)));s=np.bincount(l.ravel());s[0]=0;main=l==s.argmax()
    if n in('fizli','arcore'):o=np.zeros_like(z);o[:-1]=z[1:];return o if not z[0].any() else z
    b=np.where(main,z,0);ys=np.nonzero(b.any(1))[0];c=ys[0]+int((ys[-1]-ys[0])*.72);o=b.copy();o[ys[0]+1:c+1]=b[ys[0]:c];o[ys[0]]=0
    for i in range(1,k+1):
        if i==s.argmax():continue
        yy,xx=np.nonzero(l==i);d=-1 if yy.min()>0 else 1
        if yy.max()+d>63:d=-1
        q=o[yy+d,xx]==0;o[(yy+d)[q],xx[q]]=z[yy[q],xx[q]]
    return o
_a=art
def art():
    global N
    _N=N;N=['bird','shroom','gecko','hare','rock','ray'];
    try:pass
    finally:N=_N
    _a()
CRY=dict(kindrake=('charmander','swablu',1.1),murklume=('misdreavus','duskull',1.05),loomi=('ralts','chingling',1.0),synarel=('kirlia','mismagius',.95),fizli=('magnemite','klink',1.1),arcore=('magneton','klang',.95))
def cries():
    D=R_+'sound/direct_sound_samples/cries/'
    def rd(m):
        m=m if os.path.exists(D+m+'.wav') else 'jigglypuff';w=wave.open(D+m+'.wav');return (np.frombuffer(w.readframes(w.getnframes()),np.uint8).astype(float)-128)/128,w.getframerate()
    for n,v,nm in ALL:
        m1,m2,sp=CRY[n];a,ra=rd(m1);b,rb=rd(m2);sp*=.9;T=min(1.5,max(.4,min(len(a)/ra/sp,len(b)/rb/sp*1.2)))+.22;t=np.arange(int(T*13379))/13379
        g=lambda s,r,k:np.interp(t*r*k,np.arange(len(s)),s,right=0);x=.7*g(a,ra,sp)+.4*g(b,rb,sp*1.02);f=dict(kindrake=150,murklume=300,loomi=480,synarel=390,fizli=220,arcore=140)[n]
        x=.6*x+.5*x*np.sin(2*np.pi*f*t*(1+.25*t));e=int(.11*13379);y=x.copy();y[e:]+=.45*x[:-e];y[2*e:]+=.2*x[:-2*e];x=y;x*=np.minimum(1,np.minimum(t/.008,(t[-1]-t)/.1));x=x/np.abs(x).max()*.9
        w=wave.open(D+nm.lower()+'.wav','wb');w.setparams((1,1,13379,0,'NONE',''));w.writeframes((x*127+128).round().clip(0,255).astype(np.uint8).tobytes());w.close()
X=lambda *st,**k:dict(st=st,**k)
D={'Stardrake':X(60,75,60,90,95,70,h=6,w=70,cat='Star Hatch',a=('LEVITATE',),ty='TYPE_COSMIC, TYPE_FIRE',ev='SpAttack',bc='PURPLE',eg='DRAGON',te='Charizard',tr='FOOT',d=('Its flame went out inside a rift and lit','again as a tiny star. The panes on its','back are pieces of another sky.')),
'Eclume':X(60,50,65,70,105,100,h=5,w=6,cat='Eclipse',a=('CURSED_BODY',),ty='TYPE_COSMIC, TYPE_GHOST',ev='SpDefense',bc='PURPLE',eg='AMORPHOUS',te='Gengar',tr='NONE',d=('A crescent follows it everywhere, even','indoors. When the two line up, every lamp','in the house goes dim.')),
'Astromi':X(50,35,45,65,85,60,h=4,w=20,cat='Third Eye',a=('MAGIC_GUARD',),ty='TYPE_COSMIC, TYPE_PSYCHIC',ev='SpAttack',bc='PURPLE',eg='FAIRY',te='Gardevoir',tr='NONE',d=('The eye on its forehead opened when it','saw the space between worlds. It has not','blinked since.')),
'Galarel':X(70,45,65,85,115,85,h=10,w=95,cat='Two Galaxy',a=('MAGIC_GUARD',),ty='TYPE_COSMIC, TYPE_PSYCHIC',ev='SpAttack',bc='PURPLE',eg='FAIRY',te='Gardevoir',tr='NONE',d=('A galaxy turns inside each wing. Star','watchers say one of them is ours, and','the other is somewhere it calls home.')),
'Pulsli':X(45,50,70,75,70,50,h=3,w=90,cat='Pulsar',a=('STATIC',),ty='TYPE_COSMIC, TYPE_ELECTRIC',ev='Speed',bc='BLUE',eg='MINERAL',te='Magnezone',tr='NONE',d=('Four blades of light spin around a cracked','black stone. It ticks so evenly that ship','crews set their clocks by it.')),
'Quasarc':X(65,65,95,95,105,70,h=11,w=520,cat='Quasar',a=('STATIC',),ty='TYPE_COSMIC, TYPE_ELECTRIC',ev='SpAttack',bc='BLUE',eg='MINERAL',te='Magnezone',tr='NONE',d=('Its blades sweep into a spiral when it is','excited. Seen from far away at night, it','is easily mistaken for a star.'))}
LVX=dict(kindrake=[(1,'SCRATCH'),(1,'LEER'),(6,'EMBER'),(10,'BITE'),(14,'NEBULA_SPARK'),(19,'DRAGON_BREATH'),(24,'FLAME_CHARGE'),(30,'COSMIC_POWER'),(36,'DRAGON_CLAW'),(42,'RIFT_PULSE'),(48,'FLAMETHROWER'),(54,'DRAGON_DANCE')],
murklume=[(1,'ASTONISH'),(1,'DISARMING_VOICE'),(7,'CONFUSE_RAY'),(11,'WILL_O_WISP'),(14,'NEBULA_SPARK'),(20,'HEX'),(25,'MOONLIGHT'),(31,'SHADOW_BALL'),(37,'COSMIC_VEIL'),(44,'RIFT_PULSE'),(50,'MOONBLAST')],
loomi=[(1,'CONFUSION'),(1,'GROWL'),(6,'HYPNOSIS'),(11,'NEBULA_SPARK'),(15,'PSYBEAM'),(21,'SWIFT'),(26,'CALM_MIND'),(32,'COSMIC_POWER'),(38,'PSYCHIC'),(44,'RIFT_PULSE'),(50,'MOONBLAST')],
fizli=[(1,'THUNDER_SHOCK'),(1,'TACKLE'),(6,'THUNDER_WAVE'),(10,'METAL_SOUND'),(14,'NEBULA_SPARK'),(18,'SPARK'),(24,'CHARGE'),(30,'COSMIC_VEIL'),(36,'THUNDERBOLT'),(43,'RIFT_PULSE'),(50,'AGILITY')])
def learn(n,v):return LVX[{'synarel':'loomi','arcore':'fizli'}.get(n,n)]
m_=src[src.index('def main():'):].replace("AN=dict(","AN=dict(kindrake=('ANIM_V_SQUISH_AND_BOUNCE','BACK_ANIM_H_SLIDE'),murklume=('ANIM_RISING_WOBBLE','BACK_ANIM_H_SLIDE'),loomi=('ANIM_RISING_WOBBLE','BACK_ANIM_V_STRETCH'),synarel=('ANIM_RISING_WOBBLE','BACK_ANIM_V_STRETCH'),fizli=('ANIM_RISING_WOBBLE','BACK_ANIM_H_VIBRATE'),arcore=('ANIM_RISING_WOBBLE','BACK_ANIM_H_VIBRATE'),").replace("fl=n in('rock','ray')","fl=n!='kindrake'").replace("if n=='rock' else","if n in('fizli','arcore') else")
exec(m_)
def art():
    for n,v,nm in ALL:
        d=R_+'graphics/pokemon/'+nm.lower();os.makedirs(d,exist_ok=True);p=[(160,203,140)]+[tuple(c) for c in P[n,v]];sp=[(160,203,140)]+[tuple(c) for c in SHP[n,v]];z=F[n,v]
        save_(np.vstack([z,frame2(z,n,v)]),p,d+'/anim_front.png');save_(B[n,v],p,d+'/back.png');save_(O[n,v],p,d+'/overworld.png')
        for a in('normal','overworld_normal'):wpal(p,f'{d}/{a}.pal')
        for a in('shiny','overworld_shiny'):wpal(sp,f'{d}/{a}.pal')
        f=O[n,v][:,:64];q0=np.vstack([[0,0,0],P[n,v]]).astype(float);cnt=np.bincount(f.ravel(),minlength=16)[1:].astype(float);best=None
        for k in range(8):
            q=np.array(IP[k],float);D_=((q0[1:,None]-q[None,1:])**2*np.array([1.4,2,1.4])).sum(2);e=(D_.min(1)**.5*cnt).sum()
            if best is None or e<best[0]:best=(e,k,np.r_[0,D_.argmin(1)+1])
        ICB[n,v]=best[1];z=best[2][f];save_(np.vstack([z[:,:32],z[:,32:]]),IP[best[1]],d+'/icon.png')
        open(d+'/footprint.png','wb').write(open(R_+f'graphics/pokemon/{n}/footprint.png','rb').read())
art();cries()
if 'art' not in sys.argv:
    main()
    p='src/data/pokemon/species_info/multiverse_families.h';s=open(R_+p).read()
    for a,b,l in(('Astromi','GALAREL',22),('Pulsli','QUASARC',20)):
        t=re.search(r'        \.levelUpLearnset = s'+a+r'LevelUpLearnset,\n        \.teachableLearnset = \w+,\n',s);s=s.replace(t[0],t[0]+f'        .evolutions = EVOLUTION({{EVO_LEVEL, {l}, SPECIES_{b}}}),\n')
    for a in('GALAREL','QUASARC'):
        i=s.index(f'    [SPECIES_{a}] =');s=s[:i]+s[i:].replace('.expYield = 155','.expYield = 175',1).replace('.catchRate = 75','.catchRate = 60',1)
    open(R_+p,'w').write(s)
    p='src/pokedex.c';s=open(R_+p).read();s=s.replace('NATIONAL_DEX_RIFTCAIRN, NATIONAL_DEX_ASTRORAY,\n','NATIONAL_DEX_RIFTCAIRN, NATIONAL_DEX_ASTRORAY,\n        NATIONAL_DEX_STARDRAKE, NATIONAL_DEX_ECLUME, NATIONAL_DEX_ASTROMI,\n        NATIONAL_DEX_GALAREL, NATIONAL_DEX_PULSLI, NATIONAL_DEX_QUASARC,\n');open(R_+p,'w').write(s)
Z=2;W=Image.new('RGB',(64*Z*6+20,6*66*Z),(160,203,140))
for i,(n,v,nm) in enumerate(ALL):
    f=np.array(Image.open(R_+f'graphics/pokemon/{nm.lower()}/anim_front.png'));ic=Image.open(R_+f'graphics/pokemon/{nm.lower()}/icon.png')
    for j,(z,p) in enumerate(((f[:64],P[n,v]),(f[64:],P[n,v]),(B[n,v],P[n,v]),(f[:64],SHP[n,v]),(B[n,v],SHP[n,v]))):
        a=np.full((64,64,3),(160,203,140),np.uint8);a[z>0]=np.asarray(p)[z[z>0]-1];W.paste(Image.fromarray(a).resize((64*Z,64*Z),0),(j*64*Z,i*66*Z))
    a=np.array(ic);p=np.array(ic.getpalette()[:48]).reshape(-1,3);r=np.full(a.shape+(3,),(160,203,140),np.uint8);r[a>0]=p[a[a>0]];W.paste(Image.fromarray(r).resize((64,128),0),(5*64*Z+30,i*66*Z))
W.save('/tmp/fr/in1.png')
