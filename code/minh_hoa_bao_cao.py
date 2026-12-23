import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline
from matplotlib.ticker import FuncFormatter
from pathlib import Path
out=Path(__file__).with_name('hinh')
plt.rcParams.update({'font.size':11,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.alpha':.18,'pdf.fonttype':42,'mathtext.fontset':'dejavusans'})
blue='#1262a3'; orange='#d45725'; green='#167c69'; ink='#17344b'
phay=FuncFormatter(lambda v,_:f'{v:.3g}'.replace('.',',').replace('-','−'))
def save(fig,name):
    for a in fig.axes:
        if a.axison:a.xaxis.set_major_formatter(phay);a.yaxis.set_major_formatter(phay)
    fig.savefig(out/(name+'.png'),bbox_inches='tight',pad_inches=.08,dpi=300);plt.close(fig)
x=np.linspace(0,2,1001)
fig,axs=plt.subplots(1,3,figsize=(9.5,2.7))
for a,z,roots,title in zip(axs,[x*(x-1)*(x-2),3*x*x-6*x+2,6*x-6],[[0,1,2],[1-1/np.sqrt(3),1+1/np.sqrt(3)],[1]],['F: 3 nghiệm','F′: 2 nghiệm','F″: 1 nghiệm']):
    a.axhline(0,c='gray',lw=.7);a.plot(x,z,c=blue,lw=2.3);a.scatter(roots,[0]*len(roots),c=orange,s=45,zorder=5);a.set_title(title);a.set_xlim(-.06,2.06);a.set_xticks([0,1,2]);a.set_xlabel('t')
fig.tight_layout();save(fig,'minh_hoa_rolle')
x=np.linspace(-1,1,1501);fig,axs=plt.subplots(1,2,figsize=(9.5,3.4),gridspec_kw={'width_ratios':[1.2,1]})
a=axs[0];a.axhspan(-.25,.25,color=green,alpha=.13);a.axhline(0,c='gray',lw=.7);a.axhline(.25,c=green,ls=':');a.axhline(-.25,c=green,ls=':');a.plot(x,x**3-x,c=orange,lw=2,label='Nút đều: x³ − x');a.plot(x,x**3-.75*x,c=blue,lw=2.4,label='Chebyshev: x³ − ¾x');ts=np.array([-1,-.5,.5,1]);a.scatter(ts,ts**3-.75*ts,c=blue,zorder=6);a.scatter([-np.sqrt(3)/2,0,np.sqrt(3)/2],[0]*3,c=green,marker='D',s=30,zorder=7,label='Nút Chebyshev');a.set_ylim(-.51,.51);a.set_xlim(-1.06,1.06);a.set_xticks([-1,-.5,0,.5,1]);a.set_xlabel('x');a.legend(loc='upper center',fontsize=8,frameon=False);a.set_title('Cùng bậc 3, cùng hệ số đầu 1')
a=axs[1];a.set_aspect('equal');a.axis('off');t=np.linspace(0,np.pi,200);a.plot(np.cos(t),np.sin(t),c=blue,lw=2);a.plot([-1.05,1.05],[0,0],c='gray',lw=1)
for theta in np.arange(0,181,60)*np.pi/180:a.plot([0,np.cos(theta)],[0,np.sin(theta)],c='#bfc8d0',lw=.8)
for theta in np.array([30,90,150])*np.pi/180:
    X,Y=np.cos(theta),np.sin(theta)
    a.plot([X,X],[0,Y],c=orange,ls='--');a.scatter([X],[Y],c=blue,s=40);a.scatter([X],[0],c=orange,s=40)
a.text(-np.sqrt(3)/2,-.16,'−0,866',ha='center');a.text(0,-.16,'0',ha='center');a.text(np.sqrt(3)/2,-.16,'0,866',ha='center');a.set_ylim(-.28,1.1);a.set_title('Chiếu 3 góc đều xuống trục',fontsize=11)
fig.tight_layout();save(fig,'minh_hoa_cheb')
fig,axs=plt.subplots(1,2,figsize=(9.5,3));a=axs[0];x=np.linspace(0,1,1001);L1=x;L2=np.interp(x,[0,.5,1],[0,.25,1]);a.plot(x,x*x,c=ink,lw=2,label='x²');a.plot(x,L1,c=orange,ls='--',lw=2,label='h = 1');a.plot(x,L2,c=blue,ls='-.',lw=2,label='h = 0,5');a.vlines(.5,.25,.5,colors=orange,lw=2);a.text(.485,.325,'1/4',ha='right',va='center',color=orange);a.vlines(.25,.0625,.125,colors=blue,lw=2);a.annotate('1/16',(.25,.094),(.06,.19),arrowprops=dict(arrowstyle='-',color=blue),color=blue);a.set_title('Chia h làm đôi: sai số giảm 4 lần');a.legend(loc='upper left',fontsize=9)
a=axs[1];x=np.linspace(-1,1,1001);k=np.linspace(-1,1,5);g=CubicSpline(k,np.abs(k));a.plot(x,np.abs(x),c=ink,lw=2.8,label='Tách 2 phía (đúng)');a.plot(x,g(x),c=orange,ls='--',lw=2,label='Một spline toàn miền');a.scatter(k,np.abs(k),c=blue,s=22,zorder=4,label='Cùng 5 nút');a.set_xticks([-1,-.5,0,.5,1]);a.set_title('Một nút đúng tại điểm gãy chưa đủ');a.legend(loc='upper center',fontsize=8)
fig.tight_layout();save(fig,'minh_hoa_chia_mien')
# Numeric examples checked against the formulas.
assert np.isclose(np.max(np.abs(np.linspace(0,1,1001)**2-np.linspace(0,1,1001))),.25)
assert np.isclose(np.max(np.abs(np.linspace(-1,1,2001)**3-.75*np.linspace(-1,1,2001))),.25)
