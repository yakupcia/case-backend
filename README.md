# Kullanıcılar API

Kullanıcılar, postlar, yorumlar, albümler, fotoğraflar ve todo'ları yönetmek için Django ile yazılmış apiler içermektedir.

## 🚀 Özellikler

- **RESTful API** - Django REST Framework ile
- **İç İçe Serializer'lar** - Kullanıcılar ile postlar/yorumlar, albümler/fotoğraflar ve todo'lar
- **Özel Action'lar** - `/api/users/<id>/posts/`, `/api/users/<id>/albums/`, `/api/users/<id>/todos/` ile kullanıcıya özel kaynakları getir
- **Swagger/OpenAPI Dokümantasyonu** - İnteraktif API dokümantasyonu
- **Redis Cache** - Performans optimizasyonu için Redis cache desteği
- **Rate Limiting** - API isteklerini sınırlandırma (anon: 100/saat, user: 1000/saat)
- **Health Check Endpoint** - Sistem sağlık kontrolü (`/health/`)
- **Docker Desteği** - Docker Compose ile kolay kurulum
- **PostgreSQL Veritabanı** - Production-ready veritabanı
- **pgAdmin** - Web tabanlı veritabanı yönetim arayüzü

## 🛠️ Teknoloji Stack'i

- **Python 3.11**
- **Django 4.2.7**
- **Django REST Framework 3.14.0**
- **PostgreSQL 15**
- **Redis 7** - Cache ve session yönetimi için
- **Docker & Docker Compose**
- **drf-spectacular** (Swagger/OpenAPI)
- **django-redis** - Redis cache backend
- **pgAdmin 4**

## 📋 Gereksinimler

- Docker ve Docker Compose kurulu olmalı

## 🔧 Kurulum ve Yapılandırma

### 1. Repository'yi Klonlayın

```bash
git clone <repository-url>
cd be
```

### 2. Container'ları Build Edin ve Başlatın

```bash
docker-compose up --build
```

Bu komut:
- Django uygulama container'ını build eder
- PostgreSQL veritabanını başlatır
- Redis cache servisini başlatır
- pgAdmin web arayüzünü başlatır
- Django development server'ı başlatır

### 3. Migration'ları Çalıştırın

Yeni bir terminal penceresinde:

```bash
# Seçenek 1: Migration script'ini kullanın
./migrate.sh

# Seçenek 2: Manuel olarak çalıştırın
docker-compose exec web python manage.py makemigrations
docker-compose exec web python manage.py migrate
```

### 4. Kurulumu Doğrulayın

API'nin çalışıp çalışmadığını kontrol edin:

```bash
curl http://localhost:8000/api/
```

Mevcut endpoint'leri gösteren bir JSON yanıtı görmelisiniz.

## 📚 API Endpoint'leri

### Base URL
```
http://localhost:8000/api/
```

### API Dokümantasyonu

- **Swagger UI**: http://localhost:8000/api/docs/
- **OpenAPI Schema**: http://localhost:8000/api/schema/

## 📊 Veri Modelleri

### User (Kullanıcı)
- `id` (otomatik)
- `name` (string)
- `username` (string, benzersiz)
- `email` (string, benzersiz)
- `phone` (string, opsiyonel)
- `website` (URL, opsiyonel)
- `address` (nested object, opsiyonel):
  - `street` (string)
  - `suite` (string)
  - `city` (string)
  - `zipcode` (string)
  - `geo` (nested object, opsiyonel):
    - `lat` (string)
    - `lng` (string)
- `company` (nested object, opsiyonel):
  - `name` (string)

### Post
- `id` (otomatik)
- `userId` (integer, ForeignKey → User)
- `title` (string)
- `body` (text)

### Comment (Yorum)
- `id` (otomatik)
- `postId` (integer, ForeignKey → Post)
- `name` (string)
- `email` (string)
- `body` (text)

### Album (Albüm)
- `id` (otomatik)
- `userId` (integer, ForeignKey → User)
- `title` (string)

### Photo (Fotoğraf)
- `id` (otomatik)
- `albumId` (integer, ForeignKey → Album)
- `title` (string)
- `url` (URL)
- `thumbnailUrl` (URL)

### Todo
- `id` (otomatik)
- `userId` (integer, ForeignKey → User)
- `title` (string)
- `completed` (boolean)

## 🔍 API Çağrı Örnekleri

### İç İçe Verilerle Kullanıcı Getir
```bash
curl http://localhost:8000/api/users/1/
```

### Kullanıcının Postlarını Getir
```bash
curl http://localhost:8000/api/users/1/posts/
```

### Kullanıcının Albümlerini Getir
```bash
curl http://localhost:8000/api/users/1/albums/
```

### Kullanıcının Todo'larını Getir
```bash
curl http://localhost:8000/api/users/1/todos/
```

### Health Check
```bash
curl http://localhost:8000/health/
```


## 🐳 Docker Komutları

### Servisleri Başlat
```bash
docker-compose up
```

### Arka Planda Başlat
```bash
docker-compose up -d
```

### Servisleri Durdur
```bash
docker-compose down
```

### Servisleri Durdur ve Volume'ları Kaldır
```bash
docker-compose down -v
```

### Logları Görüntüle
```bash
docker-compose logs web
docker-compose logs db
docker-compose logs redis
```

### Container İçinde Komut Çalıştır
```bash
docker-compose exec web python manage.py shell
docker-compose exec web python manage.py createsuperuser
```

### Değişikliklerden Sonra Yeniden Build Et
```bash
docker-compose up --build
```

## 🗄️ Veritabanı ve Cache Erişimi

### Redis Cache
- **Host**: `redis` (Docker network içinde) veya `localhost` (host'tan)
- **Port**: `6379`
- **Database**: `1` (varsayılan)
- **Key Prefix**: `users_api`

### pgAdmin (Web Arayüzü)
- **URL**: http://localhost:5050
- **Email**: admin@admin.com
- **Şifre**: admin123

### pgAdmin Üzerinden PostgreSQL'e Bağlanma
1. pgAdmin'e giriş yapın
2. "Servers" üzerine sağ tıklayın → "Register" → "Server"
3. **General Sekmesi**:
   - Name: `Docker PostgreSQL`
4. **Connection Sekmesi**:
   - Host: `db` (veya host'tan bağlanıyorsanız `localhost`)
   - Port: `5432`
   - Database: `app_db`
   - Username: `admin`
   - Password: `admin123`

### Doğrudan PostgreSQL Bağlantısı
```bash
docker-compose exec db psql -U admin -d app_db
```

### Redis CLI ile Bağlanma
```bash
docker-compose exec redis redis-cli
```

Redis CLI içinde:
```bash
# Tüm key'leri listele
KEYS *

# Belirli bir key'in değerini getir
GET <key>

# Cache'i temizle
FLUSHDB
```

## 📁 Proje Yapısı

```
be/
├── backend/                 # Django proje ayarları
│   ├── settings.py          # Django yapılandırması
│   ├── urls.py              # Ana URL yönlendirme
│   ├── wsgi.py              # WSGI yapılandırması
│   ├── exceptions.py        # Özel exception handler
│   └── health.py            # Health check endpoint
├── users/                   # Ana uygulama
│   ├── models/              # Veritabanı modelleri
│   │   ├── user.py
│   │   ├── post.py
│   │   ├── comment.py
│   │   ├── album.py
│   │   ├── photo.py
│   │   └── todo.py
│   ├── serializers/         # DRF serializer'ları
│   │   ├── user_serializer.py
│   │   ├── post_serializer.py
│   │   ├── comment_serializer.py
│   │   ├── album_serializer.py
│   │   ├── photo_serializer.py
│   │   └── todo_serializer.py
│   ├── views/               # ViewSet'ler
│   │   ├── user_viewset.py
│   │   ├── post_viewset.py
│   │   ├── comment_viewset.py
│   │   ├── album_viewset.py
│   │   ├── photo_viewset.py
│   │   └── todo_viewset.py
│   ├── urls.py              # Uygulama URL yönlendirme
│   └── admin.py             # Django admin yapılandırması
├── Dockerfile               # Docker image tanımı
├── docker-compose.yml       # Docker Compose yapılandırması
├── requirements.txt         # Python bağımlılıkları
├── manage.py                # Django yönetim script'i
└── migrate.sh               # Migration yardımcı script'i
```

## 🔐 Varsayılan Kimlik Bilgileri

### PostgreSQL
- **Veritabanı**: `app_db`
- **Kullanıcı Adı**: `admin`
- **Şifre**: `admin123`
- **Host**: `db` (Docker network içinde) veya `localhost` (host'tan)
- **Port**: `5432`

### pgAdmin
- **Email**: `admin@admin.com`
- **Şifre**: `admin123`

## 🧪 API'yi Test Etme

### curl Kullanarak
```bash
# Tüm kullanıcıları listele
curl http://localhost:8000/api/users/

# Belirli bir kullanıcıyı getir
curl http://localhost:8000/api/users/1/

# Kullanıcının postlarını getir
curl http://localhost:8000/api/users/1/posts/

# Tüm postları listele
curl http://localhost:8000/api/posts/

# Belirli bir postu getir
curl http://localhost:8000/api/posts/1/
```

### Swagger UI Kullanarak
1. http://localhost:8000/api/docs/ adresini açın
2. Mevcut endpoint'leri keşfedin
3. API çağrılarını doğrudan tarayıcıdan test edin

## 🛠️ Geliştirme

### Django Superuser Oluştur
```bash
docker-compose exec web python manage.py createsuperuser
```

Sonra Django admin'e şu adresten erişin: http://localhost:8000/admin/

### Django Shell Çalıştır
```bash
docker-compose exec web python manage.py shell
```

### Yeni Migration Oluştur
```bash
docker-compose exec web python manage.py makemigrations
```

### Migration'ları Uygula
```bash
docker-compose exec web python manage.py migrate
```

## 🐛 Sorun Giderme

### Port Zaten Kullanımda
Eğer 8000, 5432, 6379 veya 5050 portları zaten kullanılıyorsa, `docker-compose.yml` dosyasını farklı portlar kullanacak şekilde düzenleyin.

### Veritabanı Bağlantı Hataları
1. PostgreSQL container'ının çalıştığından emin olun: `docker-compose ps`
2. Container'ları başlattıktan sonra veritabanının başlatılması için birkaç saniye bekleyin
3. Logları kontrol edin: `docker-compose logs db`

### Redis Bağlantı Hataları
1. Redis container'ının çalıştığından emin olun: `docker-compose ps`
2. Redis loglarını kontrol edin: `docker-compose logs redis`
3. Redis bağlantısını test edin: `docker-compose exec redis redis-cli ping` (yanıt: `PONG`)

### Migration Sorunları
```bash
# Migration'ları sıfırla (UYARI: Bu işlem verileri silecektir)
docker-compose down -v
docker-compose up -d
docker-compose exec web python manage.py makemigrations
docker-compose exec web python manage.py migrate
```

## 📝 Notlar

- API varsayılan olarak sayfalama kullanır (sayfa başına 20 öğe)
- Tüm endpoint'ler standart REST işlemlerini destekler (GET, POST, PUT, DELETE, PATCH)
- User modelindeki address ve company nested object olarak döndürülür ve kabul edilir
- UserViewSet'teki özel action'lar filtrelenmiş sonuçlar sağlar:
  - `/api/users/<id>/posts/` - Kullanıcının postlarını getirir
  - `/api/users/<id>/albums/` - Kullanıcının albümlerini getirir
  - `/api/users/<id>/todos/` - Kullanıcının todo'larını getirir
- Redis cache varsayılan timeout süresi 10 dakikadır (600 saniye)
- Cache key'leri `users_api` prefix'i ile başlar
- Rate limiting aktif: Anonim kullanıcılar 100 istek/saat, authenticated kullanıcılar 1000 istek/saat
- Health check endpoint'i (`/health/`) veritabanı ve Redis bağlantılarını kontrol eder

## 📄 Lisans

Bu bir case study projesidir.

## 👤 Yazar

Yakup KOK

