import random
rng = random.Random(1)

def cpg_oe(seq):
    # Observed/expected CpG ratio for a DNA sequence
    seq = str(seq).upper()
    n = len(seq)

    if n < 2:
        return float("nan")

    c = seq.count("C")
    g = seq.count("G")

    if c == 0 or g == 0:
        return float("nan")

    cpg_o = seq.count("CG") / (n-1)
    cpg_e = (c/n)*(g/n)

    return cpg_o/cpg_e

def cpg_percent(seq):
    # CpG as a percentage of all dinucleotides

    seq = str(seq).upper()
    n = len(seq)

    if n < 2:
        return float("nan")
    
    per = 100*(seq.count("CG")/(n-1))

    return per

def sliding_oe(seq,window,step):
    # Return (window midpoint, O/E) pairs along a sequence

    seq = str(seq).upper()
    n = len(seq)
    w = int(window)
    s = int(step)
    sliding_list = []

    if n < 2:
        return sliding_list

    if s < 1 or w < 1:
        raise ValueError("window and step must be at least 1")

    start = 0
    end = start + w

    while True:
        if end <= n:
            sliding_seq = seq[start:end]

            midpoint = (start+end)//2
            oe_value = cpg_oe(sliding_seq)

            pair = (midpoint, oe_value)
        
            sliding_list.append(pair)

            start = start + s
            end = start + w
        else:
            return sliding_list

def shuffle(seq,rng):
    # Randomly shuffles sequence

    letters = list(seq)
    rng.shuffle(letters)
    return "".join(letters)
