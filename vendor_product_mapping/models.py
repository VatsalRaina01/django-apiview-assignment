from django.db import models
from core.models import AbstractTimestampModel
from vendor.models import Vendor
from product.models import Product

class VendorProductMapping(AbstractTimestampModel):
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name="vendor_product_mapping")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="vendor_product_mapping")
    primary_mapping = models.BooleanField(default=False)

    class Meta:
        unique_together = ('vendor', 'product')

    def __str__(self):
        return f"{self.vendor} -> {self.product}"
