import sys,glob,sqlite3,pickle,zlib;sys.path.insert(0,'/home/claude/leakfinder')
from multiprocessing import Pool
from plo_leak.cards import best_omaha
from plo_leak.parser import parse_text
def proc(h):
    out=[]
    if h is None or len(h.board)!=5 or h.run_twice: return out
    pre=[a for a in h.actions if a.street!='river']; rv=h.street_actions('river')
    folded_pre={a.player for a in pre if a.kind=='fold'}
    alive=[p for p in h.seats if p not in folded_pre]
    folded_all={a.player for a in h.actions if a.kind=='fold'}
    sdp=[p for p in alive if p not in folded_all]
    if len(sdp)<2: return out
    pot=sum(a.added for a in pre)
    b=[a for a in rv if a.kind=='bet']
    bettor=b[0].player if b else None; frac=(b[0].added/pot*100) if b and pot>0 else None
    raised=any(a.kind=='raise' for a in rv)
    allin_before=any(a.allin for a in pre)
    for p in sdp:
        if p=='Hero': continue
        c=h.shown.get(p) or h.hole.get(p)
        if not c or len(c)!=6: continue
        v=best_omaha(c,h.board)
        role='bettor' if p==bettor else ('caller' if bettor else 'checkdown')
        out.append((h.id,f"{h.sb}/{h.bb}",len(alive),len(sdp),'Hero' in sdp,role,frac,raised,allin_before,v[0]))
    return out
def fromrow(r):
    try:
        h=pickle.loads(zlib.decompress(r)); return proc(h)
    except Exception: return []
if __name__=='__main__':
    c=sqlite3.connect('/tmp/tod/f.db'); ids=set()
    rows=[]; 
    for hid,blob in c.execute('select id,blob from hands'): ids.add(hid); rows.append(blob)
    with Pool(8) as p: res=p.map(fromrow,rows,chunksize=2000)
    out=[x for r in res for x in r]
    for f in glob.glob('/tmp/z*/*.txt'):
        for h in parse_text(open(f,encoding='utf-8',errors='replace').read()):
            if h.id not in ids: ids.add(h.id); out+=proc(h)
    print(len(out)); pickle.dump(out,open('/tmp/rv/sd.pkl','wb'))
