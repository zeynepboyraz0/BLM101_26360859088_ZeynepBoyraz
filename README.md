# BLM101 Bilgisayar Mühendisliğine Giriş - Dönem Projesi

## Öğrenci Bilgileri
- **Ad Soyad:** Zeynep Boyraz
- **Öğrenci No:** 26360859088
- **Üniversite / Bölüm:** Bursa Teknik Üniversitesi - Bilgisayar Mühendisliği
- **Ders:** BLM101 Bilgisayar Mühendisliğine Giriş
- **Repo Adı:** `BLM101_26360859088_ZeynepBoyraz`

---

## Proje Konusu
**4. Proje: Makine Döngüsü ve Akümülatör (Accumulator) CPU Simülatörü**  
*(Okul numarasının son hanesi 3 veya 8 olanlar için belirlenen konu)*

- **Kitap Kaynağı:** J. Glenn Brookshear & Dennis Brylow, *Bilgisayar Bilimine Giriş* — Chapter 2 (*2.1 Computer Architecture*, *2.3 Program Execution: Fetch, Decode, Execute*)

---

## Klasör Düzeni

```text
BLM101_26360859088_ZeynepBoyraz/
├── src/
│   └── main.py        # CPU Akümülatör simülatörü kaynak kodu
├── sunum.pdf          # Konu anlatımı sunumu (25-30 sayfa)
└── README.md          # Proje açıklaması ve kullanım bilgileri
```

---

## Kurulum ve Çalıştırma

Program standart Python kütüphaneleri dışında ekstra bir paket gerektirmez. **Python 3** kurulu herhangi bir bilgisayarda doğrudan çalışır.

1. Terminal üzerinden proje klasörüne girin:
   ```bash
   cd BLM101_26360859088_ZeynepBoyraz
   ```

2. Programı başlatın:
   ```bash
   python3 src/main.py
   ```

3. Açılan ekranda iki seçenekten birini seçebilirsiniz:
   - **1 (Hazır Örnek):** Önceden tanımlı `LOAD 10`, `ADD 5`, `SUB 3`, `MUL 2`, `HALT` komutlarını belleğe yükleyip çalıştırır.
   - **2 (Manuel Giriş):** Komutları `LOAD 8`, `ADD 4`, `SUB 2` şeklinde kendiniz yazarak belleğe eklersiniz. `HALT` yazdığınızda komut alma işlemi biter ve simülasyon başlar. Hatalı bir komut ya da eksik sayı girilirse program uyarı verip tekrar ister.

---

## Proje ve Algoritma Açıklaması

Bu projede tek yazmaçlı (Akümülatör tabanlı) bir işlemcinin temel çalışma döngüsü simüle edilmektedir. Kodun anlaşılır ve düzenli olması için bellek yükleme, komut kontrolü ve makine döngüsünün her adımı ayrı fonksiyonlar olarak yazılmıştır.

### Temel Bileşenler (Yazmaçlar ve Bellek)

| Bileşen | Değişken | Ne İşe Yarar? |
| :--- | :--- | :--- |
| **Program Sayacı (PC)** | `pc` | O an sırası gelen komutun bellekteki indeksini tutar (`0` ile başlar). |
| **Akümülatör (ACC)** | `akumulator` | Yapılan toplama, çıkarma, çarpma ve yükleme sonuçlarının tutulduğu yerdir. |
| **Komut Yazmacı (IR)** | `ir` | Bellekten o adımda çekilen komutu geçici olarak saklar. |
| **Bellek (RAM)** | `bellek` | Çalıştırılacak komutların sırayla tutulduğu Python listesidir. |
| **Çalışma Durumu** | `calisiyor` | `HALT` komutu gelene kadar `while` döngüsünün devam etmesini sağlar. |

### Desteklenen Komutlar

| Komut | Anlamı | İşlem |
| :--- | :--- | :--- |
| `LOAD X` | Akümülatöre `X` sayısını yükler | `akumulator = X` |
| `ADD X` | Akümülatördeki değere `X` ekler | `akumulator = akumulator + X` |
| `SUB X` | Akümülatördeki değerden `X` çıkarır | `akumulator = akumulator - X` |
| `MUL X` | Akümülatördeki değeri `X` ile çarpar | `akumulator = akumulator * X` |
| `HALT` | İşlemciyi durdurur | `calisiyor = False` |

### Koddaki Fonksiyonlar

- `komut_gecerli_mi(satir)`: Kullanıcının yazdığı komutun doğru formatta olup olmadığını kontrol eder (`HALT` tek kelime olmalı, diğer komutların yanında negatif veya pozitif bir tam sayı bulunmalı).
- `kullanicidan_komut_al()`: Kullanıcıdan `HALT` yazılana kadar tek tek komut alır ve `bellek` listesini oluşturur.
- `program_hazirla()`: Başlangıç menüsünü gösterir; seçime göre hazır programı ya da kullanıcı girişini döndürür.
- `komutu_getir(bellek, pc)`: **Fetch** aşamasını yapar. `bellek[pc]` adresindeki komutu `ir` içine alır ve `pc` değerini 1 artırır.
- `komutu_coz(ir)`: **Decode** aşamasını yapar. Komutu boşluktan bölerek işlem adını (`islem`) ve varsa sayıyı (`deger`) ayırır.
- `komutu_yurut(islem, deger, akumulator)`: **Execute** aşamasını yapar. Çözülen işleme göre `akumulator` değerini günceller, `HALT` geldiyse `calisiyor` değerini `False` yapar.
- `cpu_calistir(bellek)`: Yazmaçları sıfırlar ve `while calisiyor and pc < len(bellek)` döngüsü içinde sırasıyla Fetch, Decode, Execute adımlarını çağırır. Her adım sonunda `PC: X | Akümülatör: Y` şeklinde durum bilgisini yazdırır.

### Makine Döngüsü Akışı

```text
  [1. FETCH]  komutu_getir(bellek, pc)
              Bellekten sıradaki komut IR'ye alınır, PC 1 artırılır.
                 |
                 v
  [2. DECODE] komutu_coz(ir)
              Komut metni "islem" ve "deger" olarak ikiye ayrılır.
                 |
                 v
  [3. EXECUTE] komutu_yurut(islem, deger, akumulator)
              Komuta göre Akümülatör güncellenir (HALT ise durulur).
                 |
                 v
  [DURUM]     Ekrana "PC: X | Akümülatör: Y" yazdırılır.
```

### Örnek Çalışma (Manuel Giriş Senaryosu)

Kullanıcı sırasıyla `LOAD 8`, `ADD 4`, `SUB 2`, `MUL 3`, `HALT` girdiğinde yazmaçların adım adım değişimi şu şekilde olur:

| Adım | Adres | Okunan Komut (`IR`) | İşlem | `PC` | `Akümülatör` |
| :---: | :---: | :--- | :--- | :---: | :---: |
| Başlangıç | - | - | Başlangıç durumu | 0 | 0 |
| 1. Adım | `0` | `LOAD 8` | Akümülatöre 8 yüklendi | 1 | 8 |
| 2. Adım | `1` | `ADD 4` | 8 + 4 = 12 | 2 | 12 |
| 3. Adım | `2` | `SUB 2` | 12 - 2 = 10 | 3 | 10 |
| 4. Adım | `3` | `MUL 3` | 10 * 3 = 30 | 4 | 30 |
| 5. Adım | `4` | `HALT` | Program durduruldu | 5 | 30 |

*Not: `PC` değeri komut bellekten okunduğu anda (Fetch aşamasında) artırıldığı için adım sonunda bir sonraki komutun adresini gösterir.*

---

## Sunum Dosyası
- `sunum.pdf`: Makine döngüsü, CPU yazmaçları (PC, IR, ACC), tek yazmaçlı mimari ve projedeki Python kodunun çalışma mantığını anlatan sunum dosyasıdır.
