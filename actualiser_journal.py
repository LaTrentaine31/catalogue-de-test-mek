"""À exécuter après remplacement de collections.json. Ne modifie que journal.json."""
import json
from pathlib import Path
p=Path(__file__).resolve().parent
s=json.loads((p/'collections.json').read_text()); f=p/'journal.json'; events={e['id']:e for e in json.loads(f.read_text())}; d=s.get('dimension',{}); z=s.get('zodiac',{}); names=dict(zip('belier taureau gemeaux cancer lion vierge balance scorpion sagittaire capricorne verseau poissons'.split(),'Bélier Taureau Gémeaux Cancer Lion Vierge Balance Scorpion Sagittaire Capricorne Verseau Poissons'.split())); cards={str(c['id']):c for c in json.loads((p/'catalogue.json').read_text())}
def add(id,at,category,who,title,description='',card=''):
 if at: events.setdefault(id,dict(id=id,at=at,category=category,who=who,title=title,description=description,card=card))
for k,r in z.get('solved',{}).items(): add('z:'+k,r.get('at'),'zodiaque',r.get('name'),'Mystère résolu : '+names.get(k,k),'Une carte originelle et une classique débloquée.',str(r.get('originalId','')))
for k,r in z.get('clues',{}).items(): add('clue:'+k,r.get('at'),'zodiaque',r.get('name'),'Indice astral découvert',r.get('text',''))
for k,r in d.get('discoveries',{}).items():
 if k in cards and cards[k]['name']!='?': add('discovery:'+k,r.get('at'),'voyage',r.get('name'),'Première découverte : '+cards[k]['name'],'',k)
for r in d.get('sealHistory',[]): add('seal:'+str(r['order']),r.get('date'),'distinction',r.get('name'),'Libération du sceau '+r['seal'],'Libérateur du Symon')
for r in d.get('aventaHistory',[]): add('aventa:'+str(r['order']),r.get('date'),'fusion',r.get('name'),'Fusion destructrice d’Aventa','','117')
counts={}
for r in sorted(z.get('solved',{}).values(),key=lambda r:r.get('at',0)):
 u=r['name'].lower();counts[u]=counts.get(u,0)+1;add('astral:'+u+':'+str(counts[u]),r.get('at'),'distinction',r['name'],'Sceau Astral Suprême' if counts[u]==2 else 'Sceau Astral')
f.write_text(json.dumps(list(events.values()),ensure_ascii=False,indent=2)+'\n');print(len(events),'événements archivés')
