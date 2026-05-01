import os

CF_PARAMS = {
    'A': {'Pa': 1.42, 'Pb': 0.83, 'Pt': 0.66},
    'R': {'Pa': 0.98, 'Pb': 0.93, 'Pt': 0.95},
    'N': {'Pa': 0.67, 'Pb': 0.89, 'Pt': 1.56},
    'D': {'Pa': 1.01, 'Pb': 0.54, 'Pt': 1.46},
    'C': {'Pa': 0.70, 'Pb': 1.19, 'Pt': 1.19},
    'Q': {'Pa': 1.11, 'Pb': 1.10, 'Pt': 0.98},
    'E': {'Pa': 1.51, 'Pb': 0.37, 'Pt': 0.74},
    'G': {'Pa': 0.57, 'Pb': 0.75, 'Pt': 1.64},
    'H': {'Pa': 1.00, 'Pb': 0.87, 'Pt': 0.95},
    'I': {'Pa': 1.08, 'Pb': 1.60, 'Pt': 0.47},
    'L': {'Pa': 1.21, 'Pb': 1.30, 'Pt': 0.59},
    'K': {'Pa': 1.16, 'Pb': 0.74, 'Pt': 1.01},
    'M': {'Pa': 1.45, 'Pb': 1.05, 'Pt': 0.60},
    'F': {'Pa': 1.13, 'Pb': 1.38, 'Pt': 0.60},
    'P': {'Pa': 0.57, 'Pb': 0.55, 'Pt': 1.52},
    'S': {'Pa': 0.77, 'Pb': 0.75, 'Pt': 1.43},
    'T': {'Pa': 0.83, 'Pb': 1.19, 'Pt': 0.96},
    'W': {'Pa': 1.08, 'Pb': 1.37, 'Pt': 0.96},
    'Y': {'Pa': 0.69, 'Pb': 1.47, 'Pt': 1.14},
    'V': {'Pa': 1.06, 'Pb': 1.70, 'Pt': 0.50}
}


def read_fasta(fasta_path):
    proteins = {}
    current_id = None
    seq = []

    with open(fasta_path, "r") as f:
        for line in f:
            line = line.strip()
            if line.startswith(">"):
                if current_id:
                    proteins[current_id] = "".join(seq)
                current_id = line[1:]
                seq = []
            else:
                seq.append(line)

        if current_id:
            proteins[current_id] = "".join(seq)

    return proteins


def chou_fasman_classify(sequence):
    total_pa = 0
    total_pb = 0
    total_pt = 0
    count = 0

    for aa in sequence:
        if aa not in CF_PARAMS:
            continue

        total_pa += CF_PARAMS[aa]['Pa']
        total_pb += CF_PARAMS[aa]['Pb']
        total_pt += CF_PARAMS[aa]['Pt']
        count += 1

    if count == 0:
        return "C"

    avg_pa = total_pa / count
    avg_pb = total_pb / count
    avg_pt = total_pt / count

    if max(avg_pa, avg_pb, avg_pt) == avg_pa:
        return "H"
    elif max(avg_pa, avg_pb, avg_pt) == avg_pb:
        return "E"
    else:
        return "C"


def run_chou_fasman(fasta_path):
    proteins = read_fasta(fasta_path)
    classes = {}

    for pid, seq in proteins.items():
        classes[pid] = chou_fasman_classify(seq)

    return classes
