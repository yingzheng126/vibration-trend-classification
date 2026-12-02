import json as j,os,math as m
from statistics import median as M
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output');os.makedirs(O,exist_ok=True)
Z=['sustained_rise','step_stable','spike_recovery','no_change','insufficient_data']
for f in sorted(os.listdir(I)):
 if not f.endswith('.in'):continue
 d=j.load(open(I+'/'+f));t=d['timestamps'];v=d['values'];y=[m.log10(x) for x in v]
 S=sorted(y);G=max((S[i+1]-S[i],i) for i in range(len(S)-1));A=[i for i,x in enumerate(y) if x>(S[G[1]]+S[G[1]+1])/2] if G[0]>=.4 else [i for i,x in enumerate(v) if x>.2]
 if len(A)<15:A=list(range(len(t)))
 T=[t[i] for i in A];Y=[y[i] for i in A]
 if len(A)<15 or T[-1]-T[0]<14:L=4;o=None
 else:
  Q=M(Y[:20]);K=None
  for k in range(3,len(Y)-5):
   if M(Y[k:k+5])>Q+.15 and M(Y[k:k+10])>Q+.1:K=k;break
  g=None
  if K is not None:
   P=M(Y[:K])
   for k in range(3,K+1):
    if M(Y[k:k+5])>P+.08 and M(Y[k:k+10])>P+.05:g=k;break
   if g is None:g=K
  else:
   B=Q
   for k in range(3,len(Y)-5):
    if M(Y[k:k+5])>B+.06 and M(Y[k:k+10])>B+.04:g=k;break
  if g is None:L=3;o=None
  else:
   o=(t[A[g]-1]+t[A[g]])/2 if A[g]>0 else t[A[g]];P=Y[g:];R=Y[:g];Bp=M(R);Bm=M(P[len(P)//3:2*len(P)//3]) if len(P)>6 else M(P);Bl=M(P[-15:]);Bf=M(P[:len(P)//3]);Be=M(P[:7]);Pk=max(M(P[k:k+3]) for k in range(len(P)-2)) if len(P)>=3 else Be
   if len(P)<7 or T[-1]-T[g]<14:L=4;o=None
   elif Bl-Bp<.18 and Pk-Bl>.14:L=2
   elif Bl-Bf>.1 and Bm-Bf>.03 and Bl-Bm>.03:L=0
   elif Bl-Bp>.06:L=1
   else:L=3;o=None
 open(O+'/'+f[:-3]+'.out','w').write(j.dumps({'label':Z[L],'onset_time':o}))
