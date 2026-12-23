# Usage: python3 download_full.py FOLDER 29774 29776 [more entry numbers]. Needs numpy; up to 2 GB per entry.
# Full download of maps+halves: SHA-256 of all voxels, then keep one full-size copy per distinct content.
import sys,os,json,hashlib,zlib,time,urllib.request,numpy as np
out,ids=sys.argv[1],sys.argv[2:]
for i in ids:
  for n in('map','half1','half2'):
    f=f'{out}/{i}_{n}'
    if os.path.exists(f+'.json'): continue
    u=f'https://files.wwpdb.org/pub/emdb/structures/EMD-{i}/'+(f'map/emd_{i}.map.gz' if n=='map' else f'other/emd_{i}_half_map_{n[4]}.map.gz')
    for tr in range(4):
      try:
        t=time.time(); r=urllib.request.urlopen(u,timeout=60); z=zlib.decompressobj(31); b=bytearray(); g=0
        while c:=r.read(1<<20): g+=len(c); b+=z.decompress(c)
        b+=z.flush(); assert z.eof,'truncated'; break
      except Exception as e: print(i,n,'retry',repr(e)[:80],flush=True); time.sleep(3)
    else: print(i,n,'FAILED',flush=True); continue
    h=np.frombuffer(b[:1024],'<i4'); nx,ny,nz,mode=h[:4]; dt={0:'i1',1:'<i2',2:'<f4',6:'<u2',12:'<f2'}[int(mode)]
    v=np.frombuffer(b,dt,offset=1024+int(h[23]),count=int(nx)*int(ny)*int(nz)); cell=np.frombuffer(b[40:52],'<f4')
    J=dict(id=i,file=n,url=u,last_modified=r.headers['Last-Modified'],gz_bytes=g,dims=[int(nx),int(ny),int(nz)],mode=int(mode),apix=float(cell[0]/nx),axes=h[16:19].tolist(),start=h[4:7].tolist(),sha256_voxels=hashlib.sha256(v.tobytes()).hexdigest(),min=float(v.min()),max=float(v.max()),std=float(v.std()))
    a=v.reshape(nz,ny,nx).astype('f4'); del b,v
    q=f'{out}/{J["sha256_voxels"][:16]}.npy'; J['npy']=q
    if not os.path.exists(q): np.save(q[:-4]+f'.{i}{n}.tmp.npy',a); os.replace(q[:-4]+f'.{i}{n}.tmp.npy',q)
    json.dump(J,open(f+'.json','w')); print(i,n,J['dims'],round(J['apix'],3),J['sha256_voxels'][:12],round(g/1e6),'MB',round(time.time()-t),'s',flush=True)
