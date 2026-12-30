# Riippumaton laskelma dokumentin kaavoista; verrataan pelin tuloksiin (esim.json)
import json,math
from math import ceil,floor,exp
g=json.load(open('../dok/esim.json',encoding='utf-8'));R=[]
def jr(x):return floor(x+.5)
def t(n,a,b,tol=6e-4):
    ok=abs(a-b)<=max(tol,abs(b)*2e-4);R.append(ok);print('OK ' if ok else 'ERO',n,round(a,4),b)
P=20000;ika=23.8
l=max(6,min(24,14.5-(ika-21)*.25));w=100-l-ika;t('0-14',l,g['ika'][0])
A=[l,w*.2795*.7/.68,w*.4281*.7/.68,0,ika*.5,ika*.374,ika*.126];A[3]=w-A[1]-A[2]
for i in range(7):t(f'ikäryhmä{i}',A[i],g['ik7'][i])
nai=P*w/100*.70*.504;t('naiset',nai,g['naiset']);syn=nai*1.3/34;t('synt',syn,g['synt']);kuo=P*ika/100*.0439;t('kuol',kuo,g['kuol'])
t('10v',jr(P*(1+(syn-kuo)/P)**10/50)*50,g['kymm'])
M=[0,2.7,14.7,33.6,59,76.1,76.1];mon=sum(m*a/100 for m,a in zip(M,A));t('monisairaat',mon,g['moni']);ras=2.5*mon/(2.5*mon+100-mon);t('monisair. osuus kontakteista',ras,g['rask'])
tav=jr(3*74/10)/10;t('oma tavoite',tav,g['tav']);va=13*220;t('kont/v',va,g['vast']);t('väestö',jr(va/tav/10)*10,g['riit']);lkm=ceil(P/1300);t('omalääkäreitä',lkm,g['lkm'])
muu=max(0,3-va/1300);t('muut kont',muu,g['muK']);t('muut lääk',muu*P/(13*220),g['muL'])
# neuvola
lap=7*syn;rk=syn*40/52;t('lapset',lap,g['lapN']);t('th käynnit',syn*24.5,g['thV']);t('th tark',syn*24.5/(4*220),g['thN']);t('th suos',lap/320+rk/76,g['thS'])
ap=400//35;dn=syn*8/.8/ap;t('neuvola lääkäripv',dn,g['laD']);neu=dn/220
# koulut
c=P*l/100/15*1.13;t('ikäluokka',c,g['ikl']);t('kth',c*6/(4*187),g['kTh'][0]);t('kth2',c*4/(4*187),g['kTh'][1]);t('kth suos',c*9/460+c*3/570,g['kThS'])
vk=c*6*.06*2;kd=c*2/.8/ap+vk*75/400;t('koulupv',kd,g['kD'][0]);kou=2*kd/220
# asuminen
an=max(1,jr(P/100*(A[4]*.011+A[5]*.032+A[6]*.15)));t('palveluas.',an,g['asN']);t('lh',max(0,ceil(an*.65-6-1e-9)),g['asLh'])
asu=6*(190/2+90)*52/400/220;t('asu FTE',asu,g['asF'])
kn=jr(P/100*(A[3]*.0083+A[4]*.021+A[5]*.073+A[6]*.286));t('kotihoito',kn,g['koN']);t('lh kot',ceil(kn*7*52/(365/(21+12.5)*220)-1e-9),g['koLh']);t('sh kot',max(1,jr(kn/42*2)/2),g['koSh'])
kot=(120*kn/100*52/400+12*190*kn/100/400+1.5*kn*45/400)/220;t('kot FTE',kot,g['koF'])
t('osastopaikat',jr(P*ika/100*.00481),g['osN']);osh=jr(23*.8*.65*2)/2;t('osasto sh',osh,g['oSh']);t('osasto lh',jr((23*.8-osh)*2)/2,g['oLh']);osk=23*.95/18;t('osk FTE',osk,g['oF'])
ip=jr(P*ika/100*.03965);ke=ip*7/365;t('ks potilaita',ke,g['iKe']);t('ks hoit',jr(2*365/220*2)/2,g['iSh']);kts=ke*10*250/400/220;t('kts FTE',kts,g['iF'])
mp=jr(P*.037);t('mt pot',mp,g['mpA']);v5=jr(mp*.2);mpt=(mp*20+v5*60)/400/220;t('mt FTE',mpt,g['mpO']);t('mt sh',jr(mp*10*.66/5/220*2)/2,g['mpH'])
# yhteyspiste
C=lambda x:1-exp(-x/4.5)*(1+x/4.5);T=[C(i+1)-C(i) for i in range(24)];s=sum(T);T=[x/s*100 for x in T];cov=100*(1-exp(-.487*3**.875));t('tapaa lääkärin',cov,g['yCo'])
a,b=.01,200
for _ in range(60):
    m=(a+b)/2
    if sum(n/(1+(m/(j+.5))**2.6) for j,n in enumerate(T))>cov:a=m
    else:b=m
t('kynnys',a,g['yKy']);pr=[1/(1+(a/(j+.5))**2.6) for j in range(24)];pu=sum(T[j]*(1-pr[j]) for j in range(6,24))/sum(T[6:]);t('puute',pu,g['yPu']);t('hoitajia',P*3*(12+5*pu)/400/220,g['yNe'])
# palkkaus: 5 el, 3 erik, 3 YEK, 4 erikoistumatonta
L=[0]*5+[1]*3+[2]*3+[3]*4;n=15;ko=[ (12 if x==2 else 10)/220 for x in L];oj=[[0,44,88,44][x]/7.75/220 for x in L];pv=[ (2.5*10.5/220 if x<2 else 0) for x in L]
es=n/10*8*44/7.75/220;t('hallinto',es,g['lk']['es']);an_=sum(oj)+es;mu=neu+kou+asu+kot+osk+kts+mpt;t('muu työ',mu,g['lk']['mu'])
X=[max(0,1-ko[i]-pv[i]-oj[i]-(an_/5 if L[i]==0 else 0)) for i in range(n)];q=max(0,1-mu/sum(X));K=[jr(10*(1-.1*x)) for x in range(4)];con=sum(X[i]*q*220*K[L[i]] for i in range(n));t('vastaanotolle',sum(X)*q,g['lk']['va']);t('kontaktit',con,g['lk']['c'],1)
t('puuttuu',(max(0,60000-con))/(10*220*(1-10/220)),g['lk']['vaj'],.01);htv=8485*12.6*1.22;t('htv €',htv,g['HTV']);t('kulut',sum(7507*12.6*1.22 if x==1 else htv for x in L),g['lk']['e'],1)
# työnjako
S={'neu':[0,1,2,3],'kot':[4,5,6,7],'asu':[4,5,6,7],'ala':[0,1],'yla':[2,3],'osk':[8,9],'kts':[10],'mpt':list(range(8))};F=dict(neu=neu,kot=kot,asu=asu,ala=kd/220,yla=kd/220,osk=osk,kts=kts,mpt=mpt)
sk=[0]*n
for k,z in S.items():
    for i in z:sk[i]+=F[k]/len(z)
og=[0]*n
for a_,o in g['oh'].items():og[o-1]+=oj[int(a_)-1]
v=[max(0,1-ko[i]-pv[i]-oj[i]-og[i]-(es if i==0 else 0)-sk[i]) for i in range(n)]
for i in (0,5,8,11):t('va '+str(i),v[i],g['R'][i]['va'])
cc=sum(v[i]*220*K[L[i]] for i in range(n));co=sum(v[i]*220*K[L[i]] for i in range(8));t('tj kont',cc,g['tj']['c'],1);t('oma',co,g['tj']['co'],1)
D=3*P/250;V0=cc/250;vp=cc/(sum(v)*220);dc=sum(v)*220/250;ow=co/cc;la=sum(v[:8])/8*220/250
def mal(rk,kk,rc,kc):
    j=min(1,dc/(rk+rc)) if rk+rc else 1;kk*=j;kc*=j;V=max(0,V0-(rk+rc)*vp);d=max(0,dc-rk-rc);W=0
    for _ in range(40):
        U=.35*D+.05*W;Kx=min(U,kk);dk=.25*D;cb=min(dk*la,6*d);cx=min(dk-cb,kc);O=.65*D-.7*(cb+cx)+.1*Kx;u=min(U-Kx,V*.3);o=min(O,V-u);u+=min(U-Kx-u,V-u-o);W=O-o
    return dict(V=V,U=U,K=Kx,ks=.7*(cb+cx),wu=U-Kx-u,wo=W,vo=(u+o)*ow)
for nm,z in(('z0',mal(0,0,0,0)),('z',mal(2,40,.5,20))):
    for k in z:t(nm+' '+k,z[k],g[nm][k],.02)
# taso 18
h=g['h'];Y=[[0,0,25.5,60.3,76.8,83.2,84.5],[0,0,2.8,11.1,18.8,20.9,21],[0,0,0,5,11.3,21,27],[0,0,11.1,11.6,12.5,14.4,16]]
H=E=0
for i in range(7):
    e_=1;su=0
    for y in Y:e_*=1-y[i]/100;su+=y[i]/100
    H+=A[i]/100*(1-e_)*P;E+=A[i]/100*su*P
t('sairastavia',H,h['q'][0],.1);t('sairauksia',E,h['q'][1],.1);m1=(H,H*45+(E-H)*10);m2=(E,E*45);t('oma min',m1[1],h['m'][0][1],1);t('erik min',m2[1],h['m'][1][1],1);t('molemmat',m1[1]+.2*m2[1],h['m'][2][1],1)
def mal2(rk,kk,rc,kc,d_,f_,kh,kf):
    j=min(1,dc/(rk+rc)) if rk+rc else 1;kk*=j;kc*=j;V=max(0,V0-(rk+rc)*vp);d=max(0,dc-rk-rc);W=0;fo=D*.16*f_*kf;Q=D-fo*.85;dk=.25*Q;hi=dk*d_*kh
    for _ in range(40):
        U=.35*Q+.05*W;Kx=min(U,kk);dl=dk*kh-hi;cb=min(dl*la,6*d);cx=min(dl-cb,kc);O=.65*Q-.7*(cb+cx+hi)+.1*Kx;u=min(U-Kx,V*.3);o=min(O,V-u);u+=min(U-Kx-u,V-u-o);W=O-o
    return dict(hd=.7*hi,fy=fo*.85,Df=fo,hk=cb+cx+hi,ks=.7*(cb+cx),wu=U-Kx-u,wo=W,od=U-Kx-u+W)
B=mal2(2,40,.5,20,.4,.5,1,1);sk_=m1[1]/88000;ak=B['hk']*250*30/88000;mk=P*.25*20/88000;fs=B['Df']*250*45/88000;fm=P*.2*45/88000
for n_,x in(('sk',sk_),('ak',ak),('mk',mk),('n',sk_+ak+mk),('fs',fs),('fm',fm),('f',fs+fm)):t('18 '+n_,x,h[n_],.002)
kh=min(1,10.5/(sk_+ak+mk));kf=min(1,4.5/(fs+fm));Z=mal2(2,40,.5,20,.4,.5,kh,kf)
for k in Z:t('18z '+k,Z[k],h['z'][k],.02)
for n_,x,k in h['R'][1:]:t('hlö '+n_,ceil(x/(1-.18*.2)-1e-9),k)
print(len(R),'tarkistusta,',R.count(False),'eroa')
