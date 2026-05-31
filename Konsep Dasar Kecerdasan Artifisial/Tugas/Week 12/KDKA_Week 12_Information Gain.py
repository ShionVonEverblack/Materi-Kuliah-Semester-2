import math

def hitung_entropy(jumlah_positif, jumlah_negatif):
    total_data = jumlah_positif + jumlah_negatif

    if total_data == 0:
        return 0

    peluang_positif = jumlah_positif / total_data if jumlah_positif else 0
    peluang_negatif = jumlah_negatif / total_data if jumlah_negatif else 0

    entropy = 0
    if peluang_positif > 0:
        entropy -= peluang_positif * math.log2(peluang_positif)
    if peluang_negatif > 0:
        entropy -= peluang_negatif * math.log2(peluang_negatif)

    return entropy


jumlah_subset = int(input("Masukkan jumlah subset: "))

data_subset = []
total_positif = 0
total_negatif = 0

for urutan in range(1, jumlah_subset + 1):
    print(f"\nSubset ke-{urutan}")
    positif = int(input("Jumlah positif: "))
    negatif = int(input("Jumlah negatif: "))

    data_subset.append((positif, negatif))
    total_positif += positif
    total_negatif += negatif

entropy_root = hitung_entropy(total_positif, total_negatif)

total_data = total_positif + total_negatif
weighted_entropy = 0

for positif, negatif in data_subset:
    total_subset = positif + negatif
    weighted_entropy += (total_subset / total_data) * hitung_entropy(positif, negatif)

information_gain = entropy_root - weighted_entropy

print("\nEntropy root:", round(entropy_root, 4))
print("Nilai information gain:", round(information_gain, 4))