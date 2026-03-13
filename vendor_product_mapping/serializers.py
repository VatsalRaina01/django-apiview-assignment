from rest_framework import serializers
from .models import VendorProductMapping

class VendorProductMappingSerializer(serializers.ModelSerializer):
    class Meta:
        model = VendorProductMapping
        fields = ['id', 'vendor', 'product', 'primary_mapping', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate(self, data):
        # Prevent same parent-child twice (handled by unique_together but we can add neat msg)
        request_method = self.context['request'].method if 'request' in self.context else None
        
        vendor_val = data.get('vendor')
        product_val = data.get('product')
        primary_mapping_val = data.get('primary_mapping', False)

        if self.instance:
            vendor_val = vendor_val or self.instance.vendor
            product_val = product_val or self.instance.product
            if 'primary_mapping' not in data:
                primary_mapping_val = self.instance.primary_mapping
                
        if primary_mapping_val:
            qs = VendorProductMapping.objects.filter(vendor=vendor_val, primary_mapping=True)
            if self.instance:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise serializers.ValidationError("Only one primary_mapping=True is allowed for a parent.")
                
        return data
