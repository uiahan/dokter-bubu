import termcolor as tc # Import library termcolor, digunakan untuk mengubah warna teks
import time # Import modul time, digunakan untuk membuat animasi (delay), dokter bubu sedang mengetik...
import os # Import modul os, digunakan untuk fitur clear chat

# Daftar kata kata yang akan di respon oleh dokter bubu
kata_menyapa = ("halo", "helo", "hei", "hai")
kata_merespon = ("ok", "oke", "okay", "okey", "baik", "baiklah")
kata_mengakhiri = ("dadah", 'bye')

# Fungsi template chat dokter bubu
def chat_dokter(pesan) :
    '''Ini adalah fungsi layout chat dokter bubu'''
    
    # Animasi delay chat dokter bubu
    print("🐼 Dokter Bubu sedang mengetik...")
    time.sleep(2) # Lama waktu delay (detik)
    print("\033[F\033[K", end="") # Setelah 2 detik hapus animasi yang ada di atas
    
    # Template chat buat dokter bubu
    print(f"{"🐼 Dokter Bubu":<20} : {pesan}")
     
# Fungsi template chat user
def chat_user(nama_user) :
    '''Ini adalah fungsi layout chat user'''
    
    # Template chat buat user
    pesan_user = input(f"{"😀 " + nama_user:20} : ").lower()
    
    # Mengembalikan variabel pesan_user ke file main
    return pesan_user 

# Fungsi masukan nama kita
def masukan_nama() :
    '''Ini adalah fungsi untuk memasukan nama kita ke dalam chat'''
    
    chat_dokter("Kenalin, aku Dokter Bubu! Siapa nama mu?")
    nama_user = input(f"{"❔ Masukan nama":20} : ") # Input nama kita
    print("-" * 100)
    print(tc.colored("Ketik /help untuk melihat list command".center(100), "blue"))
    print("-" * 100)
    chat_dokter(f"Halo, {nama_user}! Apakah ada yang bisa aku bantu?") # {nama_user} itu adalah untuk memanggil nama kita
    
    # Mengembalikan variabel nama_user ke file main
    return nama_user

# Fungsi respon dokter bubu
def respon_dokter(nama_user, pesan_user) :
    '''Ini adalah fungsi respon dokter bubu nanti, jadi nanti dokter bubu bakal merespon sesuai dengan chat yang kita ketik/masukan'''

    # Jika ada kata yang sama antara chat kita dengan kata di variabel kata_menyapa jalankan fungsi chat_dokter(), lalu kembalikan nilai True untuk melanjutkan chat
    if any(kata in pesan_user for kata in kata_menyapa) : 
        chat_dokter(f"Halo, {nama_user}! apakah ada yang bisa Bubu bantu?") # 
        return True 
    # Jika ada kata yang sama antara chat kita dengan kata di variabel kata_mengakhiri jalankan fungsi keluar_chat(), lalu kembalikan nilai True untuk melanjutkan chat
    elif any(kata in pesan_user for kata in kata_mengakhiri) : 
        keluar_chat(nama_user)
        return False
    # Jika ada kata yang sama antara chat kita dengan kata di variabel kata_merespon jalankan fungsi chat_dokter(), lalu kembalikan nilai False untuk menyelesaikan chat
    elif any(kata in pesan_user for kata in kata_merespon) :
        chat_dokter(f"Baguss {nama_user}, ada yang bisa Bubu bantu lagi tidak?")
        return True
    # Jika ada kata sakit di chat kita maka jalankan fungsi cek_gejala_penyakit(), lalu kembalikan nilai True untuk melanjutkan chat
    elif 'sakit' in pesan_user :
        cek_gejala_penyakit(nama_user)
        return True
    # Jika ada kata ideal di chat kita maka jalankan fungsi cek_bb_ideal(), lalu kembalikan nilai True untuk melanjurkan chat
    elif 'ideal' in pesan_user :
        cek_bb_ideal()
        return True
    # Jika ada kata air di chat kita maka jalankan fungsi cek_kebutuhan_air(), lalu kembalikan nilai True untuk melanjurkan chat
    elif 'air' in pesan_user :
        cek_kebutuhan_air()
        return True
    # Jika ada kata kalori di chat kita maka jalankan fungsi cek_kebutuhan_kalori(), lalu kembalikan nilai True untuk melanjurkan chat
    elif 'kalori' in pesan_user :
        cek_kebutuhan_kalori()
        return True
    # Jika ada kata denyut di chat kita maka jalankan fungsi cek_denyut_aman(), lalu kembalikan nilai True untuk melanjurkan chat
    elif 'denyut' in pesan_user :
        cek_denyut_aman()
        return True
    # Jika kita mengetik /help di chat kita maka jalankan fungsi help(), lalu kembalikan nilai True untuk melanjurkan chat
    elif pesan_user == '/help' :
        help()
        return True
    # Jika kita mengetik /clear di chat kita maka jalankan fungsi clear(), lalu kembalikan nilai True untuk melanjurkan chat
    elif pesan_user == '/clear' :
        clear(nama_user)
        return True
    # Selain dari kata itu maka print bahwa dokter bubu tidak mengerti dengan kata kata itu, lalu kembalikan nilai True untuk melanjurkan chat
    else :
        chat_dokter(f"Huum maaf {nama_user}, Bubu belum mengerti kata kata itu")
        return True

# Fungsi clear chat
def clear(nama_user) :
    '''Ini adalah fungsi clear chat'''
    
    # Syntax untuk menjalan command clear di terminal
    os.system('cls')
    
    # Setelah clear, tampilkan lagi judul program nya dan dokter bubu menyapa user lagi
    print("=" * 100)
    print("🐼 Dokter Bubu 💝".center(100))
    print("Dokter virtual pribadi".center(100))
    print("=" * 100)
    print(tc.colored("Ketik /help untuk melihat list command".center(100), "blue"))
    print("-" * 100)
    chat_dokter(f"Halo, {nama_user}! Apakah ada yang bisa aku bantu?")

# Fungsi menampilkan list keyword chat yang bisa direspon dokter bubu
def help() :
    '''Ini adalah fungsi untuk menampilkan list keyword yang bisa direspon oleh dokter bubu'''
    print("-" * 100)
    print(tc.colored("List keyword yang tersedia".center(100), 'blue'))
    print("-" * 100)
    
    # Print list list keyword yang tersedia
    print(tc.colored("1. Tambahkan kata (halo/hai/helo) di chat kamu untuk menyapa Dokter Bubu", "blue"))
    print(tc.colored("2. Tambahkan kata (sakit) di chat kamu untuk berkonsultasi kepada Dokter Bubu", "blue"))
    print(tc.colored("3. Tambahkan kata (ideal) di chat kamu untuk cek berat badan ideal kamu", "blue"))
    print(tc.colored("4. Tambahkan kata (ok/oke/baik) di chat kamu untuk merespon perintah Dokter Bubu", "blue"))
    print(tc.colored("5. Tambahkan kata (air) di chat kamu untuk cek kebutuhan air kamu", "blue"))
    print(tc.colored("6. Tambahkan kata (kalori) di chat kamu untuk cek kebutuhan kalori kamu", "blue"))
    print(tc.colored("7. Tambahkan kata (denyut) di chat kamu untuk cek zona aman denyut nadi/jantung kamu", "blue"))
    print(tc.colored("8. Tambahkan kata (dadah) di chat kamu untuk keluar dari program", "blue"))
    print(tc.colored("9. Ketik (/clear) untuk menghapus riwayat chat", "blue"))
    print("-" * 100)
    
    # Dokter menyapa kita lagi
    chat_dokter("Halo, apa ada yang bisa Bubu bantu?")
    
# Fungsi perkenalan awal
def petunjuk() :
    '''Ini adalah fungsi perkenalan awal tentang apa itu dokter bubu'''
    
    print("-" * 100)
    print(tc.colored("❗ Tekan (ENTER) untuk melanjutkan".center(100), "blue"))
    print("-" * 100)
    
    # Print perkenalan awal tentang dokter bubu
    input(tc.colored("🤖 System : Haii! Selamat datang di dunia Dokter Bubu 🐼✨", "blue"))
    input(tc.colored("🤖 System : Bubu siap nemenin kamu jaga kesehatan tiap hari 💖", "blue"))
    input(tc.colored("🤖 System : Tulis keluhanmu nanti Bubu bantu sebisanya yaa 🩺", "blue"))
    input(tc.colored("🤖 System : Yuk kita mulai ngobrol 💬", "blue"))

# Fungsi keluar chat
def keluar_chat(nama_user) :
    '''Ini adalah fungsi untuk keluar/berhenti dari chat dokter bubu'''
    
    # Print chat dokter bubu mengucapkan dadahh
    chat_dokter(f"Dadaahhh {nama_user} 🐼💖")
    chat_dokter("Makasih sudah ngobrol sama Bubu yaa")
    chat_dokter("Kalau butuh bantuan lagi, balik sini kapan ajaa! ✨")
    print("=" * 100)
    input(tc.colored("❗ Tekan (ENTER) untuk keluar dari chat".center(100), "blue"))
    print("=" * 100)

def cek_gejala_penyakit(nama_user):
    print("-" * 100)
    print("🔍 Konsultasi Gejala Penyakit bersama Dokter Bubu".center(100))
    print("-" * 100)
    
    chat_dokter("Kamu sakit apaa? sebutkan gejala yang muncul yaa 🐼💙")
    chat_dokter("Contohnya kaya (panas, pusing, batuk, mual, pilek, perut)")
    gejala = input(f'{"😀 Masukan Gejala":20} : ').lower()

    if 'panas' in gejala:
        chat_dokter("Kayanya kamu demam dehh 🥺💦")
        chat_dokter("Minum air hangat yang banyak yaa, jangan lupa istirahat 💧")
    elif 'pusing' in gejala or 'sakit kepala' in gejala:
        chat_dokter("Aduh pusing yaa 😣")
        chat_dokter("Coba duduk santai dulu, tarik napas pelan pelan yaa 🐼💗")
    elif 'batuk' in gejala:
        chat_dokter("Batuk itu ganggu banget yaa 😢")
        chat_dokter("Bubu saranin minum air hangat + madu yaa 🍯💛")
    elif 'mual' in gejala:
        chat_dokter("Kamu mual yaa? huu kasian 😣💦")
        chat_dokter("Jangan makan yang berminyak dulu yaa, istirahat bentar 🐼")
    elif 'pilek' in gejala or 'flu' in gejala:
        chat_dokter("Pilek itu ganggu banget yaa huhu 🤧💙")
        chat_dokter("Minum air hangat terus, kalau bisa mandi air hangat juga yaa 💦")
    elif 'perut' in gejala or 'sakit perut' in gejala:
        chat_dokter("Sakit perut yaa? 😖🐼")
        chat_dokter("Coba kompres hangat dan hindari pedes pedes dulu yaa 🌶️🙅‍♂️")
    else:
        chat_dokter(f"Huum maaf {nama_user}, Bubu belum ngerti gejala itu 🐼💦")
        
    chat_dokter(f"Cepet sembuh yaa {nama_user}, ada yang bisa Bubu bantu lagi tidak?")
        
# Fungsi menghitung berat badan ideal
def cek_bb_ideal() :
    '''Ini adalah fungsi untuk menghitung berat badan ideal'''
    
    print("-" * 100)
    print("⚖️ Cek Berat Badan Ideal bersama Dokter Bubu".center(100))
    print("-" * 100)
    
    chat_dokter("Bubu bantu cek berat badan ideal kamu yaa 🐼💖")
    chat_dokter("Boleh sebutkan dulu tinggi badan dan berat badan kamu berapa?")
    
    # Kondisi perulangan terus menerus
    while True :
        # Coba input tinggi badan dan berat badan
        try :
            tinggi_badan = int(input(f"{"😀 Tinggi Badan (cm)":<20} : ")) # Input tinggi badan (cm) 
            berat_badan = int(input(f"{"😀 Berat Badan (kg)":<20} : ")) # Input berat badan (kg)
        # Kalau terjadi value error maka munculkan respon dokter dan ulangi step ke input tb dan bb
        except ValueError :
            chat_dokter("Jangan masukin huruf, masukan hanya angka yaa, ayo masukan bb sama tb kamu lagi")
            continue # Ulang/lanjutkan kembali ke input tb dan bb
        
        # Proses menghitung berat badan ideal
        tinggi_badan_m = tinggi_badan / 100
        bmi = berat_badan / (tinggi_badan_m ** 2)
        chat_dokter(f"Bubu udah hitungin nihh bb kamu")
        
        # Kalau bmi kurang dari 18.5 maka masuk kategori (kurus)
        if bmi < 18.5 :
            chat_dokter("Kamu termasuk kategori kurusan nihh, 🐼💦 jangan lupa makan yang teratur yaa")
            chat_dokter("Sarapan juga jangan ditinggalin, Bubu khawatir loh kalo kamu lemes 🍞💙")
        # Kalau bmi kurang dari 25 maka masuk kategori (ideal)
        elif bmi < 25 :
            chat_dokter("Berat badan kamu ideal banget! 🎉")
            chat_dokter("Keren deh kamu, tetep jaga pola hidup sehat yaa 🐼✨")
        # Kalau bmi kurang dari 30 maka masuk kategori (gemuk)
        elif bmi < 30 :
            chat_dokter("Kamu agak chubby/gemuk nihh 🐼💕 lucu sih")
            chat_dokter("Tapi coba olahraga kecil tiap hari yaa, biar makin sehat! 🏃‍♂️🌟")
        # Kalau bmi lebih dari itu maka masuk kategori (obesitas)
        else :
            chat_dokter("Kamu masuk kategori obesitas")
            chat_dokter("Gpp kokk! Kita pelan pelan mulai pola hidup sehat bareng Bubu yaa 🐼🤝✨")
            
        chat_dokter("Ada yang bisa Bubu bantu lagi tidak?")
        break # Hentikan kondisi perulangan
        
# Fungsi menghitung kebutuhan air harian
def cek_kebutuhan_air() :
    '''Ini adalah fungsi untuk menghitung kebutuhan air harian'''
    
    print("-" * 100)
    print("💧 Cek Kebutuhan Air Harian".center(100))
    print("-" * 100)
    
    chat_dokter("Bubu bantu cek kebutuhan air kamu yaa 🐼💖")
    chat_dokter("Boleh sebutkan dulu berat badan kamu berapa?")
    
    # Kondisi perulangan terus menerus
    while True :
        # Coba input berat badan
        try :
            bb = int(input(f'{"😀 Berat Badan (kg)":<20} : ')) # Input bb (kg)
            
            # Proses hitung kebutuhan air harian
            kebutuhan = bb * 35
            liter = kebutuhan / 1000
            chat_dokter(f"Kamu butuh sekitar {liter:.2f} liter air per hari 💧🐼")

            # Kalau kurang dari 2 liter
            if liter < 2:
                chat_dokter("Jangan lupa minum air yang banyak yaa")
            # Kalau lebih dari 2 liter
            else:
                chat_dokter("Mantapp! Tetep jaga hidrasi yaa biar bugar terus 💙✨")
            break # Hentikan kondisi perulangan
        # Kalau terjadi value error maka munculkan respon dokter dan ulangi step ke input bb
        except ValueError :
            chat_dokter("Jangan masukin huruf, masukan hanya angka yaa, ayo masukan bb kamu lagi")
            continue # Ulang/lanjutkan kembali ke input tb dan bb
      
# Fungsi menghitung kebutuhan kalori harian  
def cek_kebutuhan_kalori() :
    print("-" * 100)
    print("🔥 Cek Kebutuhan Kalori Harian".center(100))
    print("-" * 100)
    
    chat_dokter("Bubu bantu cek kebutuhan kalori kamu yaa 🐼💖")
    chat_dokter("Boleh sebutkan dulu umur, tb, bb, dan gender kamu")
    
    while True :
        try :
            umur = int(input(f'{"😀 Umur (tahun)":<20} : '))
            tb = int(input(f'{"😀 Tinggi Badan (cm)":<20} : '))
            bb = int(input(f'{"😀 Berat Badan (kg)":<20} : '))
            gender = input(f'{"😀 Gender (L/P)":<20} : ').lower()
            
            if gender == 'l':
                bmr = 88.36 + (13.4 * bb) + (4.8 * tb) - (5.7 * umur)
            else :
                bmr = 447.6 + (9.2 * bb) + (3.1 * tb) - (4.3 * umur)
                
            tdee = bmr * 1.375
            
            chat_dokter(f"Kebutuhan kalori harian kamu sekitar {int(tdee)} Kalori 🍱🔥")
            chat_dokter("Tetep makan yang sehat sehat yaa 🐼💖")
            break
        except :
            chat_dokter("Jangan masukin huruf dan simbol, masukan hanya angka yaa, ayo masukan ulang lagi")
            continue
    
def cek_denyut_aman() :
    print("-" * 100)
    print("❤️  Zona Denyut Jantung Aman".center(100))
    print("-" * 100)
    
    chat_dokter("Masukin umur kamu dulu yaa, biar Bubu hitungin 💓")
    
    while True :
        try :
            umur = int(input(f'{"😀 Umur (tahun)":<20} : '))
            
            max_hr = 220 - umur
            zona_min = int(max_hr * 0.5)
            zona_max = int(max_hr * 0.85)
            
            chat_dokter(f"Denyut jantung maksimal kamu adalah {max_hr} bpm ❤️")
            chat_dokter(f"Zona aman olahraga kamu adalah {zona_min} - {zona_max} bpm 🏃‍♂️✨")
            chat_dokter("Kalem kalem yaa olahraganya, jangan sampe ngos ngosan 🐼💦")
            break
        except :
            chat_dokter("Jangan masukin huruf, masukan hanya angka yaa, ayo masukan umur kamu lagi")
            continue