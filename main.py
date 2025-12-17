import math

while True:
    nama_kendaraan = input('Masukkan nama kendaraan: ')

    if nama_kendaraan.isalpha():
        break
    else:
        print(f'Nama kendaraan harus berupa huruf saja!')


while True:
    jenis_kendaraan = input('Masukkan jenis kendaraan (motor/mobil): ').lower()

    if jenis_kendaraan in ('motor', 'mobil'):
        break
    else:
        print("Input salah! ketik 'motor' atau 'mobil'. ")


while True:
    try:
         durasi_parkir = float(input('Lama durasi parkir (jam): '))
         if durasi_parkir > 0:
             break
         print('Durasi harus lebih dari 0.')
    except ValueError:
        print('Input salah! Masukan angka (contoh: 2.5)')
   
tarif = 2000 if jenis_kendaraan == 'motor' else 5000

durasi_hitung = math.ceil(durasi_parkir)
tarif_akhir = tarif * durasi_hitung

if durasi_parkir >= 5:
    tarif_akhir *= 0.9
    diskon_info = 'Diskon 10%'
else:
    diskon_info = "Tidak ada diskon"

print("===== STRUK PARKIR =====")
print(f"Nama kendaraan : {nama_kendaraan}")
print(f"Jenis          : {jenis_kendaraan}")
print(f"Durasi Asli    : {durasi_parkir} jam")
print(f"Durasi Hitung  : {durasi_hitung} jam")
print(f"Diskon         : {diskon_info}")
print(f"Total biaya    : Rp {tarif_akhir:.2f}")
print("========================")

    




