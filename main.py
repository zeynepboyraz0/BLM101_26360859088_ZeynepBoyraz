# BLM101 Bilgisayar Mühendisliğine Giriş - Dönem Projesi
# Zeynep Boyraz - 26360859088
# Proje 4: Makine Döngüsü ve Akümülatör (Accumulator) CPU Simülatörü


# 1. BELLEĞE KOMUT YÜKLEME FONKSİYONLARI

# Bu fonksiyon kullanıcının girdiği tek bir komut satırının geçerli olup olmadığını kontrol eder.
def komut_gecerli_mi(satir):
    parcalar = satir.strip().split()

    # Boş satır girildiyse geçersiz kabul edilir
    if len(parcalar) == 0:
        return False

    komut = parcalar[0].upper()

    # HALT komutu yanında sayı almaz, tek kelime olmalıdır
    if komut == "HALT":
        return len(parcalar) == 1

    # LOAD, ADD, SUB, MUL komutları yanında mutlaka bir tam sayı almalıdır
    if komut in ("LOAD", "ADD", "SUB", "MUL"):
        if len(parcalar) != 2:
            return False

        # Sayının başında '-' işareti varsa (negatif sayı) kontrolü bozmasın diye ayırıp rakam kontrolü yaparız
        sayi_metni = parcalar[1]
        if sayi_metni.startswith("-"):
            sayi_metni = sayi_metni[1:]

        return sayi_metni.isdigit()

    # Desteklenmeyen bir komut girildiyse False döner
    return False


# Bu fonksiyon kullanıcıdan art arda komutları alır ve bir bellek listesi olarak döndürür.
def kullanicidan_komut_al():
    bellek = []
    print("\nKomutları sırayla giriniz (Örnek: LOAD 10, ADD 5, SUB 3, MUL 2, HALT)")
    print("Not: Programı bitirmek için HALT yazınız.\n")

    while True:
        satir = input(f"Bellek[{len(bellek)}] komutu: ").strip()

        # Girilen komutun yazım kurallarına uygun olup olmadığını kontrol ediyoruz
        if not komut_gecerli_mi(satir):
            print("Hatalı komut! Geçerli örnekler: LOAD 10, ADD 5, SUB 3, MUL 2, HALT")
            continue

        # Komut adını büyük harfe çevirip standart formatta belleğe ekliyoruz
        parcalar = satir.split()
        komut = parcalar[0].upper()

        if komut == "HALT":
            bellek.append("HALT")
            break
        else:
            duzenli_komut = komut + " " + parcalar[1]
            bellek.append(duzenli_komut)

    return bellek


# Bu fonksiyon kullanıcıya hazır örnek veya kendi komutlarını girme seçeneği sunar.
def program_hazirla():
    print("       MİNİ CPU AKÜMÜLATÖR (ACC) SİMÜLATÖRÜ       ")
    print("Desteklenen Komutlar: LOAD X, ADD X, SUB X, MUL X, HALT")
    print("1 - Hazır örnek programı çalıştır (LOAD 10, ADD 5, SUB 3, MUL 2, HALT)")
    print("2 - Komutları kendim girmek istiyorum")

    while True:
        secim = input("\nSeçiminiz (1 veya 2): ").strip()
        if secim == "1":
            # Örnek komut listesi belleğe (RAM) yüklenir
            bellek = ["LOAD 10", "ADD 5", "SUB 3", "MUL 2", "HALT"]
            return bellek
        elif secim == "2":
            return kullanicidan_komut_al()
        else:
            print("Geçersiz seçim! Lütfen 1 veya 2 yazınız.")


# 2. MAKİNE DÖNGÜSÜ (FETCH - DECODE - EXECUTE) FONKSİYONLARI

# Bu fonksiyon Fetch (Getir) aşamasını yapar: PC'nin gösterdiği komutu bellekten okur ve PC'yi 1 artırır.
def komutu_getir(bellek, pc):
    ir = bellek[pc]     # Komut Yazmacı (IR): Sıradaki komutu bellekten alır
    yeni_pc = pc + 1    # Program Sayacı (PC): Bir sonraki komutun adresine ilerler
    return ir, yeni_pc


# Bu fonksiyon Decode (Çöz) aşamasını yapar: Komutu işlem adı ve sayı olarak ikiye ayırır.
def komutu_coz(ir):
    parcalar = ir.split()
    islem = parcalar[0].upper()

    # Komutun yanında sayı varsa tamsayıya çevirir, HALT gibi tek kelimelik komutsa 0 verir
    if len(parcalar) > 1:
        deger = int(parcalar[1])
    else:
        deger = 0

    return islem, deger


# Bu fonksiyon Execute (Yürüt) aşamasını yapar: Çözülen komutu Akümülatör üzerinde uygular.
def komutu_yurut(islem, deger, akumulator):
    calisiyor = True

    if islem == "LOAD":
        # Akümülatöre doğrudan yeni sayıyı yükler
        akumulator = deger
        print(f"  [Execute] Akümülatöre {deger} değeri yüklendi.")

    elif islem == "ADD":
        # Akümülatördeki mevcut sayıya yeni sayıyı ekler
        akumulator = akumulator + deger
        print(f"  [Execute] Akümülatöre {deger} eklendi.")

    elif islem == "SUB":
        # Akümülatördeki mevcut sayıdan yeni sayıyı çıkarır
        akumulator = akumulator - deger
        print(f"  [Execute] Akümülatörden {deger} çıkarıldı.")

    elif islem == "MUL":
        # Akümülatördeki mevcut sayıyı yeni sayı ile çarpar
        akumulator = akumulator * deger
        print(f"  [Execute] Akümülatör {deger} ile çarpıldı.")

    elif islem == "HALT":
        # İşlemciyi durdurur
        calisiyor = False
        print("  [Execute] HALT komutu çalıştı, işlemci durduruluyor.")

    return akumulator, calisiyor


# 3. ANA SİMÜLASYON DÖNGÜSÜ

# Bu fonksiyon işlemci yazmaçlarını başlatır ve makine döngüsünü adım adım çalıştırır.
def cpu_calistir(bellek):
    # CPU Yazmaçları (Registers) başlangıç değerleri
    pc = 0              # Program Sayacı (Program Counter): Çalışacak komutun bellek adresi
    akumulator = 0      # Akümülatör (Accumulator): İşlem sonuçlarının tutulduğu yazmaç
    ir = ""             # Komut Yazmacı (Instruction Register): O an işlenen komut
    calisiyor = True    # İşlemcinin çalışmaya devam edip etmediğini kontrol eder
    adim = 1            # Ekranda adım numarasını göstermek için sayaç

    print("\n--- Bellekteki Program ---")
    for adres in range(len(bellek)):
        print(f"Adres {adres}: {bellek[adres]}")

    print("\n              MAKİNE DÖNGÜSÜ BAŞLADI              ")

    # HALT komutu gelene veya bellek bitene kadar döngü devam eder
    while calisiyor and pc < len(bellek):
        print(f"\n--- Adım {adim} ---")

        # 1. Aşama: FETCH (Komutu Bellekten Getir)
        ir, pc = komutu_getir(bellek, pc)
        print(f"  [Fetch]   IR = '{ir}' okundu, PC {pc} oldu.")

        # 2. Aşama: DECODE (Komutu Çöz)
        islem, deger = komutu_coz(ir)
        if islem == "HALT":
            print(f"  [Decode]  İşlem = {islem}")
        else:
            print(f"  [Decode]  İşlem = {islem}, Değer = {deger}")

        # 3. Aşama: EXECUTE (Komutu Yürüt)
        akumulator, calisiyor = komutu_yurut(islem, deger, akumulator)

        # Yönergede istenen adım sonu durum raporu
        print(f"  PC: {pc} | Akümülatör: {akumulator}")

        adim = adim + 1

    print("\n           SİMÜLASYON TAMAMLANDI             ")
    print(f"Son Durum -> PC: {pc} | Akümülatör: {akumulator}")


# PROGRAMIN BAŞLANGIÇ NOKTASI

if __name__ == "__main__":
    yuklenen_bellek = program_hazirla()
    cpu_calistir(yuklenen_bellek)
