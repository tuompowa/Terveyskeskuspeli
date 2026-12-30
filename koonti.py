"""Kokoaa pelin osista yhdeksi tiedostoksi: osat/*.html|js -> index.html
Aja kansion juuressa: python koonti.py
Lisäksi: tarkistaa JavaScriptin (jos node on asennettu) ja tekee testeille testit/index.html."""
import re,shutil,subprocess,sys
from pathlib import Path
J=Path(__file__).resolve().parent
osat=sorted((J/'osat').iterdir(),key=lambda p:p.name)
s=b''.join(p.read_bytes() for p in osat if p.suffix in('.html','.js'))
(J/'index.html').write_bytes(s)
(J/'testit'/'index.html').write_bytes(s)
koodi=re.findall(r'<script>(.*?)</script>',s.decode('utf-8'),re.S)[-1]
if shutil.which('node'):
    t=J/'testit'/'x.js';t.write_text(koodi,encoding='utf-8')
    r=subprocess.run(['node','--check',str(t)],capture_output=True,text=True)
    if r.returncode:
        print(r.stderr);sys.exit('Virhe koodissa.')
    print('Koodi kunnossa.')
print(f'index.html koottu {len(osat)} osasta, {len(s)} tavua.')
