"""Fetch Patch-seq tables (Scala et al. 2021) from berenslab/mini-atlas, pinned commit."""
from pathlib import Path
from urllib.request import urlretrieve

COMMIT = "3bf98a5"  # commit used in the report
BASE = f"https://raw.githubusercontent.com/berenslab/mini-atlas/{COMMIT}/data/"
FILES = ["m1_patchseq_ephys_features.csv",
         "m1_patchseq_meta_data.csv",
         "m1_patchseq_exon_counts.csv.gz",
         "ion-channel-genes-group-177.csv"]

DATA = Path("data"); DATA.mkdir(exist_ok=True)
for f in FILES:
    dest = DATA / f
    if dest.exists():
        print(f"have {f}"); continue
    print(f"downloading {f} ...", flush=True)
    urlretrieve(BASE + f, dest)
print("done.")
