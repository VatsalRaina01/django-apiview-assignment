from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import ProductCourseMapping
from .serializers import ProductCourseMappingSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from django.shortcuts import get_object_or_404

class ProductCourseMappingListCreateAPIView(APIView):
    @swagger_auto_schema(
        operation_description="List all product_course_mappings",
        manual_parameters=[
            openapi.Parameter('product_id', openapi.IN_QUERY, description="Filter by product ID", type=openapi.TYPE_INTEGER),
            openapi.Parameter('course_id', openapi.IN_QUERY, description="Filter by course ID", type=openapi.TYPE_INTEGER),
        ],
        responses={200: ProductCourseMappingSerializer(many=True)}
    )
    def get(self, request):
        instances = ProductCourseMapping.objects.all()
        
        product_id = request.query_params.get('product_id')
        course_id = request.query_params.get('course_id')
        
        if product_id:
            instances = instances.filter(product_id=product_id)
        if course_id:
            instances = instances.filter(course_id=course_id)

        serializer = ProductCourseMappingSerializer(instances, many=True, context={'request': request})
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Create a new product_course_mapping",
        request_body=ProductCourseMappingSerializer,
        responses={201: ProductCourseMappingSerializer(), 400: "Bad Request"}
    )
    def post(self, request):
        serializer = ProductCourseMappingSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            try:
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ProductCourseMappingDetailAPIView(APIView):
    def get_object(self, pk):
        return get_object_or_404(ProductCourseMapping, pk=pk)

    @swagger_auto_schema(
        operation_description="Retrieve a product_course_mapping",
        responses={200: ProductCourseMappingSerializer(), 404: "Not Found"}
    )
    def get(self, request, pk):
        instance = self.get_object(pk)
        serializer = ProductCourseMappingSerializer(instance, context={'request': request})
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Update a product_course_mapping",
        request_body=ProductCourseMappingSerializer,
        responses={200: ProductCourseMappingSerializer(), 400: "Bad Request", 404: "Not Found"}
    )
    def put(self, request, pk):
        instance = self.get_object(pk)
        serializer = ProductCourseMappingSerializer(instance, data=request.data, context={'request': request})
        if serializer.is_valid():
            try:
                serializer.save()
                return Response(serializer.data)
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partial update a product_course_mapping",
        request_body=ProductCourseMappingSerializer,
        responses={200: ProductCourseMappingSerializer(), 400: "Bad Request", 404: "Not Found"}
    )
    def patch(self, request, pk):
        instance = self.get_object(pk)
        serializer = ProductCourseMappingSerializer(instance, data=request.data, partial=True, context={'request': request})
        if serializer.is_valid():
            try:
                serializer.save()
                return Response(serializer.data)
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a product_course_mapping",
        responses={204: "No Content", 404: "Not Found"}
    )
    def delete(self, request, pk):
        instance = self.get_object(pk)
        instance.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
