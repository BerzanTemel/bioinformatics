from chou_fasman import run_chou_fasman
from eiip import load_eiip_from_excel
import pandas as pd
import numpy as np


def main():
    # -------------------------------
    # 1) CHOU–FASMAN AŞAMASI
    # -------------------------------

    fasta_path = "data/proteinStructure.fasta"
    print("\n--- Chou-Fasman işlemi başlatılıyor... ---")

    classes = run_chou_fasman(fasta_path)

    print("\n--- CHOU-FASMAN SINIFLANDIRMA SONUÇLARI ---")
    for pid, cls in classes.items():
        print(f"{pid}: {cls}")

    df_cf = pd.DataFrame(list(classes.items()), columns=["Protein_ID", "Class"])
    df_cf.to_csv("chou_fasman_classes.csv", index=False)

    print("\nChou–Fasman işlemi tamamlandı.")
    print("chou_fasman_classes.csv oluşturuldu.")

    # -------------------------------
    # 2) EIIP SAYISALLAŞTIRMA AŞAMASI
    # -------------------------------

    print("\n--- EIIP sayısallaştırma başlatılıyor... ---")

    excel_path = "data/PSSP.xlsx"
    X, y, ids = load_eiip_from_excel(excel_path)

    # numpy dosyalarına kaydediyoruz
    np.save("eiip_vectors.npy", np.array(X, dtype=object))
    np.save("eiip_labels.npy", np.array(y))
    np.save("eiip_ids.npy", np.array(ids))

    print("\n--- EIIP SAYISALLAŞTIRMA TAMAMLANDI ---")
    print("Oluşturulan dosyalar:")
    print(" - eiip_vectors.npy")
    print(" - eiip_labels.npy")
    print(" - eiip_ids.npy")

    print("\nAşama 2 başarıyla tamamlandı. SVM aşamasına geçmeye hazırsınız.")


if __name__ == "__main__":
    main()
