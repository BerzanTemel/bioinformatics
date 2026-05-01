import pandas as pd
import numpy as np

# EIIP değerleri (standart literatür tablosu)
EIIP_TABLE = {
    'A': 0.0373, 'C': 0.0829, 'D': 0.1263, 'E': 0.0058,
    'F': 0.0946, 'G': 0.0050, 'H': 0.0242, 'I': 0.0000,
    'K': 0.0371, 'L': 0.0000, 'M': 0.0823, 'N': 0.0036,
    'P': 0.0198, 'Q': 0.0761, 'R': 0.0959, 'S': 0.0829,
    'T': 0.0941, 'V': 0.0057, 'W': 0.0548, 'Y': 0.0516
}


def get_major_structure(struct_seq):
    """
    Structure dizisindeki en baskın (en çok geçen) karakter protein sınıfıdır.
    H → Helix
    E → Beta
    C → Coil
    """
    valid = [c for c in struct_seq if c in ['H', 'E', 'C']]
    if len(valid) == 0:
        return "C"
    return max(set(valid), key=valid.count)


def sequence_to_eiip(seq):
    """
    Diziyi EIIP vektörüne dönüştürür.
    Bilinmeyen karakter varsa 0.0 verilir.
    """
    return [EIIP_TABLE.get(aa, 0.0) for aa in seq]


def load_eiip_from_excel(excel_path):
    """
    PSSP.xlsx dosyasını okur:
    - Seq → EIIP vektörü
    - Structure → sınıf etiketi (H/E/C)
    Döner:
    X → list of EIIP vectors
    y → class labels
    ids → protein ID list
    """
    df = pd.read_excel(excel_path)

    ids = df["ID"].tolist()
    sequences = df["Seq"].tolist()
    structures = df["Structure"].tolist()

    # Sınıf belirleme
    y = [get_major_structure(s) for s in structures]

    # EIIP dönüşümü
    X = [sequence_to_eiip(seq) for seq in sequences]

    return X, y, ids
