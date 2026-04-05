import math

def hitung_distribusi_frekuensi(daftar_data):
    # Mengurutkan data
    daftar_data.sort()
    jumlah_data = len(daftar_data)
    nilai_minimum = daftar_data[0] # Mengambil nilai minimum dari list
    nilai_maksimum = daftar_data[-1] # Mengambil nilai maksimum dari list
    rentang_data = nilai_maksimum - nilai_minimum # Operasi float - float
    
    # Menentukan jumlah kelas (k) menggunakan rumus Sturges
    jumlah_kelas = round(1 + 3.322 * math.log10(jumlah_data))
    
    # Menentukan lebar kelas (w)
    lebar_kelas = math.ceil(rentang_data / jumlah_kelas)
    
    # --- MENAMPILKAN STATISTIK ---
    print("\n" + "^"*40)
    print("STATISTIK DESKRIPTIF")
    print("^"*40)
    print(f"Jumlah Data (n)  : {jumlah_data}")
    print(f"Nilai Minimum    : {nilai_minimum}")
    print(f"Nilai Maksimum   : {nilai_maksimum}")
    print(f"Jangkauan (Range): {rentang_data}")
    print(f"Jumlah Kelas (k) : {jumlah_kelas}  (1 + 3.322 * log({jumlah_data}))")
    print(f"Lebar Interval(w): {lebar_kelas}  (ceil({rentang_data}/{jumlah_kelas}))")
    print("^"*40)
    
    # Membangun kelas interval dan menghitung frekuensi
    kelas_interval = []
    frekuensi = []
    batas_bawah = nilai_minimum
    
    for i in range(jumlah_kelas):
        batas_atas = batas_bawah + lebar_kelas
        # Menyeesuaikan rentang terakhir agar nilai maksimum tercakup secara tepat.
        if i == jumlah_kelas - 1:
            jumlah = sum(1 for x in daftar_data if batas_bawah <= x <= batas_atas)
            kelas_interval.append(f"{batas_bawah} - {batas_atas}")
        else:
            jumlah = sum(1 for x in daftar_data if batas_bawah <= x < batas_atas)
            # Menggunakan format -1 untuk tampilan angka bulat jika inputnya cenderung berupa bilangan bulat.
            kelas_interval.append(f"{batas_bawah} - {batas_atas - (1 if all(d == int(d) for d in daftar_data) else 0.01)}") 

        frekuensi.append(jumlah)
        batas_bawah = batas_atas
        

    return kelas_interval, frekuensi, jumlah_data

def tampilkan_tabel(kelas_interval, frekuensi, jumlah_data):
    print("\n" + "="*40)
    print(f"{'Kelas Interval':<20} | {'Frekuensi':<15}")
    print("="*40)
    for c, f in zip(kelas_interval, frekuensi):
        print(f"{c:<20} | {f:<15}")
    print("="*40)
    print(f"{'Total':<20} | {jumlah_data:<15}")
    print("="*40)

# Program Utama
print("Aplikasi Distribusi Frekuensi Statistik")
print("Silakan masukkan 30 data numerik.")

daftar_data = []
jumlah_data_diperlukan = 30

while len(daftar_data) < jumlah_data_diperlukan:
    try:
        pesan_input = f"Masukkan data ke-{len(daftar_data) + 1}: "
        input_pengguna = input(pesan_input)
        nilai = float(input_pengguna)
        daftar_data.append(nilai)
    except ValueError:
        print("Input tidak valid. Harap masukkan angka saja.")

print("\nData terkumpul. Melakukan perhitungan...")

try:
    kelas_interval, frekuensi, jumlah_data = hitung_distribusi_frekuensi(daftar_data)
    tampilkan_tabel(kelas_interval, frekuensi, jumlah_data)

    # Interpretasi Hasil
    print("\n" + "#"*40)
    print("INTERPRETASI DATA")
    
    # Mencari frekuensi tertinggi
    frekuensi_maksimum = max(frekuensi)
    indeks_frekuensi_maksimum = [i for i, f in enumerate(frekuensi) if f == frekuensi_maksimum]
    kelas_frekuensi_maksimum = [kelas_interval[i] for i in indeks_frekuensi_maksimum]

    print(f"Kelas dengan Frekuensi TERTINGGI ({frekuensi_maksimum}):")
    for kelas in kelas_frekuensi_maksimum:
        print(f"  - {kelas}")
    
    print("#"*40)

except Exception as e:
    print(f"Terjadi kesalahan saat pemrosesan: {e}")
