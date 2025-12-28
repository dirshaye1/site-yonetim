# Site Yönetim Sistemi

Bu proje, bir apartman veya site yönetiminin aidat, gider ve finansal durumunu dijital ortamda yönetmesini sağlayan bir Django tabanlı web uygulamasıdır.

## Özellikler

- Yönetici paneli ile site, daire sahibi ve gider bilgilerinin yönetimi
- Kullanıcı paneli ile aidat ödemelerinin yüklenmesi, takibi ve düzeltilmesi
- Ana sayfada tüm aidat ödemeleri, makbuzlar, gider tablosu ve kasa durumu görüntüleme
- WhatsApp entegrasyonu ile ödeme tabloları ve borç hatırlatmaları
- 30 gün içinde düzeltme yapabilme özelliği
- Güvenli dosya yükleme ve indirme sistemi

## Kurulum

1. Projeyi klonlayın:

```bash
git clone https://github.com/yourusername/site-yonetimi.git
cd site-yonetimi
```

2. Sanal ortam oluşturun ve aktifleştirin:

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# veya
venv\Scripts\activate  # Windows
```

3. Bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```

4. `.env` dosyasını oluşturun ve gerekli değişkenleri ayarlayın:

```bash
cp .env.example .env
# .env dosyasını düzenleyin
```

5. Veritabanını oluşturun:

```bash
python manage.py migrate
```

6. Süper kullanıcı oluşturun:

```bash
python manage.py createsuperuser
```

7. Geliştirme sunucusunu başlatın:

```bash
python manage.py runserver
```

## Kullanım

1. Tarayıcınızda `http://127.0.0.1:8000` adresine gidin
2. Süper kullanıcı hesabıyla giriş yapın
3. Site bilgilerini girin
4. Daire sahiplerini kaydedin
5. Giderleri girin
6. Aidat ödemelerini takip edin

## Gereksinimler

- Python 3.8+
- Django 5.2
- Pillow
- reportlab
- twilio
- python-dotenv
- django-crispy-forms
- crispy-bootstrap5

## Lisans

Bu proje MIT lisansı altında lisanslanmıştır. Daha fazla bilgi için `LICENSE` dosyasına bakın.
