import numpy as np

# Data penjualan dalam bentuk matriks
data = np.array([
    [120, 150, 130, 170, 200, 190],  # Produk A
    [80, 100, 90, 110, 130, 120],    # Produk B
    [200, 210, 190, 180, 220, 210]   # Produk C
])

nama_produk = ["Produk A", "Produk B", "Produk C"]

print("Data penjualan dalam matriks:")
print(data)
for i in range(len(data)):
    print(f"{nama_produk[i]} :{data[i]}")

def JumlahPenjualan(produk):
    total = 0
    for nilai in produk:
        total += nilai
    return total

def BulanTinggiRendah(produk):
    bulanTertinggi = 0
    bulanTerendah = 0
    nilaiTertinggi = produk[0]
    nilaiTerendah = produk[0]
    
    for i in range(len(produk)):
        if produk[i] > nilaiTertinggi:
            nilaiTertinggi = produk[i]
            bulanTertinggi = i
        if produk[i] < nilaiTerendah:
            nilaiTerendah = produk[i]
            bulanTerendah = i
            
    return (f"Tertinggi Bulan ke-{bulanTertinggi+1} ({nilaiTertinggi}), "
            f"Terendah Bulan ke-{bulanTerendah+1} ({nilaiTerendah})")

def Lonjakan(produk, namaProduk):
    total = 0
    for nilai in produk:
        total += nilai
    mean = total / len(produk)
    
    total_selisih_kuadrat = 0
    for nilai in produk:
        total_selisih_kuadrat += (nilai - mean) ** 2
    std_dev = (total_selisih_kuadrat / len(produk)) ** 0.5
    
    ambangBatas = mean + 1.5 * std_dev
    
    print(f"\n{namaProduk}:")
    print(f"Rata-rata: {mean:.2f}")
    print(f"Standar deviasi: {std_dev:.2f}")
    print(f"Ambang batas lonjakan: {ambangBatas:.2f}")
    
    bulanLonjakan = []
    nilaiLonjakan = []
    for i in range(len(produk)):
        if produk[i] > ambangBatas:
            bulanLonjakan.append(i + 1)
            nilaiLonjakan.append(produk[i])
    
    if bulanLonjakan:
        print(f"LONJAKAN DITEMUKAN di bulan: {bulanLonjakan}")
        print(f"Nilai lonjakan: {nilaiLonjakan}")
    else:
        print("Tidak ada lonjakan yang signifikan")

# Analisis total penjualan
print("\nTotal penjualan per produk:")
print("=" * 50)

for i in range(len(data)):
    total = JumlahPenjualan(data[i])
    print(f"{nama_produk[i]} : {total}")

# Analisis bulan ekstrem
print("\nBulan dengan Penjualan Tertinggi dan Terendah:")
print("=" * 50)

for i in range(len(data)):
    hasil = BulanTinggiRendah(data[i])
    print(f"{nama_produk[i]}: {hasil}")

# Analisis lonjakan
print("\nAnalisis Lonjakan Penjualan:")
print("=" * 50)

for i in range(len(data)):
    Lonjakan(data[i], nama_produk[i])
