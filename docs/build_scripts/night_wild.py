"""Night tables: the day table of a map with some of its slots taken over by night Pokemon. Run again after changing either."""
import json,copy
P='src/data/wild_encounters.json';j=json.load(open(P));E=j['wild_encounter_groups'][0]['encounters']
N={ # slot: species; chances are 20 20 10 10 10 10 5 5 4 4 1 1
'gEvermereLakeside':{0:'HOOTHOOT',2:'VOLBEAT',3:'ILLUMISE',5:'SPINARAK',7:'ZUBAT',9:'GASTLY',11:'CLEFAIRY'},
'gRoute102':{0:'HOOTHOOT',1:'SPINARAK',6:'KRICKETOT',7:'ZUBAT',8:'MURKROW',10:'GASTLY',11:'PHANTUMP'},
'gRoute103Coast':{0:'MURKROW',2:'VENONAT',3:'HOUNDOUR',5:'INKAY',7:'STUNKY',9:'MISDREAVUS',11:'UMBREON'},
'gVerdantExpanse':{1:'ODDISH',4:'PUMPKABOO',6:'JOLTIK',8:'GOTHITA',10:'MIMIKYU'},
'gMountainRoad':{1:'HOUNDOUR',3:'WOOBAT',5:'GLIGAR',6:'DUSKULL',7:'LITWICK',9:'NOCTOWL',11:'LARVITAR'},
'gWindward':{1:'NOCTOWL',3:'MISDREAVUS',6:'XATU',7:'HONCHKROW',9:'DRIFBLIM',11:'ABSOL'},
'gFrostlinePass':{1:'DUSCLOPS',3:'MURKROW',6:'NOCTOWL',8:'FROSLASS',10:'WEAVILE',11:'ABSOL'},
}
E[:]=[e for e in E if not e['base_label'].endswith('_Night')]
for l,s in N.items():
    i=next(k for k,e in enumerate(E) if e['base_label']==l);n=dict(map=E[i]['map'],base_label=l+'_Night')
    n['land_mons']=copy.deepcopy(E[i]['land_mons'])
    for k,v in s.items():n['land_mons']['mons'][k]['species']='SPECIES_'+v
    for k in E[i]: # water and rods are the same all day
        if k.endswith('mons') and k!='land_mons':n[k]=copy.deepcopy(E[i][k])
    E.insert(i+1,n)
json.dump(j,open(P,'w'),indent=2);open(P,'a').write('\n')
