import random
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
from Bio import SeqIO

from cpg import cpg_oe, cpg_percent, sliding_oe, shuffle

Path("results").mkdir(exist_ok=True)

rec = SeqIO.read("genomes/sars2.gb", "genbank")

seq = str(rec.seq)

rng = random.Random(1)

shuffled_seq = shuffle(seq,rng)

pairs = sliding_oe(seq,500,100)
positions = [p for p, v in pairs]
values = [v for p, v in pairs]

shuffled_pairs = sliding_oe(shuffled_seq,500,100)
shuffled_positions = [p for p,v in shuffled_pairs]
shuffled_values = [v for p,v in shuffled_pairs]

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(positions, values, label="SARS-CoV-2 (NC_045512.2)")
ax.plot(shuffled_positions, shuffled_values, label="shuffled control",color="red",alpha=0.6)
ax.axhline(1.0, linestyle="--", color="gray", label="no depletion (O/E = 1)")
ax.set_xlabel("Genome position (nt)")
ax.set_ylabel("CpG observed/expected")
ax.set_title("CpG O/E along the SARS-CoV-2 genome (500-nt windows)")
for f in rec.features:
    if f.type == "gene":
        name = f.qualifiers["gene"][0]
        if name in ("S", "E", "ORF10"):
            start = int(f.location.start)
            end = int(f.location.end)
            ax.axvspan(start, end, color="orange", alpha=0.2)
            ax.text((start + end) // 2, 1.5, name, ha="center")
ax.legend(loc="lower right")
fig.savefig("results/sars2_window500.png", dpi=150, bbox_inches="tight")

