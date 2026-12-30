import re,json,numpy as np
R='/home/claude/repo/'
def ed(p,*subs):
    s=open(R+p).read()
    for a,b in subs:
        assert s.count(a)>=1,(p,a);s=s.replace(a,b,1)
    open(R+p,'w').write(s)
ed('src/overworld.c',('    UpdateMapAmbience();\n','    UpdateMapAmbience();\n    NeonDelivery_Update();\n'),('#include "multiverse_ambient.h"\n','#include "multiverse_ambient.h"\n#include "neon_delivery.h"\n'))
ed('data/specials.inc',('	def_special CheckAddCoins','	def_special CheckAddCoins\n	def_special NeonDelivery_Start\n	def_special NeonDelivery_HandOver\n	def_special NeonDelivery_Pay'))
ed('include/constants/vars.h',('#define VAR_UNUSED_0x4083                                0x4083 // Unused Var','#define VAR_NEON_DELIVERY                                0x4083 // Sky Delivery job, see src/neon_delivery.c'))
F='Unused Flag'
ed('include/constants/flags.h',*[(f'#define FLAG_UNUSED_0x04{q}    0x4{q} // {F}',f'#define {n} 0x4{q}') for q,n in zip('ABCDE',('FLAG_ARENA_PRIZE_1','FLAG_ARENA_PRIZE_2','FLAG_ARENA_PRIZE_3','FLAG_NO_WHITEOUT','FLAG_DELIVERY_FIRST_PAY'))])
ed('include/config/battle.h',('#define B_FLAG_NO_WHITEOUT          0 ','#define B_FLAG_NO_WHITEOUT          FLAG_NO_WHITEOUT '))
ed('src/battle_setup.c',('mapLayoutId == LAYOUT_NEON_CITY_GYM)','mapLayoutId == LAYOUT_NEON_CITY_GYM || gMapHeader.mapLayoutId == LAYOUT_NEON_CITY_ARENA)'))
al=[('BRENDEN','ARENA_NOVICE_1'),('LAURA','ARENA_NOVICE_2'),('LILITH','ARENA_NOVICE_3'),('CRISTIAN','ARENA_PRO_1'),('JOCELYN','ARENA_PRO_2'),('TAKAO','ARENA_PRO_3'),('JOSH','ARENA_STAR_1'),('TOMMY','ARENA_STAR_2'),('MARC','ARENA_STAR_3')]
ed('include/constants/opponents.h',('#define TRAINER_DRESCO_JETT           858','// Neon City Battle Arena, in the slots of the unreachable Dewford and Rustboro Gyms\n'+''.join(f'#define TRAINER_{b:<22}TRAINER_{a}\n' for a,b in al)+'\n#define TRAINER_DRESCO_JETT           858'))
def tr(name,cl,g,mu,iv,L,ai='Check Bad Move / Try To Faint'):
    return f'Name: {name}\nClass: {cl}\nPic: {cl}\nGender: {g}\nMusic: {mu}\nDouble Battle: No\nAI: {ai}\n'+''.join(f'\n{sp}\nLevel: {lv}\nIVs: '+' / '.join(f'{iv} {q}' for q in('HP','Atk','Def','SpA','SpD','Spe'))+'\n' for sp,lv in L)
S=' / Check Viability';A='Check Bad Move / Try To Faint'+S
N=dict(BRENDEN=tr('TOBI','Youngster','Male','Male',8,[('Rattata',14),('Skitwren',15)]),LAURA=tr('MINA','Lass','Female','Girl',8,[('Oddish',15),('Thistlop',16)]),LILITH=tr('REED','Camper','Male','Male',8,[('Poliwag',15),('Growlithe',16),('Gecurl',17)]),
CRISTIAN=tr('BRON','Black Belt','Male','Intense',14,[('Machoke',25),('Hitmonchan',26)]),JOCELYN=tr('CELIA','Beauty','Female','Female',14,[('Roselia',25),('Kirlia',26),('Milotic',26)]),TAKAO=tr('OMAR','Expert','Male','Intense',14,[('Lairon',26),('Haunter',26),('Riftcairn',28)],A),
JOSH=tr('HUGO','Gentleman','Male','Rich',22,[('Persian',36),('Manectric',37),('Arcanine',38)],A),TOMMY=tr('SABLE','Hex Maniac','Female','Suspicious',22,[('Mismagius',37),('Gardevoir',38),('Requilume',39)],A),MARC=tr('ZANE','Cooltrainer','Male','Cool',26,[('Gyarados',38),('Metang',39),('Astroray',40),('Dragonair',40)],A))
s=open(R+'src/data/trainers.party').read()
for k,v in N.items():
    if k=='TAKAO':v=v.replace('Pic: Expert','Pic: Expert M')
    if k=='MARC':v=v.replace('Pic: Cooltrainer','Pic: Cooltrainer M')
    s,c=re.subn(r'(=== TRAINER_'+k+r' ===\n).*?(?=\n=== )',lambda m:m[1]+v,s,count=1,flags=re.S);assert c==1
open(R+'src/data/trainers.party','w').write(s)
# ---- arena scripts
P='NeonArena_'
def T(n,*l):return f'{P}Text{n}:\n'+''.join(f'\t.string "{x}"\n' for x in l)+'\n'
gfx=dict(NOVICE=('YOUNGSTER','LASS','CAMPER'),PRO=('BLACK_BELT','BEAUTY','EXPERT_M'),STAR=('GENTLEMAN','HEX_MANIAC','COOLTRAINER_M'))
say=dict(NOVICE=(('I practiced all week for this!$',),('The crowd is so loud! I love it!$',),('Last round! Make it count!$',)),PRO=(('Bow first. Then we fight.$',),('Smile! They\'re all watching.$',),('I\'ve stood here for forty years.\\n','Show me something new.$')),STAR=(('A polite warning: I don\'t lose.$',),('Your shadow is shaking…$',),('They came to see me win.\\n','Sorry in advance!$')))
lose=dict(NOVICE=('Aw, man!','You got me!','What a match!'),PRO=('Solid as rock…','Oh, my hair!','Something new, indeed!'),STAR=('How impolite!','The spirits like you…','They\'re cheering for you!'))
sc=f'''NeonCity_Arena_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, {P}OnTransition
	.byte 0

{P}OnTransition:
	setflag FLAG_TEMP_11
	end

{P}Desk::
	lock
	faceplayer
	msgbox {P}TextWelcome, MSGBOX_DEFAULT
	goto_if_unset FLAG_BADGE02_GET, {P}ChooseTwo
	dynmultichoice 16, 1, FALSE, 4, 0, DYN_MULTICHOICE_CB_NONE, {P}OptNovice, {P}OptPro, {P}OptStar, {P}OptNo
	switch VAR_RESULT
	case 0, {P}NOVICE
	case 1, {P}PRO
	case 2, {P}STAR
	goto {P}Later

{P}ChooseTwo:
	dynmultichoice 16, 3, FALSE, 3, 0, DYN_MULTICHOICE_CB_NONE, {P}OptNovice, {P}OptPro, {P}OptNo
	switch VAR_RESULT
	case 0, {P}NOVICE
	case 1, {P}PRO
	goto {P}Later

{P}Later:
	msgbox {P}TextLater, MSGBOX_DEFAULT
	release
	end

{P}WalkIn:
	msgbox {P}TextGo, MSGBOX_DEFAULT
	closemessage
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	hidefollower
	applymovement LOCALID_PLAYER, {P}Move_ToRing
	waitmovement 0
	setflag FLAG_NO_WHITEOUT
	return

{P}RivalIn:
	playse SE_DOOR
	addobject LOCALID_ARENA_RIVAL
	applymovement LOCALID_ARENA_RIVAL, {P}Move_RivalIn
	waitmovement 0
	return

{P}RivalOut:
	playse SE_APPLAUSE
	applymovement LOCALID_ARENA_RIVAL, {P}Move_RivalOut
	waitmovement 0
	removeobject LOCALID_ARENA_RIVAL
	return

{P}Lost:
	clearflag FLAG_NO_WHITEOUT
	special HealPlayerParty
	msgbox {P}TextLost, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, {P}Move_Back
	applymovement LOCALID_ARENA_RIVAL, {P}Move_RivalOut
	waitmovement 0
	removeobject LOCALID_ARENA_RIVAL
	releaseall
	end

'''
prize=dict(NOVICE=('ITEM_SILK_SCARF',500,1),PRO=('ITEM_SCOPE_LENS',1500,2),STAR=('ITEM_LIFE_ORB',4000,3))
for c in('NOVICE','PRO','STAR'):
    it,mon,k=prize[c];sc+=f'{P}{c}:\n\tcall {P}WalkIn\n'
    for i in range(3):
        sc+=f'\tsetvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_{gfx[c][i]}\n\tcall {P}RivalIn\n\tmsgbox {P}Text{c}{i+1}, MSGBOX_DEFAULT\n\ttrainerbattle_no_intro TRAINER_ARENA_{c}_{i+1}, {P}Text{c}{i+1}Lose\n\tspecialvar VAR_RESULT, GetBattleOutcome\n\tgoto_if_ne VAR_RESULT, B_OUTCOME_WON, {P}Lost\n\tcleartrainerflag TRAINER_ARENA_{c}_{i+1}\n\tcall {P}RivalOut\n'
    sc+=f'''	clearflag FLAG_NO_WHITEOUT
	special HealPlayerParty
	playfanfare MUS_OBTAIN_B_POINTS
	message {P}TextWon
	waitmessage
	waitfanfare
	addmoney {mon}
	msgbox {P}TextPay{c}, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, {P}Move_Back
	waitmovement 0
	goto_if_set FLAG_ARENA_PRIZE_{k}, {P}Done
	msgbox {P}TextPrize, MSGBOX_DEFAULT
	giveitem {it}
	goto_if_eq VAR_RESULT, FALSE, {P}Done
	setflag FLAG_ARENA_PRIZE_{k}
{'	goto '+P+'Done'}

'''
sc+=f'''{P}Done:
	closemessage
	releaseall
	end

{P}Move_ToRing:
	walk_right
	walk_right
	walk_up
	walk_up
	walk_up
	step_end

{P}Move_Back:
	walk_down
	walk_down
	walk_down
	step_end

{P}Move_RivalIn:
	walk_down
	walk_down
	walk_down
	step_end

{P}Move_RivalOut:
	walk_up
	walk_up
	walk_up
	step_end

{P}Veteran::
	msgbox {P}TextVeteran, MSGBOX_NPC
	end

{P}Kid::
	msgbox {P}TextKid, MSGBOX_NPC
	end

{P}Drinks::
	msgbox {P}TextDrinks, MSGBOX_SIGN
	end

'''
for n,t in(('Novice','NOVICE CLASS'),('Pro','PRO CLASS'),('Star','STAR CLASS'),('No','NOT NOW')):sc+=f'{P}Opt{n}:\n\t.string "{t}$"\n\n'
sc+=T('Welcome','Welcome to the BATTLE ARENA!\\p','Three battles in a row, and no rest\\n','in between. Which class?$')+T('Later','The crowd will be here. So will we.$')+T('Go','We\'ll get your team in top shape.\\p','Into the ring! Listen to that crowd!$')
sc+=T('Lost','Three in a row is no small thing.\\p','We patched up your team. Come back\\n','and try again!$')+T('Won','Three wins in a row!\\n','{PLAYER} takes the ARENA!$')
for c in prize:sc+=T('Pay'+c,f'The prize is ¥{prize[c][1]}!$')
sc+=T('Prize','And for your first win in this class,\\n','something special.$')
sc+=T('Veteran','I watch every match from right here.\\p','Folks who win keep one strong move\\n','for the last round.$')+T('Kid','Nobody will tell me which green\\n','stick is the lucky one!$')+T('Drinks','Ice-cold drinks. The crowd emptied\\n','both machines.$')
for c in say:
    for i in range(3):sc+=T(f'{c}{i+1}',*say[c][i])+T(f'{c}{i+1}Lose',lose[c][i]+'$')
open(R+'data/maps/NeonCity_Arena/scripts.inc','w').write(sc.rstrip()+'\n')
# ---- city
m=R+'data/maps/NeonCity/';j=json.load(open(m+'map.json'));assert len(j['warp_events'])==13
j['warp_events'].append(dict(x=42,y=36,elevation=0,dest_map='MAP_NEON_CITY_ARENA',dest_warp_id='0'));j['bg_events']=[b for b in j['bg_events'] if b['script']!='NeonCity_ArenaDoor']
for o in j['object_events']:
    if o['script'] in('NeonCity_Hotel','NeonCity_Tech'):o['movement_type']='MOVEMENT_TYPE_LOOK_AROUND'
json.dump(j,open(m+'map.json','w'),indent=2,ensure_ascii=False);open(m+'map.json','a').write('\n')
s=open(m+'scripts.inc').read()
for k,n in enumerate(('Hotel','Garden','Karaoke','Music','Tech','GymFan','Hologram','Eater')):
    a=f'NeonCity_{n}::\n';assert s.count(a)==1;s=s.replace(a,a+f'\tgoto_if_eq VAR_NEON_DELIVERY, {k+1}, NeonCity_HandOver\n')
a=s.index('NeonCity_Courier::');b=s.index('NeonCity_Tech::')
s=s[:a]+'''NeonCity_Courier::
	lock
	faceplayer
	goto_if_ge VAR_NEON_DELIVERY, 100, NeonCity_CourierPay
	goto_if_eq VAR_NEON_DELIVERY, 99, NeonCity_CourierLate
	goto_if_ne VAR_NEON_DELIVERY, 0, NeonCity_CourierBusy
NeonCity_CourierAsk:
	msgbox NeonCity_TextCourier, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, NeonCity_CourierNo
	special NeonDelivery_Start
	msgbox NeonCity_TextCourierGo, MSGBOX_DEFAULT
	release
	end

NeonCity_CourierNo:
	msgbox NeonCity_TextCourierNo, MSGBOX_DEFAULT
	release
	end

NeonCity_CourierBusy:
	msgbox NeonCity_TextCourierBusy, MSGBOX_DEFAULT
	release
	end

NeonCity_CourierLate:
	setvar VAR_NEON_DELIVERY, 0
	msgbox NeonCity_TextCourierLate, MSGBOX_DEFAULT
	goto NeonCity_CourierAsk

NeonCity_CourierPay:
	special NeonDelivery_Pay
	playse SE_SHOP
	msgbox NeonCity_TextCourierPay, MSGBOX_DEFAULT
	goto_if_set FLAG_DELIVERY_FIRST_PAY, NeonCity_CourierAsk
	msgbox NeonCity_TextCourierGift, MSGBOX_DEFAULT
	giveitem ITEM_QUICK_BALL, 5
	goto_if_eq VAR_RESULT, FALSE, NeonCity_CourierEnd
	setflag FLAG_DELIVERY_FIRST_PAY
NeonCity_CourierEnd:
	release
	end

NeonCity_HandOver::
	lock
	faceplayer
	special NeonDelivery_HandOver
	playse SE_SUCCESS
	goto_if_eq VAR_RESULT, 0, NeonCity_HandOverLast
	msgbox NeonCity_TextHandOver, MSGBOX_DEFAULT
	release
	end

NeonCity_HandOverLast:
	msgbox NeonCity_TextHandOverLast, MSGBOX_DEFAULT
	release
	end

NeonDelivery_EventScript_Late::
	lockall
	msgbox NeonCity_TextTimeUp, MSGBOX_DEFAULT
	releaseall
	end

'''+s[b:]
a=s.index('NeonCity_TextCourier:');b=s.index('NeonCity_Text',a+20)
s=s[:a]+'''NeonCity_TextCourier:
	.string "Three parcels, one clock! Want to\\n"
	.string "fly a round for SKY DELIVERY?$"

NeonCity_TextCourierGo:
	.string "Follow the arrow! First stop:\\n"
	.string "{STR_VAR_1}.$"

NeonCity_TextCourierNo:
	.string "The parcels aren't going anywhere.\\n"
	.string "That's sort of the problem.$"

NeonCity_TextCourierBusy:
	.string "The clock's running! Go, go, go!$"

NeonCity_TextCourierLate:
	.string "The clock beat you, huh? Happens to\\n"
	.string "all of us. No harm done.$"

NeonCity_TextCourierPay:
	.string "All three delivered! That's ¥{STR_VAR_1}\\n"
	.string "with the bonus for speed.$"

NeonCity_TextCourierGift:
	.string "Your first round, too! Take these.\\n"
	.string "Fast hands need fast BALLS.$"

NeonCity_TextHandOver:
	.string "My parcel! Thank you!\\p"
	.string "The next one is for\\n"
	.string "{STR_VAR_1}.$"

NeonCity_TextHandOverLast:
	.string "My parcel! Thank you!\\p"
	.string "That was the last one. The courier\\n"
	.string "has your pay.$"

NeonCity_TextTimeUp:
	.string "Time's up! The parcels go back to\\n"
	.string "the courier.$"

'''+s[b:]
s=s.replace('.string "“Hiring soon!”$"','.string "“Now hiring! Ask the courier.”$"');s=re.sub(r'NeonCity_ArenaDoor::.*?\tend\n\n','',s,count=1,flags=re.S);open(m+'scripts.inc','w').write(s)
import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/clean']
import mapr
M=mapr.Map('LAYOUT_NEON_CITY');k=int(M.d[36,42])&1023;S_=M.P if k<512 else M.S;f=R+S_.paths[1];q=np.fromfile(f,'<u2');q[k%512]=(int(q[k%512])&0xFF00)|0x60;q.tofile(f)
l=next(x for x in json.load(open(R+'data/layouts/layouts.json'))['layouts'] if x.get('id')=='LAYOUT_NEON_CITY');f=R+l['blockdata_filepath'];d=np.fromfile(f,'<u2');k=36*l['width']+42;d[k]=int(d[k])&~0xC00;d.tofile(f)
