from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import VendorProductMapping
from .serializers import VendorProductMappingSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from django.shortcuts import get_object_or_404

class VendorProductMappingListCreateAPIView(APIView):
    @swagger_auto_schema(
        operation_description="List all vendor_product_mappings",
        manual_parameters=[
            openapi.Parameter('vendor_id', openapi.IN_QUERY, description="Filter by vendor ID", type=openapi.TYPE_INTEGER),
            openapi.Parameter('product_id', openapi.IN_QUERY, description="Filter by product ID", type=openapi.TYPE_INTEGER),
        ],
        responses={200: VendorProductMappingSerializer(many=True)}
    )
    def get(self, request):
        instances = VendorProductMapping.objects.all()
        
        vendor_id = request.query_params.get('vendor_id')
        product_id = request.query_params.get('product_id')
        
        if vendor_id:
            instances = instances.filter(vendor_id=vendor_id)
        if product_id:
            instances = instances.filter(product_id=product_id)

        serializer = VendorProductMappingSerializer(instances, many=True, context={'request': request})
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Create a new vendor_product_mapping",
        request_body=VendorProductMappingSerializer,
        responses={201: VendorProductMappingSerializer(), 400: "Bad Request"}
    )
    def post(self, request):
        serializer = VendorProductMappingSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            try:
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class VendorProductMappingDetailAPIView(APIView):
    def get_object(self, pk):
        return get_object_or_404(VendorProductMapping, pk=pk)

    @swagger_auto_schema(
        operation_description="Retrieve a vendor_product_mapping",
        responses={200: VendorProductMappingSerializer(), 404: "Not Found"}
    )
    def get(self, request, pk):
        instance = self.get_object(pk)
        serializer = VendorProductMappingSerializer(instance, context={'request': request})
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Update a vendor_product_mapping",
        request_body=VendorProductMappingSerializer,
        responses={200: VendorProductMappingSerializer(), 400: "Bad Request", 404: "Not Found"}
    )
    def put(self, request, pk):
        instance = self.get_object(pk)
        serializer = VendorProductMappingSerializer(instance, data=request.data, context={'request': request})
        if serializer.is_valid():
            try:
                serializer.save()
                return Response(serializer.data)
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partial update a vendor_product_mapping",
        request_body=VendorProductMappingSerializer,
        responses={200: VendorProductMappingSerializer(), 400: "Bad Request", 404: "Not Found"}
    )
    def patch(self, request, pk):
        instance = self.get_object(pk)
        serializer = VendorProductMappingSerializer(instance, data=request.data, partial=True, context={'request': request})
        if serializer.is_valid():
            try:
                serializer.save()
                return Response(serializer.data)
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a vendor_product_mapping",
        responses={204: "No Content", 404: "Not Found"}
    )
    def delete(self, request, pk):
        instance = self.get_object(pk)
        instance.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
