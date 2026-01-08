from rest_framework import serializers
from .models import ContactUs, TechnicalEnquiry


class ContactUsSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactUs
        fields = [
            'id',
            'category',
            'full_name',
            'email',
            'company_organization',
            'phone_number',
            'message',
            'attachment',
            'agree_terms',
            'receive_updates',
            'created_at'
        ]
        read_only_fields = ['id', 'created_at']
    
    def validate_agree_terms(self, value):
        if not value:
            raise serializers.ValidationError("You must agree to terms and conditions")
        return value


class TechnicalEnquirySerializer(serializers.ModelSerializer):
    class Meta:
        model = TechnicalEnquiry
        fields = [
            'id',
            'company_name',
            'contact_person',
            'email',
            'phone',
            'product_of_interest',
            'technical_requirements',
            'created_at'
        ]
        read_only_fields = ['id', 'created_at']
