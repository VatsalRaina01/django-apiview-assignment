import os

APPS = ["vendor", "product", "course", "certification"]
MAPPINGS = [
    ("vendor_product_mapping", "VendorProductMapping", "vendor", "product", "Vendor", "Product"),
    ("product_course_mapping", "ProductCourseMapping", "product", "course", "Product", "Course"),
    ("course_certification_mapping", "CourseCertificationMapping", "course", "certification", "Course", "Certification")
]

BASE_DIR = r"c:\Users\DELL\.gemini\antigravity\scratch\ai_cert_assign"

def create_core():
    os.makedirs(os.path.join(BASE_DIR, "core"), exist_ok=True)
    with open(os.path.join(BASE_DIR, "core", "models.py"), "w") as f:
        f.write('''from django.db import models

class AbstractTimestampModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        abstract = True
''')
    with open(os.path.join(BASE_DIR, "core", "__init__.py"), "w") as f:
        pass

def write_master_files(app_name):
    model_name = app_name.capitalize()
    
    # models.py
    with open(os.path.join(BASE_DIR, app_name, "models.py"), "w") as f:
        f.write(f'''from django.db import models
from core.models import AbstractTimestampModel

class {model_name}(AbstractTimestampModel):
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name
''')
    
    # serializers.py
    with open(os.path.join(BASE_DIR, app_name, "serializers.py"), "w") as f:
        f.write(f'''from rest_framework import serializers
from .models import {model_name}

class {model_name}Serializer(serializers.ModelSerializer):
    class Meta:
        model = {model_name}
        fields = ['id', 'name', 'code', 'description', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
''')

    # urls.py
    with open(os.path.join(BASE_DIR, app_name, "urls.py"), "w") as f:
        f.write(f'''from django.urls import path
from .views import {model_name}ListCreateAPIView, {model_name}DetailAPIView

urlpatterns = [
    path('', {model_name}ListCreateAPIView.as_view(), name='{app_name}-list-create'),
    path('<int:pk>/', {model_name}DetailAPIView.as_view(), name='{app_name}-detail'),
]
''')

    # views.py
    with open(os.path.join(BASE_DIR, app_name, "views.py"), "w") as f:
        f.write(f'''from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import {model_name}
from .serializers import {model_name}Serializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from django.shortcuts import get_object_or_404

class {model_name}ListCreateAPIView(APIView):
    @swagger_auto_schema(
        operation_description="List all {app_name}s",
        responses={{200: {model_name}Serializer(many=True)}}
    )
    def get(self, request):
        instances = {model_name}.objects.all()
        # Soft delete filter
        is_active = request.query_params.get('is_active')
        if is_active is not None:
            instances = instances.filter(is_active=is_active.lower() == 'true')
            
        serializer = {model_name}Serializer(instances, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Create a new {app_name}",
        request_body={model_name}Serializer,
        responses={{201: {model_name}Serializer(), 400: "Bad Request"}}
    )
    def post(self, request):
        serializer = {model_name}Serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class {model_name}DetailAPIView(APIView):
    def get_object(self, pk):
        return get_object_or_404({model_name}, pk=pk)

    @swagger_auto_schema(
        operation_description="Retrieve a {app_name}",
        responses={{200: {model_name}Serializer(), 404: "Not Found"}}
    )
    def get(self, request, pk):
        instance = self.get_object(pk)
        serializer = {model_name}Serializer(instance)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Update a {app_name}",
        request_body={model_name}Serializer,
        responses={{200: {model_name}Serializer(), 400: "Bad Request", 404: "Not Found"}}
    )
    def put(self, request, pk):
        instance = self.get_object(pk)
        serializer = {model_name}Serializer(instance, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partial update a {app_name}",
        request_body={model_name}Serializer,
        responses={{200: {model_name}Serializer(), 400: "Bad Request", 404: "Not Found"}}
    )
    def patch(self, request, pk):
        instance = self.get_object(pk)
        serializer = {model_name}Serializer(instance, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a {app_name}",
        responses={{204: "No Content", 404: "Not Found"}}
    )
    def delete(self, request, pk):
        instance = self.get_object(pk)
        instance.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
''')

def write_mapping_files(app_name, model_name, parent_field, child_field, parent_model, child_model):
    # models.py
    with open(os.path.join(BASE_DIR, app_name, "models.py"), "w") as f:
        f.write(f'''from django.db import models
from core.models import AbstractTimestampModel
from {parent_field}.models import {parent_model}
from {child_field}.models import {child_model}

class {model_name}(AbstractTimestampModel):
    {parent_field} = models.ForeignKey({parent_model}, on_delete=models.CASCADE, related_name="{app_name}")
    {child_field} = models.ForeignKey({child_model}, on_delete=models.CASCADE, related_name="{app_name}")
    primary_mapping = models.BooleanField(default=False)

    class Meta:
        unique_together = ('{parent_field}', '{child_field}')

    def __str__(self):
        return f"{{self.{parent_field}}} -> {{self.{child_field}}}"
''')
    
    # serializers.py
    with open(os.path.join(BASE_DIR, app_name, "serializers.py"), "w") as f:
        f.write(f'''from rest_framework import serializers
from .models import {model_name}

class {model_name}Serializer(serializers.ModelSerializer):
    class Meta:
        model = {model_name}
        fields = ['id', '{parent_field}', '{child_field}', 'primary_mapping', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate(self, data):
        # Prevent same parent-child twice (handled by unique_together but we can add neat msg)
        request_method = self.context['request'].method if 'request' in self.context else None
        
        {parent_field}_val = data.get('{parent_field}')
        {child_field}_val = data.get('{child_field}')
        primary_mapping_val = data.get('primary_mapping', False)

        if self.instance:
            {parent_field}_val = {parent_field}_val or self.instance.{parent_field}
            {child_field}_val = {child_field}_val or self.instance.{child_field}
            if 'primary_mapping' not in data:
                primary_mapping_val = self.instance.primary_mapping
                
        if primary_mapping_val:
            qs = {model_name}.objects.filter({parent_field}={parent_field}_val, primary_mapping=True)
            if self.instance:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise serializers.ValidationError("Only one primary_mapping=True is allowed for a parent.")
                
        return data
''')

    # urls.py
    with open(os.path.join(BASE_DIR, app_name, "urls.py"), "w") as f:
        f.write(f'''from django.urls import path
from .views import {model_name}ListCreateAPIView, {model_name}DetailAPIView

urlpatterns = [
    path('', {model_name}ListCreateAPIView.as_view(), name='{app_name}-list-create'),
    path('<int:pk>/', {model_name}DetailAPIView.as_view(), name='{app_name}-detail'),
]
''')

    # views.py
    with open(os.path.join(BASE_DIR, app_name, "views.py"), "w") as f:
        f.write(f'''from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import {model_name}
from .serializers import {model_name}Serializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from django.shortcuts import get_object_or_404

class {model_name}ListCreateAPIView(APIView):
    @swagger_auto_schema(
        operation_description="List all {app_name}s",
        manual_parameters=[
            openapi.Parameter('{parent_field}_id', openapi.IN_QUERY, description="Filter by {parent_field} ID", type=openapi.TYPE_INTEGER),
            openapi.Parameter('{child_field}_id', openapi.IN_QUERY, description="Filter by {child_field} ID", type=openapi.TYPE_INTEGER),
        ],
        responses={{200: {model_name}Serializer(many=True)}}
    )
    def get(self, request):
        instances = {model_name}.objects.all()
        
        {parent_field}_id = request.query_params.get('{parent_field}_id')
        {child_field}_id = request.query_params.get('{child_field}_id')
        
        if {parent_field}_id:
            instances = instances.filter({parent_field}_id={parent_field}_id)
        if {child_field}_id:
            instances = instances.filter({child_field}_id={child_field}_id)

        serializer = {model_name}Serializer(instances, many=True, context={{'request': request}})
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Create a new {app_name}",
        request_body={model_name}Serializer,
        responses={{201: {model_name}Serializer(), 400: "Bad Request"}}
    )
    def post(self, request):
        serializer = {model_name}Serializer(data=request.data, context={{'request': request}})
        if serializer.is_valid():
            try:
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            except Exception as e:
                return Response({{"error": str(e)}}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class {model_name}DetailAPIView(APIView):
    def get_object(self, pk):
        return get_object_or_404({model_name}, pk=pk)

    @swagger_auto_schema(
        operation_description="Retrieve a {app_name}",
        responses={{200: {model_name}Serializer(), 404: "Not Found"}}
    )
    def get(self, request, pk):
        instance = self.get_object(pk)
        serializer = {model_name}Serializer(instance, context={{'request': request}})
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Update a {app_name}",
        request_body={model_name}Serializer,
        responses={{200: {model_name}Serializer(), 400: "Bad Request", 404: "Not Found"}}
    )
    def put(self, request, pk):
        instance = self.get_object(pk)
        serializer = {model_name}Serializer(instance, data=request.data, context={{'request': request}})
        if serializer.is_valid():
            try:
                serializer.save()
                return Response(serializer.data)
            except Exception as e:
                return Response({{"error": str(e)}}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partial update a {app_name}",
        request_body={model_name}Serializer,
        responses={{200: {model_name}Serializer(), 400: "Bad Request", 404: "Not Found"}}
    )
    def patch(self, request, pk):
        instance = self.get_object(pk)
        serializer = {model_name}Serializer(instance, data=request.data, partial=True, context={{'request': request}})
        if serializer.is_valid():
            try:
                serializer.save()
                return Response(serializer.data)
            except Exception as e:
                return Response({{"error": str(e)}}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a {app_name}",
        responses={{204: "No Content", 404: "Not Found"}}
    )
    def delete(self, request, pk):
        instance = self.get_object(pk)
        instance.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
''')

if __name__ == "__main__":
    create_core()
    for app in APPS:
        write_master_files(app)
    for app_name, model_name, p_f, c_f, p_m, c_m in MAPPINGS:
        write_mapping_files(app_name, model_name, p_f, c_f, p_m, c_m)
