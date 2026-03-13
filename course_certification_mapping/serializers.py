from rest_framework import serializers
from .models import CourseCertificationMapping

class CourseCertificationMappingSerializer(serializers.ModelSerializer):
    class Meta:
        model = CourseCertificationMapping
        fields = ['id', 'course', 'certification', 'primary_mapping', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate(self, data):
        # Prevent same parent-child twice (handled by unique_together but we can add neat msg)
        request_method = self.context['request'].method if 'request' in self.context else None
        
        course_val = data.get('course')
        certification_val = data.get('certification')
        primary_mapping_val = data.get('primary_mapping', False)

        if self.instance:
            course_val = course_val or self.instance.course
            certification_val = certification_val or self.instance.certification
            if 'primary_mapping' not in data:
                primary_mapping_val = self.instance.primary_mapping
                
        if primary_mapping_val:
            qs = CourseCertificationMapping.objects.filter(course=course_val, primary_mapping=True)
            if self.instance:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise serializers.ValidationError("Only one primary_mapping=True is allowed for a parent.")
                
        return data
