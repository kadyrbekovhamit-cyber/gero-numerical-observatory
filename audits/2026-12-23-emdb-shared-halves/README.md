# Different samples, same half-maps: 12 groups in the Electron Microscopy Data Bank

GERO Numerical Observatory · 23 December 2026 · Independent research with AI assistance

We compared 42,179 EMDB entries. In 12 groups, entries for different samples carry identical half-maps. In five of those groups the primary map is identical too.

## Seven groups: different primary maps, identical half-maps

| Samples | Entries | Half-maps match |
|---|---|---|
| SARS-CoV-2 polymerase: WT + remdesivir, S759A + remdesivir, S759A + ATP | 54693, 54692, 54694 | 54693 |
| HIV-1 capsid without / with lenacapavir | 29774, 29776 | 29776 |
| SARS-CoV-2 spike without / with SPC-14 | 34464, 34465 | 34464 |
| gRAMP with non-matching target RNA / apo | 27252, 27257 | 27252 |
| CEPT1 with / without CDP-choline | 34378, 34379 | 34378 |
| *Campylobacter* motor, two mutants | 17775, 17776 | 17775 |
| Cas6f–Cas7f, titled "CRISPR" / "rRNA" | 60819, 60817 | probably 60819, mirrored |

## Five pairs: identical half-maps and identical primary map

| Samples | Entries |
|---|---|
| HIV-1 capsid pentamer with CPSF6 / Sec24C peptide | 16710, 16712 |
| Octopamine receptor with DPMF / octopamine | 63636, 63638 |
| von Willebrand factor tubules, D′–A3 / R763G | 15004, 15005 |
| H2 haemagglutinin antibodies, one person, week 16 / week 20 | 41543, 41544 |
| SLC15A4 in LMNG / PMAL-C8 | 18636, 18637 |

## Reproduce

1. `python3 verify.py` (standard library, about a minute) reads 64 KB and the last 8 bytes of each file from the wwPDB archive and compares a CRC-32 of all voxels.
2. `python3 download_full.py FOLDER 29774 29776` downloads the files in full and records SHA-256 of the voxels (`sha256.csv`). Needs numpy.
3. `python3 ownership.py FOLDER 29774,29776` correlates the averaged half-maps with each primary map (`ownership_results.txt`). A map made from these halves keeps correlating with them beyond the resolution limit, because it shares their noise.

The match for EMD-60819 comes from a separate low-resolution rotation search and is not covered by `ownership.py`. For EMD-17776 the primary map has a different box size from its half-maps.

## Limits

* This does not show that any published structure or conclusion is wrong. A wrong file attached at upload is the simplest explanation, but it is not confirmed.
* `pairs_verified.csv` lists all 333 pairs with at least one identical half-map. **This is not a list of errors.** Many are legitimate, such as consensus and focused maps from one data set. We chose the 12 groups by titles, sample descriptions and papers.
* We could not read the full Molecular Cell paper or the gRAMP supplement. The SLC15A4 entries list no paper.

Corrections are welcome, especially from the authors of these entries.
