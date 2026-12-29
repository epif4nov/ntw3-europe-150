from pathlib import Path
s=Path('work/migrate.py').read_text()
s=s[:s.index('look=')]+Path('work/pairs.py').read_text()+'\n'+s[s.index('def run'):s.index(' print(stats')]+'''
for mode in ('save','start'):
 check=False
 run(mode+'15.esf')
 print(mode,sum(stats.values()),stats)
 out=mode+'final.esf'
 Path('work/'+out).write_bytes(a)
 check=True
 run(out)
'''
Path('work/assemble.py').write_text(s)
