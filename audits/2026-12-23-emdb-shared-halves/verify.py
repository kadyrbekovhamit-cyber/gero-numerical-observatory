#!/usr/bin/env python3
"""Check, without downloading whole maps, that EMDB entries for different samples carry the same half-maps.

A gzip file ends with the CRC-32 and size of its uncompressed content. We read the first 64 KB and the last
8 bytes of each file, remove the header's contribution from the CRC-32, and compare what is left: a checksum
of every voxel in the map. Standard library only. Usage: python3 verify.py
"""
import urllib.request, zlib, os
from concurrent.futures import ThreadPoolExecutor
GROUPS = [('SARS-CoV-2 polymerase', '54692 54693 54694'), ('HIV-1 capsid, lenacapavir', '29774 29776'),
 ('SARS-CoV-2 spike, SPC-14', '34464 34465'), ('Cas7f filament / rRNA', '60819 60817'), ('gRAMP', '27252 27257'),
 ('CEPT1', '34378 34379'), ('Campylobacter motor', '17775 17776'), ('HIV-1 pentamer, CPSF6 / Sec24C', '16710 16712'),
 ('Octopamine receptor', '63636 63638'), ('von Willebrand factor', '15004 15005'),
 ('H2 antibodies, week 16 / 20', '41543 41544'), ('SLC15A4', '18636 18637')]
def mul(m, v):
    r = i = 0
    while v:
        if v & 1: r ^= m[i]
        v >>= 1; i += 1
    return r
def square(m): return [mul(m, x) for x in m]
Z = [[0xEDB88320] + [1 << i for i in range(31)]]
for _ in range(43): Z.append(square(Z[-1]))
Z = Z[3:]
def shift(crc, nbytes):
    i = 0
    while nbytes:
        if nbytes & 1: crc = mul(Z[i], crc)
        nbytes >>= 1; i += 1
    return crc
a, b = b'header', os.urandom(4097); assert zlib.crc32(a + b) ^ shift(zlib.crc32(a), len(b)) == zlib.crc32(b)
def get(url, rng):
    for k in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers={'Range': rng}), timeout=30).read()
        except Exception:
            if k == 3: raise
def voxel_crc(job):
    e, kind = job
    path = f'map/emd_{e}.map.gz' if kind == 'map' else f'other/emd_{e}_half_map_{kind[-1]}.map.gz'
    url = f'https://files.wwpdb.org/pub/emdb/structures/EMD-{e}/{path}'
    h = zlib.decompressobj(31).decompress(get(url, 'bytes=0-65535')); t = get(url, 'bytes=-8')
    word = lambda q: int.from_bytes(h[q:q + 4], 'little')
    off = 1024 + word(92); size = word(0) * word(4) * word(8) * {0: 1, 1: 2, 2: 4, 6: 2, 12: 2}[word(12)]
    assert int.from_bytes(t[4:], 'little') == (off + size) % 2**32
    return f"{int.from_bytes(t[:4], 'little') ^ shift(zlib.crc32(h[:off]), size):08x}", (word(0), word(4), word(8))
if __name__ == '__main__':
    jobs = [(e, k) for _, g in GROUPS for e in g.split() for k in ('map', 'half1', 'half2')]
    with ThreadPoolExecutor(6) as t: C = dict(zip(jobs, t.map(voxel_crc, jobs)))
    ok = 0
    for name, g in GROUPS:
        g = g.split(); H = [{C[e, 'half1'], C[e, 'half2']} for e in g]; same = all(h == H[0] for h in H) and len(H[0]) == 2; ok += same
        print(f"\n{name}: both half-maps {'IDENTICAL' if same else 'differ'}; primary maps {'IDENTICAL' if len({C[e, 'map'] for e in g}) == 1 else 'differ'}")
        for e in g: print(f"  EMD-{e}  box {'x'.join(map(str, C[e, 'map'][1])):12} map {C[e, 'map'][0]}  half1 {C[e, 'half1'][0]}  half2 {C[e, 'half2'][0]}")
    print(f'\n{ok} of {len(GROUPS)} groups share both half-maps')
