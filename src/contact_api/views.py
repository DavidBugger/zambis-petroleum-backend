from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import ContactUs, TechnicalEnquiry
from .serializers import ContactUsSerializer, TechnicalEnquirySerializer


class ContactUsViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Contact Us submissions.
    
    Allows users to submit partnership or media/press inquiries with optional attachments.
    """
    queryset = ContactUs.objects.all()
    serializer_class = ContactUsSerializer
    parser_classes = (MultiPartParser, FormParser, JSONParser)
    
    @swagger_auto_schema(
        operation_description="Create a new contact us submission",
        request_body=ContactUsSerializer,
        responses={
            201: ContactUsSerializer,
            400: "Bad Request - Validation Error"
        }
    )
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(
            {
                'message': 'Contact submission received successfully',
                'data': serializer.data
            },
            status=status.HTTP_201_CREATED,
            headers=headers
        )
    
    @swagger_auto_schema(
        operation_description="List all contact us submissions",
        responses={200: ContactUsSerializer(many=True)}
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Retrieve a specific contact us submission",
        responses={200: ContactUsSerializer}
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)


class TechnicalEnquiryViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Technical Enquiry submissions.
    
    Allows users to submit technical inquiries about products like Marine Gas Oil or Premium Crude Oil.
    """
    queryset = TechnicalEnquiry.objects.all()
    serializer_class = TechnicalEnquirySerializer
    
    @swagger_auto_schema(
        operation_description="Create a new technical enquiry",
        request_body=TechnicalEnquirySerializer,
        responses={
            201: TechnicalEnquirySerializer,
            400: "Bad Request - Validation Error"
        }
    )
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(
            {
                'message': 'Technical enquiry received successfully',
                'data': serializer.data
            },
            status=status.HTTP_201_CREATED,
            headers=headers
        )
    
    @swagger_auto_schema(
        operation_description="List all technical enquiries",
        responses={200: TechnicalEnquirySerializer(many=True)}
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Retrieve a specific technical enquiry",
        responses={200: TechnicalEnquirySerializer}
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

