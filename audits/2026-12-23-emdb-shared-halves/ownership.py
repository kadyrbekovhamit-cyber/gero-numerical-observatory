# Usage: python3 ownership.py FOLDER 29774,29776 [more groups]; FOLDER is filled by download_full.py. Needs numpy.
# Whose halves? FSC of (half1+half2)/2 with each primary map, inside a soft mask from the smoothed half-sum.
# A map made from these halves correlates with them also BEYOND the resolution limit (shared noise); a map from other data does not.
import sys,json,os,numpy as np
D=sys.argv[1]; G=[g.split(',') for g in sys.argv[2:]]
L=lambda i,n:json.load(open(f'{D}/{i}_{n}.json'))
def ld(i,n):
    j=L(i,n); a=np.load(j['npy']); x=j['axes']; d={x[2]:0,x[1]:1,x[0]:2}; a=np.ascontiguousarray(a.transpose(d[3],d[2],d[1])); n=a.shape[0]
    if n>400: # Fourier-crop big boxes to 320 to save memory
        F=np.fft.fftshift(np.fft.fftn(a).astype('c8')); o=n//2-160; a=np.fft.ifftn(np.fft.ifftshift(F[o:o+320,o:o+320,o:o+320])).real.astype('f4'); del F
    return a
def fft(a): return np.fft.rfftn(a).astype('c8')
for g in G:
    h=L(g[0],'half1'); A=ld(g[0],'half1'); B=ld(g[0],'half2'); n=A.shape[0]; ap=h['apix']*h['dims'][0]/n
    k=np.fft.fftfreq(n)*n; kz=np.fft.rfftfreq(n)*n; r=np.sqrt(k[:,None,None]**2+k[None,:,None]**2+kz[None,None,:]**2).astype('f4'); sh=np.rint(r).astype('i4').ravel()
    s=(A+B)/2; lp=np.fft.irfftn(fft(s)*np.exp(-(r*20/(n*ap))**2/2*1.4),s=s.shape,axes=(0,1,2)).astype('f4')
    m=(lp>lp.mean()+3*lp.std()); m=np.fft.irfftn(fft(m.astype('f4'))*np.exp(-(r*12/(n*ap))**2),s=s.shape,axes=(0,1,2)).astype('f4')
    def fsc(x,y):
        X,Y=fft((x-x.mean())*m).ravel(),fft((y-y.mean())*m).ravel(); b=lambda v:np.bincount(sh,v,n)[:n//2]
        return b((X*Y.conj()).real)/np.sqrt(b(abs(X)**2)*b(abs(Y)**2)+1e-30)
    res=n*ap/np.maximum(np.arange(n//2),.5); pts=[20,10,7,5,4,3.5,3,2.7,2.3] if ap<3 else [80,60,50,40,35,30,25,20]
    def row(f): return ' '.join('  -- ' if p<res[-1] else f'{f[max(0,int(n*ap/p)-1):int(n*ap/p)+2].mean():5.2f}' for p in pts)
    print('\nGROUP',g,'box',n,'apix',round(ap,3),'mask frac',round(float(m.mean()),3)); print(f"{'resolution, A':22}",' '.join(f'{p:5}' for p in pts)); F=fsc(A,B); print(f"{'half1 vs half2':22}",row(F)); w=np.where(F[3:]<.143)[0]; print('masked FSC=0.143 at',round(float(res[w[0]+3]),2) if len(w) else 'not reached','A; claimed',{i:json.load(open(f'{D}/entry_{i}.json') if os.path.exists(f'{D}/entry_{i}.json') else __import__('urllib.request').request.urlopen(f'https://www.ebi.ac.uk/emdb/api/entry/EMD-{i}'))['structure_determination_list']['structure_determination'][0]['image_processing'][0]['final_reconstruction']['resolution']['valueOf_'] for i in g})
    M={}
    for i in g:
        x=L(i,'map'); y=ld(i,'map')
        if y.shape!=A.shape: print(i,'primary box',y.shape,'differs from half box',A.shape,'-> not comparable'); continue
        M[i]=y; print(f'{"halves vs map "+i:22}',row(fsc(s,y)),' sha',x['sha256_voxels'][:10])
    q=list(M)
    for a in range(len(q)):
        for b in range(a+1,len(q)): print(f'{"map "+q[a]+" vs "+q[b]:22}',row(fsc(M[q[a]],M[q[b]])))
