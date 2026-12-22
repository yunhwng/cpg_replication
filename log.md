# LAB LOG - CPG REPLICATION

* Project: CpG depletion in RNA virus genome
* Repository started: Dec 20th 2026

## [2026-12-20]
* DID: Created the 14-item checklist (CpG replication guide doc). Created the GitHub repository with README and log file. Installed biopython, pandas, matplotlib.
* GOT: Private repository cpg_replication with README.md and log.md. Packages installed.
* BROKE/SURPRISED: Nothing unexpected.
* NEXT: Write cpg_oe and test it on "CG" and "ACGT" by hand.

## [2026-12-21]
* DID: Wrote the four functions in cpg.py: cpg_oe(seq), cpg_percent(seq), sliding_oe(seq, window, step) and shuffle(seq, rng). Tested each on short sequences whose answers I worked out by hand. Reviewed my code and fixed the bugs listed below.
* GOT:
  - cpg_oe matches my hand calculations: "CG" = 4.0, "ACGT" = 5.33, "GCAT" = 0.0, "ACGTCGAACG" = 3.70; "AATT", "" and "C" return nan.
  - cpg_percent: "CG" = 100, "ACGT" = 33.3, "AATT" = 0.0; "" and "C" return nan.
  - sliding_oe on "ACGTCGAA" (window 4, step 2) returns [(2, 5.33), (4, 2.67), (6, 5.33)]. On a 1,000-letter sequence with window 500 and step 100 it returns 6 windows with midpoints 250 to 750.
  - shuffle keeps the length and the count of each letter, changes the order, and gives the same result for the same seed.
* BROKE/SURPRISED:
  - cpg_percent guard `cpg_oe(seq) == "nan"` never fired, because a number is never equal to the text "nan" (and nan is not equal to itself either). "C" crashed with ZeroDivisionError. Fixed with `if n < 2: return float("nan")`. The guard was also wrong in principle: percent needs no C or G, so "AATT" should be 0.0, not nan.
  - First sliding_oe: the loop never ended (the stop condition compared window with n, and neither changed), the slice `seq[i:window-1]` was the wrong length and did not move with i, and the midpoint was wrong for i > 0. Rewrote with start and end that both advance by step.
  - sliding_oe returned [start, value] lists, which do not equal tuples in Python. Changed to tuples.
  - Returned the string "error" for a bad step, which looks like a normal result. Changed to raise ValueError.
  - Learned: `//` rounds down, so the midpoint of an even window (0 to 3) is 2, not 1.5. Convention: midpoint = (start + end) // 2.
* NEXT: Download the SARS-CoV-2 RefSeq genome from NCBI Virus (GenBank format) into genomes/ and record its accession and download date. Read it with Biopython and check the length against the NCBI page. Run cpg_oe and cpg_percent on the whole genome and compare with the papers (percent should be near 1.5).

## [2026-12-22]
* DID:
  - Downloaded the SARS-CoV-2 RefSeq genome from NCBI in GenBank format (NC_045512.2, Wuhan-Hu-1, complete genome, 29,903 bp; downloaded 2026-12-22). Checked the length and first 50 letters in Python against the NCBI record. Both matched.
  - Calculated whole-genome CpG O/E and CpG% for SARS-CoV-2. CpG% was compared with the published value (Subramanian 2021 reports 1.47%). I did not find a published O/E value to compare with.
  - Used sliding_oe and matplotlib to plot O/E against position with 500-nt windows (step 100) and 100-nt windows (step 25). Compared the two plots and chose 500-nt windows for the rest of the project.
  - Used shuffle to make a shuffled SARS-CoV-2 genome (same letters, random order, seed 1) and plotted it against the real genome as a control.
  - Downloaded 10 more RefSeq genomes in GenBank format (all 2026-12-22): Ebola virus (NC_002549.1), Zika virus (NC_035889.1), SARS-CoV-1 Tor2 (NC_004718.3), MERS-CoV (NC_019843.3), bat coronavirus BM48-31 (NC_014470.1), HCoV-OC43 (NC_006213.1), human respiratory syncytial virus (NC_038235.1), Sindbis virus (NC_001547.1), HIV-1 (NC_001802.1), HCoV-229E (NC_002645.1). Included several coronaviruses to compare within the family.
  - Edited analysis.py with a for loop over all 11 genomes. For each it saves a window plot, then builds a pandas table (length, CpG%, O/E, shuffled O/E, O/E ratio) saved as results/genome_table.csv. Also made a bar chart of whole-genome O/E per virus (results/oe_by_virus.png).
* GOT:
  - SARS-CoV-2: whole-genome O/E 0.4077, CpG% 1.468. The CpG% matches the published 1.47%. The shuffled genome had O/E 1.013.
  - 500/100 and 100/25 plots show the same overall pattern (real below shuffled), but the 100-nt plot is visually less clear. Likely cause: each 100-nt window holds few CG pairs, so values are noisier.
  - Real windows stay well below the shuffled control across most of the genome. There is a peak of about 1.18 near position 26,300 (E gene region), but the shuffled windows reach higher by chance (shuffled range about 0.48 to 1.45), so this peak is not convincing on its own. The long dips (down to 0.0 near position 12,000) are the stronger signal, since they fall below the shuffled minimum.
  - Table: all 11 genomes are below their shuffled controls (shuffled O/E 0.97 to 1.06). O/E ranges from about 0.21 (HIV-1 0.206, RSV 0.208) to 0.90 (Sindbis). Coronaviruses range 0.41 to 0.56, with SARS-CoV-2 lowest of them (0.41).
* BROKE/SURPRISED:
  - First combined plot showed only the shuffled genome under the real genome's label. Fixed by using separate variables for the real and shuffled lists and plotting both.
  - The loop first failed because iterating over the dictionary gives only the keys (needs .items()), and a gene variable overwrote the virus name inside the loop. Fixed both.
  - Had to widen the figure to (20, 4) for the 100-nt windows.
  - Surprised that Sindbis (0.90) is barely depleted, while HIV-1 and RSV (about 0.21) are the most depleted. Only one genome per virus, so this says nothing about alphaviruses in general.
* NEXT:
  - Write the README (question, methods, results, limits) and commit all files.
  - Shade genes on the SARS-CoV-2 plot to see where the dips fall.

## REFERENCES
** Settings **
** Accessions **
** Open questions **
