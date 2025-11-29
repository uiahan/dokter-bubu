import function

def main() :
    print("=" * 100)
    print("🐼 Dokter Bubu 💝".center(100))
    print("Dokter virtual pribadi".center(100))
    function.petunjuk()
    print("=" * 100)
    nama_user = function.masukan_nama()
    
    program_running = True
    while program_running == True :
        # Input chat kita
        pesan_user = function.chat_user(nama_user) 
        program_running = function.respon_dokter(nama_user, pesan_user)
        
if __name__ == "__main__" :
    main()