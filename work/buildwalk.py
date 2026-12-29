from pathlib import Path
s=Path('work/fields.py').read_text().split('look=set')[0].replace(' n=0',' n=0; row=[]').replace('  t=a[i]','  row.append(i);t=a[i]').replace(' assert i==end',' assert i==end\n if path in look:process(path,row)')
Path('work/migrate.py').write_text(s)
