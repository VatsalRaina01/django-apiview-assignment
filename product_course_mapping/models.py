from django.db import models
from core.models import AbstractTimestampModel
from product.models import Product
from course.models import Course

class ProductCourseMapping(AbstractTimestampModel):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="product_course_mapping")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="product_course_mapping")
    primary_mapping = models.BooleanField(default=False)

    class Meta:
        unique_together = ('product', 'course')

    def __str__(self):
        return f"{self.product} -> {self.course}"
