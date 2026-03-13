from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Certification
from .serializers import CertificationSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from django.shortcuts import get_object_or_404

class CertificationListCreateAPIView(APIView):
    @swagger_auto_schema(
        operation_description="List all certifications",
        responses={200: CertificationSerializer(many=True)}
    )
    def get(self, request):
        instances = Certification.objects.all()
        # Soft delete filter
        is_active = request.query_params.get('is_active')
        if is_active is not None:
            instances = instances.filter(is_active=is_active.lower() == 'true')
            
        serializer = CertificationSerializer(instances, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Create a new certification",
        request_body=CertificationSerializer,
        responses={201: CertificationSerializer(), 400: "Bad Request"}
    )
    def post(self, request):
        serializer = CertificationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CertificationDetailAPIView(APIView):
    def get_object(self, pk):
        return get_object_or_404(Certification, pk=pk)

    @swagger_auto_schema(
        operation_description="Retrieve a certification",
        responses={200: CertificationSerializer(), 404: "Not Found"}
    )
    def get(self, request, pk):
        instance = self.get_object(pk)
        serializer = CertificationSerializer(instance)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Update a certification",
        request_body=CertificationSerializer,
        responses={200: CertificationSerializer(), 400: "Bad Request", 404: "Not Found"}
    )
    def put(self, request, pk):
        instance = self.get_object(pk)
        serializer = CertificationSerializer(instance, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partial update a certification",
        request_body=CertificationSerializer,
        responses={200: CertificationSerializer(), 400: "Bad Request", 404: "Not Found"}
    )
    def patch(self, request, pk):
        instance = self.get_object(pk)
        serializer = CertificationSerializer(instance, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a certification",
        responses={204: "No Content", 404: "Not Found"}
    )
    def delete(self, request, pk):
        instance = self.get_object(pk)
        instance.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
