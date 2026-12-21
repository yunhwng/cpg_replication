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

## REFERENCES
** Settings **
** Accessions **
** Open questions **
