# Trendyol Türkçe Ürün Yorumları — Duygu Analizi

Bu çalışma, puanlardan türetilen **olumsuz / nötr / olumlu** etiketlerle Türkçe ürün yorumlarını incelemeyi amaçlar. İlk aşama yalnızca veri edinme ve doğrulamadır; model eğitimi bu aşamanın dışındadır.

## Veri kaynağı ve lisans

- Veri kümesi: [Doukan — Trendyol Turkish Product Reviews](https://huggingface.co/datasets/Doukan/trendyol-turkish-product-reviews)
- Hugging Face veri kartının lisans beyanı: **[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)** (atıf gerekir; ticari olmayan kullanım).
- Veri kartı yaklaşık **582.601** yorum, 500 ürün ve beş kategori bildiriyor. Kartta tek `train` bölümü ve dokuz sütun gösteriliyor.
- Lisans/provenans beyanını kullanım öncesinde veri kartı ve lisans metninden gözden geçirin. CC BY-NC 4.0 ticari kullanım izni vermez; ticari kullanım için hak sahibinden ayrıca izin alınmalıdır.
- Yorumlar kullanıcı içeriği, `user` alanı tanımlayıcı içerebilir. Ham dosyayı yayınlamayın; analiz çıktılarında kullanıcı alanını kullanmayın.

## Doğrulanan şema ve etiketleme

Veri kartındaki sütunlar: `category`, `product_url`, `user`, `date`, `point`, `comment`, `seller`, `image_count`, `seller_rate`.

| `point` puanı | Hedef etiket |
| --- | --- |
| 1–2 | olumsuz |
| 3 | nötr |
| 4–5 | olumlu |

Etiketler bağımsız insan duygu anotasyonu değildir; puanlardan türetilmiş hedeflerdir. Notebook gerçek dosya başlıklarını ve puan değerlerini ayrıca doğrular; uyuşmazlık varsa durur.

## VS Code ile başlangıç

PowerShell terminalini bu klasörde açın:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python src\download_data.py
```

VS Code'da Python ve Jupyter eklentilerini kurup klasörü açın; notebook'u seçin ve kernel olarak `.venv` Python ortamını belirleyin. Hücreleri sırayla çalıştırın. İndirme CSV'yi `data/raw/` altına alır, SHA-256 özetini gösterir ve mevcut dosyanın üzerine yazmaz.

## Klasörler

- `data/raw/`: İndirilen orijinal CSV; değiştirilmez ve Git'e eklenmez.
- `notebooks/01_veri_incelemesi.ipynb`: Şema, eksik değer, puan ve sınıf dağılımı incelemesi.
- `src/download_data.py`: Hugging Face Hub'dan belirli repo ve dosya yolunu indirir.

Bu aşamada temizlenmiş veri veya model dosyası üretilmez; model eğitimi yapılmaz.
