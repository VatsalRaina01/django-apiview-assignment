# Django APIView Only Assignment

This repository contains a modular Django REST Framework backend for managing Vendors, Products, Courses, Certifications, and their mappings.

## Project Structure
The project follows a modular structure where each master entity and mapping has its own dedicated Django application.
- `core`: Shared abstract models (e.g., timestamps).
- `vendor`: Manages Vendors.
- `product`: Manages Products.
- `course`: Manages Courses.
- `certification`: Manages Certifications.
- `vendor_product_mapping`: Manages mappings between Vendors and Products.
- `product_course_mapping`: Manages mappings between Products and Courses.
- `course_certification_mapping`: Manages mappings between Courses and Certifications.

## Setup Instructions

### 1. Create a Virtual Environment
```bash
python -m venv venv
# Windows
.\venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install django djangorestframework drf-yasg
```

### 3. Run Migrations
Apply the database migrations to create the required tables in SQLite:
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create a Superuser (Optional, for Django Admin)
```bash
python manage.py createsuperuser
```

### 5. Run the Server
```bash
python manage.py runserver
```

## API Documentation
The API documentation is automatically generated using `drf-yasg`.
- **Swagger UI**: [http://127.0.0.1:8000/swagger/](http://127.0.0.1:8000/swagger/)
- **ReDoc**: [http://127.0.0.1:8000/redoc/](http://127.0.0.1:8000/redoc/)

## API Usage Examples
Endpoints available under `/api/`:

### Master APIs
- `GET /api/vendors/`
- `POST /api/vendors/`
- `GET /api/vendors/<id>/`
- `PUT /api/vendors/<id>/`
- `PATCH /api/vendors/<id>/`
- `DELETE /api/vendors/<id>/`
*(Similarly for products, courses, and certifications).*

### Mapping APIs Filters
You can filter mappings by their parent or child entities.
- `GET /api/vendor-product-mappings/?vendor_id=1`
- `GET /api/product-course-mappings/?course_id=2`

### Request Examples
**Create Vendor**
```json
POST /api/vendors/
{
  "name": "AWS",
  "code": "aws_01",
  "description": "Amazon Web Services"
}
```

**Create Vendor-Product Mapping**
```json
POST /api/vendor-product-mappings/
{
  "vendor": 1,
  "product": 1,
  "primary_mapping": true
}
```

## Features Demonstrated
1. **APIView Only**: ViewSets, GenericAPIView, and Mixins are purposefully avoided.
2. **Modularity**: Completely decoupled applications handling standard operations.
3. **Validations**: Unique master codes, avoiding duplicated relationships via `unique_together` and validation overrides, enforcing single `primary_mapping` at identical depths.
4. **Filtering**: `query_params` checks inside `get` request payloads to limit scope.
5. **Swagger Metadata**: `swagger_auto_schema` is heavily populated specifying exact HTTP responses.
