from rest_framework import serializers
from .models import ProductCourseMapping

class ProductCourseMappingSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductCourseMapping
        fields = ['id', 'product', 'course', 'primary_mapping', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate(self, data):
        # Prevent same parent-child twice (handled by unique_together but we can add neat msg)
        request_method = self.context['request'].method if 'request' in self.context else None
        
        product_val = data.get('product')
        course_val = data.get('course')
        primary_mapping_val = data.get('primary_mapping', False)

        if self.instance:
            product_val = product_val or self.instance.product
            course_val = course_val or self.instance.course
            if 'primary_mapping' not in data:
                primary_mapping_val = self.instance.primary_mapping
                
        if primary_mapping_val:
            qs = ProductCourseMapping.objects.filter(product=product_val, primary_mapping=True)
            if self.instance:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise serializers.ValidationError("Only one primary_mapping=True is allowed for a parent.")
                
        return data
