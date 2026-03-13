from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import CourseCertificationMapping
from .serializers import CourseCertificationMappingSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from django.shortcuts import get_object_or_404

class CourseCertificationMappingListCreateAPIView(APIView):
    @swagger_auto_schema(
        operation_description="List all course_certification_mappings",
        manual_parameters=[
            openapi.Parameter('course_id', openapi.IN_QUERY, description="Filter by course ID", type=openapi.TYPE_INTEGER),
            openapi.Parameter('certification_id', openapi.IN_QUERY, description="Filter by certification ID", type=openapi.TYPE_INTEGER),
        ],
        responses={200: CourseCertificationMappingSerializer(many=True)}
    )
    def get(self, request):
        instances = CourseCertificationMapping.objects.all()
        
        course_id = request.query_params.get('course_id')
        certification_id = request.query_params.get('certification_id')
        
        if course_id:
            instances = instances.filter(course_id=course_id)
        if certification_id:
            instances = instances.filter(certification_id=certification_id)

        serializer = CourseCertificationMappingSerializer(instances, many=True, context={'request': request})
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Create a new course_certification_mapping",
        request_body=CourseCertificationMappingSerializer,
        responses={201: CourseCertificationMappingSerializer(), 400: "Bad Request"}
    )
    def post(self, request):
        serializer = CourseCertificationMappingSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            try:
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CourseCertificationMappingDetailAPIView(APIView):
    def get_object(self, pk):
        return get_object_or_404(CourseCertificationMapping, pk=pk)

    @swagger_auto_schema(
        operation_description="Retrieve a course_certification_mapping",
        responses={200: CourseCertificationMappingSerializer(), 404: "Not Found"}
    )
    def get(self, request, pk):
        instance = self.get_object(pk)
        serializer = CourseCertificationMappingSerializer(instance, context={'request': request})
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Update a course_certification_mapping",
        request_body=CourseCertificationMappingSerializer,
        responses={200: CourseCertificationMappingSerializer(), 400: "Bad Request", 404: "Not Found"}
    )
    def put(self, request, pk):
        instance = self.get_object(pk)
        serializer = CourseCertificationMappingSerializer(instance, data=request.data, context={'request': request})
        if serializer.is_valid():
            try:
                serializer.save()
                return Response(serializer.data)
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partial update a course_certification_mapping",
        request_body=CourseCertificationMappingSerializer,
        responses={200: CourseCertificationMappingSerializer(), 400: "Bad Request", 404: "Not Found"}
    )
    def patch(self, request, pk):
        instance = self.get_object(pk)
        serializer = CourseCertificationMappingSerializer(instance, data=request.data, partial=True, context={'request': request})
        if serializer.is_valid():
            try:
                serializer.save()
                return Response(serializer.data)
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a course_certification_mapping",
        responses={204: "No Content", 404: "Not Found"}
    )
    def delete(self, request, pk):
        instance = self.get_object(pk)
        instance.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
