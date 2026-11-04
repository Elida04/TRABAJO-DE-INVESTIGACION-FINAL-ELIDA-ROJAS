import json,collections,itertools
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
def make(data,dest):
 dest=Path(dest);dest.mkdir(exist_ok=True)
 plt.rcParams.update({'font.size':8,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False})
 def bar(n,labels,vals,axis,horiz=True):
  f,ax=plt.subplots(figsize=(4,max(1.65,len(labels)*.31)))
  if horiz:
   bs=ax.barh(labels,vals,color='#345b70');ax.invert_yaxis();ax.bar_label(bs,padding=3,fontsize=8);ax.set_xlabel(axis);ax.set_xlim(0,max(vals)*1.16+.2)
  else:
   bs=ax.bar(labels,vals,color='#345b70');ax.bar_label(bs,padding=2);ax.set_ylabel(axis);ax.set_ylim(0,max(vals)*1.24)
  f.tight_layout(pad=.35);f.savefig(dest/f'{n}.png',dpi=330,bbox_inches='tight');plt.close(f)
 count=lambda key:collections.Counter(z[key] for z in data)
 yy=count('Year');bar(1,sorted(yy),[yy[k] for k in sorted(yy)],'Artículos (n)',False)
 cc=count('country').most_common(8);bar(2,[k for k,_ in cc],[v for _,v in cc],'Artículos (n)')
 terms=[set(x.lower().strip().replace('deep-learning','deep learning').replace('machine-learning','machine learning') for x in z.get('Author Keywords','').split(';') if x.strip()) for z in data]
 kw=collections.Counter(x for t in terms for x in t);top=sorted([k for k,v in kw.items() if v>=3],key=lambda k:(-kw[k],k))[:8]
 mat=np.array([[sum(x in t and y in t for t in terms) for x in top] for y in top]);f,ax=plt.subplots(figsize=(4.2,3));im=ax.imshow(mat,cmap='Blues');ax.set_xticks(range(len(top)),[str(i+1) for i in range(len(top))]);ax.set_yticks(range(len(top)),[str(i+1)+' '+x for i,x in enumerate(top)],fontsize=7);ax.set_xlabel('Número de la palabra clave');ax.tick_params(length=0)
 for i in range(len(top)):
  for j in range(len(top)):ax.text(j,i,str(mat[i,j]),ha='center',va='center',fontsize=6,color='white' if mat[i,j]>mat.max()*.50 else '#162d40')
 f.tight_layout(pad=.3);f.savefig(dest/'3.png',dpi=330,bbox_inches='tight');plt.close(f)
 cc=count('group').most_common();bar(4,[k for k,v in cc],[v for k,v in cc],'Artículos (n)')
 vals=[(z['key'],z['pair'][3]-z['pair'][4]) for z in data if z.get('pair')];bar(5,[k for k,v in vals],[round(v,2) for k,v in vals],'Diferencia interna (puntos porcentuales)')
 rc=collections.Counter(r for z in data for r in z['risk'].split(' / ') if r);bar(6,[r.replace('Trazabilidad de la explicación','Explicación').replace('Sensibilidad a la manipulación','Manipulación').replace('Transferencia entre bases','Cambio de base') for r,n in rc.most_common()],[n for r,n in rc.most_common()],'Artículos con evidencia codificada (n)')
 cc=count('design').most_common();bar(7,[k.replace('Evaluación experimental','Experimental').replace('Demostración metodológica','Demostración') for k,v in cc],[v for k,v in cc],'Artículos (n)')
if __name__=='__main__':
 import sys
 make(json.load(open(sys.argv[1])),sys.argv[2])
