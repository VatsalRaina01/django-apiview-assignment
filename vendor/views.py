from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Vendor
from .serializers import VendorSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from django.shortcuts import get_object_or_404

class VendorListCreateAPIView(APIView):
    @swagger_auto_schema(
        operation_description="List all vendors",
        responses={200: VendorSerializer(many=True)}
    )
    def get(self, request):
        instances = Vendor.objects.all()
        # Soft delete filter
        is_active = request.query_params.get('is_active')
        if is_active is not None:
            instances = instances.filter(is_active=is_active.lower() == 'true')
            
        serializer = VendorSerializer(instances, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Create a new vendor",
        request_body=VendorSerializer,
        responses={201: VendorSerializer(), 400: "Bad Request"}
    )
    def post(self, request):
        serializer = VendorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class VendorDetailAPIView(APIView):
    def get_object(self, pk):
        return get_object_or_404(Vendor, pk=pk)

    @swagger_auto_schema(
        operation_description="Retrieve a vendor",
        responses={200: VendorSerializer(), 404: "Not Found"}
    )
    def get(self, request, pk):
        instance = self.get_object(pk)
        serializer = VendorSerializer(instance)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Update a vendor",
        request_body=VendorSerializer,
        responses={200: VendorSerializer(), 400: "Bad Request", 404: "Not Found"}
    )
    def put(self, request, pk):
        instance = self.get_object(pk)
        serializer = VendorSerializer(instance, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partial update a vendor",
        request_body=VendorSerializer,
        responses={200: VendorSerializer(), 400: "Bad Request", 404: "Not Found"}
    )
    def patch(self, request, pk):
        instance = self.get_object(pk)
        serializer = VendorSerializer(instance, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a vendor",
        responses={204: "No Content", 404: "Not Found"}
    )
    def delete(self, request, pk):
        instance = self.get_object(pk)
        instance.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
