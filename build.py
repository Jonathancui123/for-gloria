import json,re
ws={w.strip() for w in open('/usr/share/dict/words') if re.fullmatch(r'[a-z]+',w.strip())}
four=sorted(w for w in ws if len(w)==4)
pats=['w__er','__om','gr__e','fl__','c__ch','__tic']
fills=[]
for p in pats:
    rx=re.compile(p.replace('__','([a-z]{2})'))
    fills.append(sorted({m.group(1) for w in ws if (m:=rx.fullmatch(w))}))
common=set(fills[0]).intersection(*fills[1:])
print(len(four),'life' in four,'look' in four,common,[len(f) for f in fills])
assert common=={'at'}
s=open('src.html').read().replace('__WORDS__',' '.join(four)).replace('__FILLS__',json.dumps(fills,separators=(',',':')))
open('index.html','w').write(s)
