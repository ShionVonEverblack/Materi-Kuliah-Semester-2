# Di Python, kita tidak perlu mengimpor library untuk list standar
# Struktur list di Python analog dengan std::vector di C++

def main():
    # Inisialisasi list (vektor)
    groceries = ["Apples", "Bananas", "Cucumbers", "Dates", "Elderberries"]
    
    # Mendapatkan ukuran list
    n = len(groceries)
    
    # Loop dengan struktur yang sama (menggunakan indeks)
    for i in range(n):
        # id(objek) memberikan alamat memori/identitas unik objek dalam bentuk integer
        # hex() digunakan untuk mengubahnya ke format heksadesimal agar mirip output C++
        print(f"{groceries[i]} located in {hex(id(groceries[i]))}")

if __name__ == "__main__":
    main()