"""Tekee kootusta pelistä julkaistavan verkkosivun: index.html -> sivusto/
Fontti tulee sivun mukana, joten peli ei ota yhteyttä muihin palveluihin."""
import re,shutil
from pathlib import Path
J=Path(__file__).resolve().parent
s=(J/'index.html').read_text(encoding='utf-8')
def vaihda(malli,uusi):
    global s
    s,n=re.subn(malli,lambda m:uusi,s)
    if n!=1:raise SystemExit(f'Kohtia piti olla yksi, löytyi {n}: {malli}')
vaihda(r'<meta name="claude:search"[^>]*>','<meta name="description" content="Suomenkielinen selainpeli omalääkärimallista. Perusta terveyskeskus ja johda sitä 30 vuotta.">')
vaihda(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com[^>]*>',"<style>@font-face{font-family:Figtree;src:url(fontit/figtree-latin-ext.woff2) format('woff2');font-weight:300 900;font-display:swap;unicode-range:U+0100-02FF,U+1E00-1EFF,U+20A0-20C0}@font-face{font-family:Figtree;src:url(fontit/figtree-latin.woff2) format('woff2');font-weight:300 900;font-display:swap;unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+2000-206F,U+20AC,U+2122,U+2190-2193,U+2212,U+2215}</style>")
vaihda(r'</div></div>\n</div></section>','</div><p style="margin:14px 0 0;font-size:14px;color:var(--mut)">Tekijä: Waltteri Tuompo. <a style="color:inherit" href="https://github.com/tuompowa/Terveyskeskuspeli">Lähdekoodi ja lähteet</a>. Luvut ovat suuntaa antavia, ja henkilöt ovat keksittyjä. Peli ei ole THL:n tai muun viranomaisen tekemä.</p></div>\n</div></section>')
K=J/'sivusto'
if K.exists():shutil.rmtree(K)
K.mkdir();(K/'index.html').write_text(s,encoding='utf-8');shutil.copytree(J/'fontit',K/'fontit')
ulos=set(re.findall(r'<(?!a )[a-z]+[^>]*(?:src|href)="(https?://[^"]+)|url\((https?://[^)]+)',s))
print('sivusto/ valmis,',len(s.encode()),'tavua. Ulkoisia latauksia:',len(ulos))
