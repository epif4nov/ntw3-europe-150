from pathlib import Path
import zipfile
b=Path('work/beforeNT03')
with zipfile.ZipFile('outputs/NTW3-before-Rhine.zip','w',8) as z:
 for p in b.rglob('*'):
  if p.is_file():z.write(p,p.relative_to(b))
 z.writestr('Вернуть прежнюю карту.txt',('Закройте игру. Файлы из added.txt переместите из папки data игры в отдельную папку вне игры. Скопируйте содержимое data из архива в data игры с заменой. Верните user.script.txt в %APPDATA%\\The Creative Assembly\\Napoleon\\scripts. В архиве сохранены копии ручного сохранения и автосохранения. Не заменяйте ими более свежие сохранения. После отката загружайте оригинал Empire Français Late October 1807, а не NTW3 Rhine October 1807.').encode('utf-8-sig'))
with zipfile.ZipFile('outputs/NTW3-before-Rhine.zip') as z:assert not z.testzip();print(len(z.namelist()))
