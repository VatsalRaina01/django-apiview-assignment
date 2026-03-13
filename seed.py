import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from vendor.models import Vendor
from product.models import Product
from course.models import Course
from certification.models import Certification
from vendor_product_mapping.models import VendorProductMapping
from product_course_mapping.models import ProductCourseMapping
from course_certification_mapping.models import CourseCertificationMapping

def seed_data():
    print("Seeding Vendors...")
    v1, _ = Vendor.objects.get_or_create(code="V1", defaults={"name": "Vendor A", "description": "Desc A"})
    v2, _ = Vendor.objects.get_or_create(code="V2", defaults={"name": "Vendor B", "description": "Desc B"})

    print("Seeding Products...")
    p1, _ = Product.objects.get_or_create(code="P1", defaults={"name": "Product X", "description": "Desc X"})
    p2, _ = Product.objects.get_or_create(code="P2", defaults={"name": "Product Y", "description": "Desc Y"})

    print("Seeding Courses...")
    c1, _ = Course.objects.get_or_create(code="C1", defaults={"name": "Course M", "description": "Desc M"})
    c2, _ = Course.objects.get_or_create(code="C2", defaults={"name": "Course N", "description": "Desc N"})

    print("Seeding Certifications...")
    cert1, _ = Certification.objects.get_or_create(code="CERT1", defaults={"name": "Cert 1", "description": "Desc 1"})
    cert2, _ = Certification.objects.get_or_create(code="CERT2", defaults={"name": "Cert 2", "description": "Desc 2"})

    print("Seeding Mappings...")
    VendorProductMapping.objects.get_or_create(vendor=v1, product=p1, defaults={"primary_mapping": True})
    VendorProductMapping.objects.get_or_create(vendor=v2, product=p2, defaults={"primary_mapping": True})
    
    ProductCourseMapping.objects.get_or_create(product=p1, course=c1, defaults={"primary_mapping": True})
    ProductCourseMapping.objects.get_or_create(product=p2, course=c2, defaults={"primary_mapping": True})

    CourseCertificationMapping.objects.get_or_create(course=c1, certification=cert1, defaults={"primary_mapping": True})
    CourseCertificationMapping.objects.get_or_create(course=c2, certification=cert2, defaults={"primary_mapping": True})

    print("Database seeded successfully!")

if __name__ == '__main__':
    seed_data()
