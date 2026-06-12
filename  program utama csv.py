# Dzimar Hadiyan Rashif
# 5520101225003
def baca_file(nama_file):
    data = {}

    try:
        with open(nama_file, "r") as file:
            next(file)  # Melewati header

            for baris in file:
                baris_bersih = baris.strip()

                if not baris_bersih:
                    continue

                nim, nama, usia, alamat, nilai = baris_bersih.split(",")

                data[nim] = {
                    "nama": nama,
                    "usia": int(usia),
                    "alamat": alamat,
                    "nilai": float(nilai)
                }

        return data

    except FileNotFoundError:
        print("File tidak ditemukan.")
        return {}

    except Exception as e:
        print("Terjadi kesalahan:", e)
        return {}


def hitung_rata_rata(data):
    if len(data) == 0:
        return 0

    total = 0

    for mahasiswa in data.values():
        total += mahasiswa["nilai"]

    return total / len(data)


def nilai_tertinggi(data):
    nim_maks = max(data, key=lambda x: data[x]["nilai"])

    return nim_maks, data[nim_maks]


def nilai_terendah(data):
    nim_min = min(data, key=lambda x: data[x]["nilai"])

    return nim_min, data[nim_min]


def simpan_hasil(nama_file, rata, nim_maks, maks, nim_min, minim):
    try:
        with open(nama_file, "w") as file:
            file.write(f"Rata-rata nilai mahasiswa = {rata:.2f}\n\n")

            file.write("Nilai Tertinggi\n")
            file.write(f"NIM   : {nim_maks}\n")
            file.write(f"Nama  : {maks['nama']}\n")
            file.write(f"Nilai : {maks['nilai']}\n\n")

            file.write("Nilai Terendah\n")
            file.write(f"NIM   : {nim_min}\n")
            file.write(f"Nama  : {minim['nama']}\n")
            file.write(f"Nilai : {minim['nilai']}\n")

        print("\nHasil berhasil disimpan ke file hasil.txt")

    except Exception as e:
        print("Gagal menyimpan file:", e)


def main():
    nama_file = input("Masukkan nama file: ")

    data = baca_file(nama_file)

    if data:
        print("\nDATA MAHASISWA")
        print("{:<8} {:<18} {:<6} {:<20} {:<8}".format(
            "NIM", "Nama", "Usia", "Alamat", "Nilai"))

        for nim, info in data.items():
            print("{:<8} {:<18} {:<6} {:<20} {:<8}".format(
                nim,
                info["nama"],
                info["usia"],
                info["alamat"],
                info["nilai"]
            ))

        rata = hitung_rata_rata(data)
        print(f"\nRata-rata nilai : {rata:.2f}")

        nim_maks, maks = nilai_tertinggi(data)
        print("\nNilai Tertinggi")
        print("NIM   :", nim_maks)
        print("Nama  :", maks["nama"])
        print("Nilai :", maks["nilai"])

        nim_min, minim = nilai_terendah(data)
        print("\nNilai Terendah")
        print("NIM   :", nim_min)
        print("Nama  :", minim["nama"])
        print("Nilai :", minim["nilai"])

        simpan_hasil(
            "hasil.txt",
            rata,
            nim_maks,
            maks,
            nim_min,
            minim
        )


main()