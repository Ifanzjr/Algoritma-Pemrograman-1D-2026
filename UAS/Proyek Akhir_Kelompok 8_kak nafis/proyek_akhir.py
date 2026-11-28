STOK_MENIPIS = 2
JUMLAH_MEJA = 20
KATEGORI = ("Makanan", "Minuman", "Dessert")

def data_awal():
    menu_awal = [
        {"id": "M001", "nama": "Nasi Goreng", "kategori": "Makanan", "harga": 15000, "stok": 20},
        {"id": "M002", "nama": "Mie Goreng", "kategori": "Makanan", "harga": 13000, "stok": 15},
        {"id": "M003", "nama": "Es Teh", "kategori": "Minuman", "harga": 5000, "stok": 30},
        {"id": "M004", "nama": "Jus Jeruk", "kategori": "Minuman", "harga": 8000, "stok": 20},
        {"id": "M005", "nama": "Puding Cokelat", "kategori": "Dessert", "harga": 7000, "stok": 12}
    ]
    return menu_awal, []


def input_teks(pesan):
    while True:
        teks = input(pesan).strip()
        if teks != "":
            return teks
        print("Input tidak boleh kosong!")


def input_angka(pesan, batas_minimum=0):
    while True:
        try:
            angka = int(input(pesan))
            if angka < batas_minimum:
                print("Angka minimal adalah", batas_minimum)
            else:
                return angka
        except ValueError:
            print("Input harus berupa bilangan bulat!")


def input_yn(pesan):
    while True:
        jawaban = input(pesan).strip().lower()
        if jawaban == "y" or jawaban == "n":
            return jawaban
        print("Jawab dengan y atau n!")


def pilih_kategori():
    print("\nPilih kategori:")
    for nomor in range(len(KATEGORI)):
        print(str(nomor + 1) + ".", KATEGORI[nomor])

    while True:
        pilihan = input_angka("Pilih kategori: ", 1)
        if pilihan <= len(KATEGORI):
            return KATEGORI[pilihan - 1]
        print("Pilihan kategori tidak tersedia!")


def cari_menu(daftar_menu, id_menu):
    for item in daftar_menu:
        if item["id"].lower() == id_menu.lower():
            return item
    return None


def cari_pesanan(daftar_pesanan, id_pesanan):
    for pesanan in daftar_pesanan:
        if pesanan["id"].lower() == id_pesanan.lower():
            return pesanan
    return None

def buat_id(daftar_data, awalan):
    terbesar = 0
    for data in daftar_data:
        angka = data["id"][len(awalan):]
        if data["id"].startswith(awalan) and angka.isdigit():
            terbesar = max(terbesar, int(angka))
    return awalan + str(terbesar + 1).zfill(3)

def nama_menu_ada(daftar_menu, nama, abaikan=None):
    for item in daftar_menu:
        if item is not abaikan and item["nama"].lower() == nama.lower():
            return True
    return False


def menu_dipakai_pesanan(daftar_pesanan, id_menu):
    for pesanan in daftar_pesanan:
        if pesanan["status"] == "Belum Lunas":
            for detail in pesanan["detail"]:
                if detail["id_menu"] == id_menu:
                    return True
    return False


def tambah_menu(daftar_menu):
    print("\n--- TAMBAH MENU ---")
    id_menu = buat_id(daftar_menu, "M")
    while True:
        nama = input_teks("Nama menu: ")
        if nama_menu_ada(daftar_menu, nama):
            print("Nama menu sudah ada. Gunakan nama lain.")
        else:
            break
    kategori = pilih_kategori()
    harga = input_angka("Harga menu: Rp", 1)
    stok = input_angka("Stok awal: ", 0)

    menu_baru = {
        "id": id_menu,
        "nama": nama,
        "kategori": kategori,
        "harga": harga,
        "stok": stok
    }

    daftar_menu.append(menu_baru)
    print("Menu berhasil ditambahkan dengan ID", id_menu)


def tampilkan_menu(daftar_menu):
    print("\n================ DAFTAR MENU ================")

    if len(daftar_menu) == 0:
        print("Belum ada data menu.")
        return

    kategori_unik = set()
    for item in daftar_menu:
        kategori_unik.add(item["kategori"])

    print("Kategori tersedia:", ", ".join(sorted(kategori_unik)))

    kosong = set(KATEGORI) - kategori_unik
    if len(kosong) > 0:
        print("Kategori belum punya menu:", ", ".join(sorted(kosong)))

    print("-" * 75)
    print("{:<8} {:<22} {:<12} {:>12} {:>8}".format(
        "ID", "Nama", "Kategori", "Harga", "Stok"))
    print("-" * 75)

    for item in daftar_menu:
        print("{:<8} {:<22} {:<12} {:>12,} {:>8}".format(
            item["id"], item["nama"], item["kategori"],
            item["harga"], item["stok"]))

    print("-" * 75)

def notifikasi_stok(daftar_menu):
    menipis = []
    for item in daftar_menu:
        if item["stok"] <= STOK_MENIPIS:
            menipis.append(item)

    if len(menipis) == 0:
        return

    print("\n!!! NOTIFIKASI STOK MENIPIS !!!")
    for item in menipis:
        if item["stok"] == 0:
            print(" -", item["nama"], ": HABIS")
        else:
            print(" -", item["nama"], ": sisa", item["stok"])

    
           
def ubah_menu(daftar_menu):
    print("\n--- UBAH MENU ---")
    
    if len (daftar_menu) == 0 :
        print("belum ada data menu")
        return

    for item in daftar_menu:
        print(f"{item['id']:<8} {item['nama']:<22} {item['kategori']:<12} {item['harga']:>12,} {item['stok']:>8}")
        print("-" * 65)

    id_menu = input_teks("Masukkan ID menu: ")
    item = cari_menu(daftar_menu, id_menu)

    if item is None:
        print("Menu tidak ditemukan.")
        return

    print("Menu dipilih:", item["nama"])
    print("1. Ubah nama")
    print("2. Ubah kategori")
    print("3. Ubah harga")
    print("4. Ubah stok")
    print("5. kembali")

    pilihan = input_angka("Pilih perubahan: ", 1)

    if pilihan == 1:
        while True:
            nama_baru = input_teks("Nama baru: ")
            if nama_menu_ada(daftar_menu, nama_baru, item):
                print("Nama menu sudah ada. Gunakan nama lain.")
            else:
                item["nama"] = nama_baru
                break
    elif pilihan == 2:
        item["kategori"] = pilih_kategori()
    elif pilihan == 3:
        item["harga"] = input_angka("Harga baru: Rp", 1)
    elif pilihan == 4:
        item["stok"] = input_angka("Stok baru: ", 0)
    elif pilihan == 5:
        return

    else:
        print("Pilihan tidak tersedia.")
        return 

    print("Data menu berhasil diperbarui.")


def hapus_menu(daftar_menu, daftar_pesanan):
    print("\n--- HAPUS MENU ---")
    id_menu = input_teks("Masukkan ID menu: ")
    item = cari_menu(daftar_menu, id_menu)

    if item is None:
        print("Menu tidak ditemukan.")
        return

    if menu_dipakai_pesanan(daftar_pesanan, item["id"]):
        print("Menu masih ada di pesanan yang belum lunas, tidak dapat dihapus.")
        return

    konfirmasi = input_yn("Yakin menghapus " + item["nama"] + "? (y/n): ")
    if konfirmasi == "y":
        daftar_menu.remove(item)
        print("Menu berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def kelola_menu(daftar_menu, daftar_pesanan):
    while True:
        print("\n========== KELOLA DATA MENU ==========")
        print("1. Tambah menu")
        print("2. tampilkan menu")
        print("3. Ubah menu")
        print("4. Hapus menu")
        print("5. Kembali")

        pilihan = input_angka("Pilih menu: ", 1)

        if pilihan == 1:
            tambah_menu(daftar_menu)
        elif pilihan == 2:
            tampilkan_menu(daftar_menu)
        elif pilihan == 3:
            ubah_menu(daftar_menu)
        elif pilihan == 4:
            hapus_menu(daftar_menu, daftar_pesanan)
        elif pilihan == 5:
            break
        else:
            print("Pilihan tidak tersedia.")

def meja_terpakai(daftar_pesanan, nomor_meja, abaikan_id=None):
    for pesanan in daftar_pesanan:
        if pesanan["status"] == "Belum Lunas" and pesanan["meja"] == nomor_meja:
            if pesanan["id"] != abaikan_id:
                return True
    return False

def input_meja(daftar_pesanan, abaikan_id=None):
    while True:
        nomor_meja = input_angka("Nomor meja (1-" + str(JUMLAH_MEJA) + "): ", 1)
        if nomor_meja > JUMLAH_MEJA:
            print("Nomor meja maksimal", JUMLAH_MEJA)
        elif meja_terpakai(daftar_pesanan, nomor_meja, abaikan_id):
            print("Meja", nomor_meja, "sedang dipakai pesanan lain. Pilih meja lain.")
        else:
            return nomor_meja

def buat_pesanan(daftar_menu, daftar_pesanan):
    print("\n--- BUAT PESANAN ---")

    if len(daftar_menu) == 0:
        print("Belum ada menu yang dapat dipesan.")
        return

    nama_pelanggan = input_teks("Nama pelanggan: ")
    nomor_meja = input_meja(daftar_pesanan)
    detail_pesanan = []

    while True:
        tampilkan_menu(daftar_menu)
        id_menu = input("Masukkan ID menu (0 untuk selesai): ").strip()

        if id_menu == "0":
            break

        item = cari_menu(daftar_menu, id_menu)

        if item is None:
            print("ID menu tidak ditemukan.")
            continue

        if item["stok"] == 0:
            print("Stok menu sedang habis.")
            continue

        jumlah = input_angka("Jumlah pesanan: ", 1)

        if jumlah > item["stok"]:
            print("Stok tidak mencukupi. Stok tersedia:", item["stok"])
            continue

        # Simpan nama dan harga saat transaksi dibuat.
        detail = {
            "id_menu": item["id"],
            "nama": item["nama"],
            "harga": item["harga"],
            "jumlah": jumlah
        }
        detail_pesanan.append(detail)
        item["stok"] -= jumlah
        print("Menu berhasil dimasukkan ke pesanan.")

        lanjut = input_yn("Tambah menu lain? (y/n): ")
        if lanjut != "y":
            break

    if len(detail_pesanan) == 0:
        print("Pesanan tidak dibuat karena belum ada item.")
        return

    id_pesanan = buat_id(daftar_pesanan, "P")
    pesanan_baru = {
        "id": id_pesanan,
        "pelanggan": nama_pelanggan,
        "meja": nomor_meja,
        "detail": detail_pesanan,
        "status": "Belum Lunas",
        "total": 0,
        "diskon": 0,
        "bayar": 0,
        "kembalian": 0
    }

    daftar_pesanan.append(pesanan_baru)
    print("Pesanan berhasil dibuat dengan ID", id_pesanan)

def hitung_subtotal(pesanan):
    subtotal = 0
    for item in pesanan["detail"]:
        subtotal += item["harga"] * item["jumlah"]
    return subtotal


def tampilkan_pesanan(daftar_pesanan):
    print("\n================ DAFTAR PESANAN ================")

    if len(daftar_pesanan) == 0:
        print("Belum ada pesanan.")
        return

    for pesanan in daftar_pesanan:
        print("\nID:", pesanan["id"])
        print("Pelanggan:", pesanan["pelanggan"])
        print("Meja:", pesanan["meja"])
        print("Status:", pesanan["status"])
        print("Rincian:")
        for item in pesanan["detail"]:
            jumlah_harga = item["harga"] * item["jumlah"]
            print(" -", item["nama"], "x", item["jumlah"],
                  "=", "Rp{:,.0f}".format(jumlah_harga))

        print("Subtotal: Rp{:,.0f}".format(hitung_subtotal(pesanan)))
        if pesanan["status"] == "Lunas":
            print("Total dibayar: Rp{:,.0f}".format(pesanan["total"]))



def tampilkan_rincian(pesanan):
    print("\nPesanan", pesanan["id"], "-", pesanan["pelanggan"], "(Meja", pesanan["meja"], ")")
    print("-" * 52)
    print("{:<4} {:<20} {:>5} {:>10} {:>10}".format(
        "No", "Menu", "Qty", "Harga", "Jumlah"))
    print("-" * 52)
    for nomor in range(len(pesanan["detail"])):
        item = pesanan["detail"][nomor]
        print("{:<4} {:<20} {:>5} {:>10,} {:>10,}".format(
            nomor + 1, item["nama"], item["jumlah"],
            item["harga"], item["harga"] * item["jumlah"]))
    print("-" * 52)
    print("Subtotal: Rp{:,.0f}".format(hitung_subtotal(pesanan)))


def pilih_item_pesanan(pesanan):
    nomor = input_angka("Nomor item: ", 1)
    if nomor > len(pesanan["detail"]):
        print("Nomor item tidak tersedia.")
        return None
    return pesanan["detail"][nomor - 1]


def ubah_pesanan(daftar_menu, daftar_pesanan):
    print("\n--- UBAH PESANAN ---")
    id_pesanan = input_teks("Masukkan ID pesanan: ")
    pesanan = cari_pesanan(daftar_pesanan, id_pesanan)

    if pesanan is None:
        print("Pesanan tidak ditemukan.")
        return

    if pesanan["status"] == "Lunas":
        print("Pesanan yang sudah lunas tidak dapat diubah.")
        return

    while True:
        tampilkan_rincian(pesanan)
        print("1. Ubah jumlah item")
        print("2. Hapus item")
        print("3. Tambah item")
        print("4. Ubah nama pelanggan / meja")
        print("5. Selesai")

        pilihan = input_angka("Pilih: ", 1)

        if pilihan == 1:
            detail = pilih_item_pesanan(pesanan)
            if detail is None:
                continue
            item_menu = cari_menu(daftar_menu, detail["id_menu"])
            if item_menu is None:
                print("Menu ini sudah dihapus dari daftar menu, jumlah tidak bisa diubah.")
                continue

            tersedia = item_menu["stok"] + detail["jumlah"]
            jumlah_baru = input_angka("Jumlah baru: ", 1)
            if jumlah_baru > tersedia:
                print("Stok tidak mencukupi. Maksimal:", tersedia)
                continue

            item_menu["stok"] = tersedia - jumlah_baru
            detail["jumlah"] = jumlah_baru
            print("Jumlah berhasil diubah.")

        elif pilihan == 2:
            if len(pesanan["detail"]) == 1:
                print("Pesanan hanya punya 1 item. Gunakan menu Hapus Pesanan.")
                continue
            detail = pilih_item_pesanan(pesanan)
            if detail is None:
                continue
            item_menu = cari_menu(daftar_menu, detail["id_menu"])
            if item_menu is not None:
                item_menu["stok"] += detail["jumlah"]
            pesanan["detail"].remove(detail)
            print("Item berhasil dihapus dari pesanan.")

        elif pilihan == 3:
            tampilkan_menu(daftar_menu)
            id_menu = input_teks("Masukkan ID menu: ")
            item_menu = cari_menu(daftar_menu, id_menu)

            if item_menu is None:
                print("ID menu tidak ditemukan.")
                continue
            if item_menu["stok"] == 0:
                print("Stok menu sedang habis.")
                continue

            jumlah = input_angka("Jumlah pesanan: ", 1)
            if jumlah > item_menu["stok"]:
                print("Stok tidak mencukupi. Stok tersedia:", item_menu["stok"])
                continue

            # Jika menu sudah ada di pesanan, jumlahnya digabung.
            sudah_ada = None
            for detail in pesanan["detail"]:
                if detail["id_menu"] == item_menu["id"]:
                    sudah_ada = detail
                    break

            if sudah_ada is not None:
                sudah_ada["jumlah"] += jumlah
            else:
                pesanan["detail"].append({
                    "id_menu": item_menu["id"],
                    "nama": item_menu["nama"],
                    "harga": item_menu["harga"],
                    "jumlah": jumlah
                })
            item_menu["stok"] -= jumlah
            print("Item berhasil ditambahkan.")

        elif pilihan == 4:
            print("Pelanggan saat ini:", pesanan["pelanggan"])
            pesanan["pelanggan"] = input_teks("Nama pelanggan baru: ")
            pesanan["meja"] = input_meja(daftar_pesanan, pesanan["id"])
            print("Data pelanggan berhasil diperbarui.")

        elif pilihan == 5:
            print("Perubahan pesanan selesai.")
            break

        else:
            print("Pilihan tidak tersedia.")


def hapus_pesanan(daftar_menu, daftar_pesanan):
    print("\n--- HAPUS PESANAN ---")
    id_pesanan = input_teks("Masukkan ID pesanan: ")
    pesanan = cari_pesanan(daftar_pesanan, id_pesanan)

    if pesanan is None:
        print("Pesanan tidak ditemukan.")
        return

    if pesanan["status"] == "Lunas":
        print("Pesanan yang sudah lunas tidak dapat dihapus.")
        return

    konfirmasi = input_yn("Yakin menghapus pesanan ini? (y/n): ")

    if konfirmasi == "y":
        # Stok dikembalikan jika pesanan belum dibayar.
        if pesanan["status"] == "Belum Lunas":
            for detail in pesanan["detail"]:
                item_menu = cari_menu(daftar_menu, detail["id_menu"])
                if item_menu is not None:
                    item_menu["stok"] += detail["jumlah"]

        daftar_pesanan.remove(pesanan)
        print("Pesanan berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")

# ======================== TRANSAKSI DAN LAPORAN ========================
def pembayaran(daftar_pesanan):
    print("\n--- TRANSAKSI PEMBAYARAN ---")
    id_pesanan = input_teks("Masukkan ID pesanan: ")
    pesanan = cari_pesanan(daftar_pesanan, id_pesanan)

    if pesanan is None:
        print("Pesanan tidak ditemukan.")
        return

    if pesanan["status"] == "Lunas":
        print("Pesanan ini sudah dibayar.")
        return

    subtotal = hitung_subtotal(pesanan)

    # Diskon 10% diberikan untuk subtotal minimal Rp100.000.
    if subtotal >= 100000:
        diskon = subtotal * 10 // 100
    else:
        diskon = 0

    total = subtotal - diskon

    print("\n" + "=" * 52)
    print("                 STRUK PEMBAYARAN")
    print("=" * 52)
    print("ID Pesanan :", pesanan["id"])
    print("Pelanggan  :", pesanan["pelanggan"])
    print("Meja       :", pesanan["meja"])
    print("-" * 52)
    print("{:<20} {:>4} {:>12} {:>12}".format(
        "Menu", "Stok", "Harga", "Jumlah"))
    print("-" * 52)

    for item in pesanan["detail"]:
        jumlah_harga = item["harga"] * item["jumlah"]
        print("{:<20} {:>4} {:>12,} {:>12,}".format(
            item["nama"], item["jumlah"], item["harga"], jumlah_harga))

    print("-" * 52)
    print("Subtotal : Rp{:,.0f}".format(subtotal))
    print("Diskon   : Rp{:,.0f}".format(diskon))
    print("Total    : Rp{:,.0f}".format(total))
    print("=" * 52)

    uang_bayar = input_angka("Uang pembayaran: Rp", 0)

    if uang_bayar < total:
        print("Uang pembayaran kurang. Transaksi belum disimpan.")
        return

    kembalian = uang_bayar - total
    pesanan["status"] = "Lunas"
    pesanan["total"] = total
    pesanan["diskon"] = diskon
    pesanan["bayar"] = uang_bayar
    pesanan["kembalian"] = kembalian

    print("\nPembayaran berhasil!")
    print("Bayar    : Rp{:,.0f}".format(uang_bayar))
    print("Kembalian: Rp{:,.0f}".format(kembalian))
        
def laporan_penjualan(daftar_pesanan):
    print("\n================ LAPORAN PENJUALAN ================")
    jumlah_transaksi = 0
    total_pendapatan = 0

    for pesanan in daftar_pesanan:
        if pesanan["status"] == "Lunas":
            jumlah_transaksi += 1
            total_pendapatan += pesanan["total"]

            print("\nID Pesanan:", pesanan["id"])
            print("Pelanggan:", pesanan["pelanggan"])

            # Nested loop untuk merinci item pada setiap transaksi lunas.
            for item in pesanan["detail"]:
                print(" -", item["nama"], "x", item["jumlah"])

            print("Total transaksi: Rp{:,.0f}".format(pesanan["total"]))

    print("\nJumlah transaksi lunas:", jumlah_transaksi)
    print("Total pendapatan: Rp{:,.0f}".format(total_pendapatan))
    tampilkan_bestseller(daftar_pesanan)

def tampilkan_bestseller(daftar_pesanan):
    terjual = {}

    for pesanan in daftar_pesanan:
        if pesanan["status"] == "Lunas":
            for item in pesanan["detail"]:
                id_menu = item["id_menu"]
                if id_menu in terjual:
                    terjual[id_menu]["jumlah"] += item["jumlah"]
                else:
                    terjual[id_menu] = {"nama": item["nama"], "jumlah": item["jumlah"]}

    print("\n=========== MENU BESTSELLER ===========")

    if len(terjual) == 0:
        print("Belum ada menu yang terjual.")
        return

    urutan = sorted(terjual.values(), key=lambda x: x["jumlah"], reverse=True)

    for nomor in range(min(3, len(urutan))):
        print("{}. {} - terjual {} porsi".format(
            nomor + 1, urutan[nomor]["nama"], urutan[nomor]["jumlah"]))   

# ======================== PROGRAM UTAMA ========================

def menu_utama():
    daftar_menu, daftar_pesanan = data_awal()
    while True:
        print("=" * 48)
        notifikasi_stok(daftar_menu)
       
        print("          SISTEM MANAJEMEN RESTORAN ")
        print("=" * 48)
        print("1. Kelola Data Menu")              
        print("2. Tampilkan Daftar Menu")
        print("3. Buat Pesanan")
        print("4. Tampilkan Pesanan")
        print("5. Ubah Pesanan")
        print("6. Hapus Pesanan")
        print("7. Pembayaran")
        print("8. Laporan Penjualan")
        print("9. Keluar")
        print("=" * 48)

        pilihan = input_angka("Masukkan pilihan: ", 1)

        if pilihan == 1:
            kelola_menu(daftar_menu, daftar_pesanan)
        elif pilihan == 2:
            tampilkan_menu(daftar_menu)
        elif pilihan == 3:
            buat_pesanan(daftar_menu, daftar_pesanan)
        elif pilihan == 4:
            tampilkan_pesanan(daftar_pesanan)
        elif pilihan == 5:
            ubah_pesanan(daftar_menu, daftar_pesanan)
        elif pilihan == 6:
            hapus_pesanan(daftar_menu, daftar_pesanan)
        elif pilihan == 7:
            pembayaran(daftar_pesanan)
        elif pilihan == 8:
            laporan_penjualan(daftar_pesanan)
        elif pilihan == 9:
            print("Terima kasih telah menggunakan program.")
            break
        else:
            print("Pilihan tidak tersedia. Silakan pilih 1 sampai 9.")

if __name__ == "__main__":
    try:
        menu_utama()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan.")