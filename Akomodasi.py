from datetime import datetime, timedelta

ROOM_TYPES = (
    ("Standard", 150000, ["Kamar Mandi Dalam", "Wifi", "TV", "Kipas Angin","Tempat Tidur Single"]),
    ("Deluxe", 250000, ["Kamar Mandi Dalam", "Wifi", "AC", "TV", "Kulkas Mini", "Tempat Tidur Double"]),
    ("Suite", 400000, ["Kamar Mandi Dalam", "Wifi", "AC", "TV", "Kulkas Mini", "Netflix Premium","Tempat Tidur King"]),
    ("VIP", 800000, ["Kamar Mandi Dalam", "Wifi", "AC", "TV", "Netflix Premium", "Pelayanan Ekstra", "Kulkas Mini", "Tempat Tidur Twin"])
)

rooms = [
    (101, 0, False),
    (102, 0, False),
    (103, 0, False),  
    (201, 1, False),
    (202, 1, False),
    (203, 1, False),  
    (301, 2, False),
    (302, 2, False), 
    (401, 3, False),
    (402, 3, False), 
    (403, 3, False), 
    (404, 3, False) 
]

bookings = {}
next_booking_id = 1


def hitung_total(harga, malam, tanggal_pemesanan):
    """Menghitung total biaya dengan pajak 10% jika malam > 3."""
    subtotal = harga * malam
    pajak = int(subtotal * 0.10) if malam > 3 else 0
    total = subtotal + pajak
    
    return {
        "subtotal_awal": harga * malam,
        "pajak": pajak,
        "total": total
    }


def cetak_struk(booking_id):
    """Mencetak struk pemesanan kamar"""
    if booking_id not in bookings:
        print("Booking tidak ditemukan.")
        return
    
    data = bookings[booking_id]
    
    print("\n" + "=" * 60)
    print(" " * 15 + "HOTEL DELTA BURST")
    print(" " * 10 + "Jl. Merdeka No. 123, Surabaya")
    print(" " * 15 + "Telp: (031) 1234567")
    print("=" * 60)
    print(" " * 20 + "STRUK PEMESANAN")
    print("=" * 60)
    
    print(f"ID Booking       : {booking_id}")
    print(f"Tanggal Booking  : {data['waktu']}")
    print(f"Nama Tamu        : {data['nama']}")
    print("-" * 60)
    
    print(f"Nomor Kamar      : {data['kamar']}")
    print(f"Tipe Kamar       : {data['tipe']}")
    print(f"Harga per Malam  : Rp {data['harga']:,}")
    print(f"Lama Menginap    : {data['malam']} malam")
    print(f"Check-in         : {data['checkin']}")
    print(f"Check-out        : {data['checkout']}")
    print("-" * 60)
    
    for tipe, harga, fasilitas in ROOM_TYPES:
        if tipe == data['tipe']:
            print("Fasilitas Kamar  :")
            for f in fasilitas:
                print(f"  • {f}")
            break
    print("-" * 60)

    detail = data.get('detail_harga', {})
    if detail:
        print(f"Subtotal         : Rp {detail.get('subtotal_awal', 0):,}")
        
        if detail.get('pajak', 0) > 0:
            print(f"Pajak (10%)      : + Rp {detail.get('pajak', 0):,}")
    
    print("=" * 60)
    print(f"TOTAL PEMBAYARAN : Rp {data['total']:,}")
    print("=" * 60)
    print("\n         Terima kasih atas kepercayaan Anda!")
    print("           Selamat menikmati masa menginap")
    print("=" * 60 + "\n")


def cari_kamar(nomor):
    """Mencari kamar berdasarkan nomor."""
    for index, data in enumerate(rooms):
        if data[0] == nomor:
            return index
    return None


def buat_booking(nama, nomor_kamar, malam, checkin_date=None):
    global next_booking_id

    idx = cari_kamar(nomor_kamar)
    if idx is None:
        raise ValueError("Kamar tidak ditemukan.")

    room_no, type_idx, occupied = rooms[idx]
    if occupied:
        raise ValueError("Kamar sudah terisi.")

    tipe, harga, fasilitas = ROOM_TYPES[type_idx]
    
    tanggal_pemesanan = datetime.now()

    if checkin_date is None:
        checkin_date = datetime.now()

    checkout_date = checkin_date + timedelta(days=malam)
    
    detail_harga = hitung_total(harga, malam, tanggal_pemesanan)

    bookings[next_booking_id] = {
        "nama": nama,
        "kamar": room_no,
        "tipe": tipe,
        "malam": malam,
        "harga": harga,
        "total": detail_harga["total"],
        "waktu": tanggal_pemesanan.strftime("%Y-%m-%d %H:%M:%S"),
        "checkin": checkin_date.strftime("%Y-%m-%d"),
        "checkout": checkout_date.strftime("%Y-%m-%d"),
        "tanggal_pemesanan": tanggal_pemesanan,
        "checkin_date": checkin_date,
        "checkout_date": checkout_date,
        "detail_harga": detail_harga
    }

    rooms[idx] = (room_no, type_idx, True)
    booking_id = next_booking_id
    next_booking_id += 1
    
    return booking_id


def tampil_booking():
    if len(bookings) == 0:
        print("Belum ada booking.")
        return

    print("\nDAFTAR BOOKING:")
    print("-" * 100)
    for b_id, data in bookings.items():
        print(f"ID {b_id} | {data['nama']} | Kamar {data['kamar']} ({data['tipe']}) | "
              f"{data['malam']} malam | {data['checkin']} s/d {data['checkout']} | Rp{data['total']:,}")


def ubah_booking(bid, nama=None, malam=None, kamar_baru=None):
    if bid not in bookings:
        return False

    data = bookings[bid]

    if nama:
        data["nama"] = nama

    if malam:
        data["malam"] = malam
        
        checkin_date = data.get("checkin_date", datetime.now())
        checkout_date = checkin_date + timedelta(days=malam)
        data["checkout"] = checkout_date.strftime("%Y-%m-%d")
        data["checkout_date"] = checkout_date
        
        tanggal_pemesanan = data.get("tanggal_pemesanan", datetime.now())
        detail_harga = hitung_total(data["harga"], malam, tanggal_pemesanan)
        data["total"] = detail_harga["total"]
        data["detail_harga"] = detail_harga

    if kamar_baru:
        old_idx = cari_kamar(data["kamar"])
        new_idx = cari_kamar(kamar_baru)

        if new_idx is None:
            raise ValueError("Kamar baru tidak ditemukan.")
        if rooms[new_idx][2]:
            raise ValueError("Kamar baru sudah terisi.")

        rno, t_idx, _ = rooms[old_idx]
        rooms[old_idx] = (rno, t_idx, False)

        nrno, ntidx, _ = rooms[new_idx]
        rooms[new_idx] = (nrno, ntidx, True)

        data["kamar"] = nrno
        data["tipe"] = ROOM_TYPES[ntidx][0]
        data["harga"] = ROOM_TYPES[ntidx][1]

        tanggal_pemesanan = data.get("tanggal_pemesanan", datetime.now())
        detail_harga = hitung_total(data["harga"], data["malam"], tanggal_pemesanan)
        data["total"] = detail_harga["total"]
        data["detail_harga"] = detail_harga

    bookings[bid] = data
    return True


def hapus_booking(bid):
    if bid not in bookings:
        return False

    kamar = bookings[bid]["kamar"]
    idx = cari_kamar(kamar)

    if idx is not None:
        rno, t_idx, _ = rooms[idx]
        rooms[idx] = (rno, t_idx, False)

    del bookings[bid]
    return True


def pola_kamar():
    print("\nPOLA KETERSEDIAAN KAMAR (O = kosong, X = terisi)")
    for rno, t_idx, occ in rooms:
        simbol = "X" if occ else "O"
        print(f"{rno} : {simbol}")

def lihat_kamar():
    print("\nDAFTAR KAMAR:")
    print("Kamar | Tipe | Harga | Status | Fasilitas")
    for rno, t_idx, occ in rooms:
        tipe, harga, fasilitas = ROOM_TYPES[t_idx]
        sts = "Terisi" if occ else "Kosong"
        fasilitas_str = ", ".join(fasilitas)
        print(f"{rno} | {tipe} | Rp{harga:,} | {sts} | {fasilitas_str}")


def pilih_durasi():
    print("\nPilih durasi menginap:")
    print("1. Harian")
    print("2. Mingguan")
    print("3. Bulanan")
    print("4. Pertahun")
    
    try:
        pilihan = int(input("Masukkan pilihan Anda (1-4): "))

        if pilihan == 1:
            malam = int(input("Jumlah hari: "))
        elif pilihan == 2:
            minggu = int(input("Jumlah minggu: "))
            malam = minggu * 7 
        elif pilihan == 3:
            bulan = int(input("Jumlah bulan: "))
            malam = bulan * 30 
        elif pilihan == 4:
            tahun = int(input("Jumlah tahun: "))
            malam = tahun * 365
        else:
            print("Pilihan tidak valid.")
            return None
        
        return malam if malam > 0 else None
    except ValueError:
        print("Input tidak valid. Pastikan mengisi angka yang benar.")
        return None


def input_tanggal_checkin():
    """Input tanggal check-in dari user"""
    print("\nPilih tanggal check-in:")
    print("1. Hari ini")
    print("2. Input tanggal manual")
    
    try:
        pilihan = int(input("Pilihan (1-2): "))
        
        if pilihan == 1:
            return datetime.now()
        elif pilihan == 2:
            print("Format: YYYY-MM-DD (contoh: 2024-12-25)")
            tanggal_str = input("Tanggal check-in: ")
            return datetime.strptime(tanggal_str, "%Y-%m-%d")
        else:
            print("Pilihan tidak valid, menggunakan hari ini.")
            return datetime.now()
    except ValueError:
        print("Format tanggal salah, menggunakan hari ini.")
        return datetime.now()


def menu():
    while True:
        print("=" * 60)
        print("         SELAMAT DATANG DI HOTEL DELTA BURST         ")
        print("=" * 60)
        print("1. Lihat kamar")
        print("2. Lihat ketersediaan kamar")
        print("3. Buat booking")
        print("4. Lihat booking")
        print("5. Ubah booking")
        print("6. Hapus booking")
        print("7. Cetak struk booking")
        print("8. Keluar")
        print("-" * 60)

        pilih = input("Pilih menu: ")

        if pilih == "1":
            lihat_kamar()

        elif pilih == "2":
            pola_kamar()

        elif pilih == "3":
            try:
                nama = input("Nama pelanggan: ")
                lihat_kamar()
                kamar = int(input("Nomor kamar: "))

                checkin_date = input_tanggal_checkin()

                malam = pilih_durasi()
                if malam is None or malam <= 0:
                    print("Jumlah malam tidak valid.")
                    continue

                bid = buat_booking(nama, kamar, malam, checkin_date)
                print(f"\nBooking berhasil! ID: {bid}")

                cetak_struk(bid)

            except Exception as e:
                print("Error:", e)

        elif pilih == "4":
            tampil_booking()

        elif pilih == "5":
            try:
                tampil_booking() 
                bid = int(input("ID booking yang diubah: "))
                
                if bid not in bookings:
                    print("Booking tidak ditemukan.")
                    continue
                
                nama = input("Nama baru (enter jika tetap): ")
                malam = input("Jumlah malam baru (enter jika tetap): ")
                kamar = input("Nomor kamar baru (enter jika tetap): ")

                malam_fix = int(malam) if malam.strip() else None
                kamar_fix = int(kamar) if kamar.strip() else None
                nama_fix = nama.strip() if nama.strip() else None

                ok = ubah_booking(bid, nama=nama_fix, malam=malam_fix, kamar_baru=kamar_fix)
                if ok:
                    print("Booking berhasil diubah.")

                    cetak = input("Cetak struk pembaruan? (y/n): ")
                    if cetak.lower() == 'y':
                        cetak_struk(bid)
                else:
                    print("Booking tidak ditemukan.")

            except Exception as e:
                print("Error:", e)

        elif pilih == "6":
            try:
                tampil_booking()
                bid = int(input("ID booking yang dihapus: "))
                if hapus_booking(bid):
                    print("Booking dihapus.")
                else:
                    print("ID tidak ditemukan.")
            except ValueError:
                print("Input tidak valid. Masukkan angka ID booking.")

        elif pilih == "7":
            try:
                tampil_booking()
                bid = int(input("ID booking untuk cetak struk: "))
                cetak_struk(bid)
            except ValueError:
                print("Input tidak valid. Masukkan angka ID booking.")

        elif pilih == "8":
            print("Terima kasih! Datanglah Kembali Untuk Menginap😊")
            break

        else:
            print("Pilihan tidak valid.")


menu()