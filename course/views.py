from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Course
from .serializers import CourseSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from django.shortcuts import get_object_or_404

class CourseListCreateAPIView(APIView):
    @swagger_auto_schema(
        operation_description="List all courses",
        responses={200: CourseSerializer(many=True)}
    )
    def get(self, request):
        instances = Course.objects.all()
        # Soft delete filter
        is_active = request.query_params.get('is_active')
        if is_active is not None:
            instances = instances.filter(is_active=is_active.lower() == 'true')
            
        serializer = CourseSerializer(instances, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Create a new course",
        request_body=CourseSerializer,
        responses={201: CourseSerializer(), 400: "Bad Request"}
    )
    def post(self, request):
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CourseDetailAPIView(APIView):
    def get_object(self, pk):
        return get_object_or_404(Course, pk=pk)

    @swagger_auto_schema(
        operation_description="Retrieve a course",
        responses={200: CourseSerializer(), 404: "Not Found"}
    )
    def get(self, request, pk):
        instance = self.get_object(pk)
        serializer = CourseSerializer(instance)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Update a course",
        request_body=CourseSerializer,
        responses={200: CourseSerializer(), 400: "Bad Request", 404: "Not Found"}
    )
    def put(self, request, pk):
        instance = self.get_object(pk)
        serializer = CourseSerializer(instance, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partial update a course",
        request_body=CourseSerializer,
        responses={200: CourseSerializer(), 400: "Bad Request", 404: "Not Found"}
    )
    def patch(self, request, pk):
        instance = self.get_object(pk)
        serializer = CourseSerializer(instance, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a course",
        responses={204: "No Content", 404: "Not Found"}
    )
    def delete(self, request, pk):
        instance = self.get_object(pk)
        instance.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
