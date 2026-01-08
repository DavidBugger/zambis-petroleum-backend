# Contact & Technical Enquiry API

A comprehensive Django REST API for managing contact submissions and technical enquiries with integrated Swagger/ReDoc documentation.

## 📁 Project Structure

```
contact_project/
├── manage.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── contact_project/              # Main project directory
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── contact_api/                  # Main app directory
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── tests.py
│   │
│   └── migrations/
│       └── __init__.py
│
├── media/                        # User uploaded files
│   └── contact_attachments/
│
└── static/                       # Static files (CSS, JS, images)
    └── .gitkeep
```

## 🚀 Features

- ✅ RESTful API with Django REST Framework
- ✅ Swagger UI documentation (`/swagger/`)
- ✅ ReDoc documentation (`/redoc/`)
- ✅ File upload support for contact attachments
- ✅ Django Admin interface
- ✅ Input validation and error handling
- ✅ Two separate endpoints for different inquiry types
- ✅ Dropdown fields for categories and products
- ✅ Terms agreement validation

## 📋 API Endpoints

### Contact Us Endpoint
**POST** `/api/contact-us/`
- Submit contact form with optional attachment
- Required fields: category, full_name, email, company_organization, phone_number, message, agree_terms

**GET** `/api/contact-us/`
- List all contact submissions

**GET** `/api/contact-us/{id}/`
- Retrieve specific contact submission

### Technical Enquiry Endpoint
**POST** `/api/technical-enquiry/`
- Submit technical enquiry
- Required fields: company_name, contact_person, email, phone, product_of_interest, technical_requirements

**GET** `/api/technical-enquiry/`
- List all technical enquiries

**GET** `/api/technical-enquiry/{id}/`
- Retrieve specific technical enquiry

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8+
- pip
- virtualenv (recommended)

### Step 1: Clone or Create Project

```bash
# Create project directory
mkdir contact_project
cd contact_project
```

### Step 2: Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

Create a `requirements.txt` file:

```txt
Django>=4.2.0
djangorestframework>=3.14.0
drf-yasg>=1.21.7
Pillow>=10.0.0
python-decouple>=3.8
```

Install packages:

```bash
pip install -r requirements.txt
```

### Step 4: Create Django Project

```bash
# Create Django project
django-admin startproject contact_project .

# Create app
python manage.py startapp contact_api
```

### Step 5: Configure Settings

Update `contact_project/settings.py`:

```python
# Add to INSTALLED_APPS
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Third party apps
    'rest_framework',
    'drf_yasg',
    
    # Local apps
    'contact_api',
]

# REST Framework configuration
REST_FRAMEWORK = {
    'DEFAULT_PARSER_CLASSES': [
        'rest_framework.parsers.JSONParser',
        'rest_framework.parsers.MultiPartParser',
        'rest_framework.parsers.FormParser',
    ],
}

# Media files
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Static files
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
```

### Step 6: Copy Code Files

Copy the code from the artifact into respective files:
- `contact_api/models.py`
- `contact_api/serializers.py`
- `contact_api/views.py`
- `contact_api/urls.py` (app level)
- `contact_project/urls.py` (project level)
- `contact_api/admin.py`

### Step 7: Database Setup

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser
```

### Step 8: Run Development Server

```bash
python manage.py runserver
```

## 📱 Usage

### Access Documentation
- **Swagger UI**: http://localhost:8000/swagger/
- **ReDoc**: http://localhost:8000/redoc/
- **Django Admin**: http://localhost:8000/admin/

### Example API Requests

#### Submit Contact Us Form

```bash
curl -X POST http://localhost:8000/api/contact-us/ \
  -H "Content-Type: application/json" \
  -d '{
    "category": "partnership",
    "full_name": "John Doe",
    "email": "john@example.com",
    "company_organization": "Acme Corp",
    "phone_number": "+1234567890",
    "message": "Interested in partnership opportunities",
    "agree_terms": true,
    "receive_updates": true
  }'
```

#### Submit Contact Us with Attachment

```bash
curl -X POST http://localhost:8000/api/contact-us/ \
  -F "category=media_press" \
  -F "full_name=Jane Smith" \
  -F "email=jane@example.com" \
  -F "company_organization=Media House" \
  -F "phone_number=+1234567890" \
  -F "message=Press inquiry about your services" \
  -F "agree_terms=true" \
  -F "receive_updates=false" \
  -F "attachment=@/path/to/file.pdf"
```

#### Submit Technical Enquiry

```bash
curl -X POST http://localhost:8000/api/technical-enquiry/ \
  -H "Content-Type: application/json" \
  -d '{
    "company_name": "Marine Solutions Ltd",
    "contact_person": "Robert Johnson",
    "email": "robert@marinesolutions.com",
    "phone": "+1234567890",
    "product_of_interest": "marine_gas_oil",
    "technical_requirements": "Need 5000 barrels, ISO 8217 DMB grade"
  }'
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file for sensitive configurations:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
```

### .gitignore

Create a `.gitignore` file:

```
# Python
*.py[cod]
__pycache__/
*.so
*.egg
*.egg-info/
dist/
build/

# Django
*.log
db.sqlite3
/media
/staticfiles

# Environment
.env
venv/
env/

# IDE
.vscode/
.idea/
*.swp
*.swo
```

## 🗂️ Database Models

### ContactUs Model
- `category` - Choice field (partnership, media/press)
- `full_name` - CharField
- `email` - EmailField
- `company_organization` - CharField
- `phone_number` - CharField
- `message` - TextField
- `attachment` - FileField (optional)
- `agree_terms` - BooleanField
- `receive_updates` - BooleanField
- `created_at` - DateTimeField (auto)

### TechnicalEnquiry Model
- `company_name` - CharField
- `contact_person` - CharField
- `email` - EmailField
- `phone` - CharField
- `product_of_interest` - Choice field (marine_gas_oil, premium_crude_oil)
- `technical_requirements` - TextField
- `created_at` - DateTimeField (auto)

## 🧪 Testing

Run tests:

```bash
python manage.py test contact_api
```

## 📦 Deployment

### Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### Production Settings

- Set `DEBUG = False`
- Configure `ALLOWED_HOSTS`
- Use PostgreSQL instead of SQLite
- Configure proper CORS headers
- Set up proper media file storage (AWS S3, etc.)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License.

## 📧 Contact

For questions or support, please contact: contact@yourcompany.com

## 🔗 Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [drf-yasg Documentation](https://drf-yasg.readthedocs.io/)

---

**Version:** 1.0.0  
**Last Updated:** October 2025