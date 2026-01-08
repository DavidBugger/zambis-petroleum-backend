from django.db import models
from django.core.validators import FileExtensionValidator


class ContactUs(models.Model):
    CATEGORY_CHOICES = [
        ('partnership', 'Partnership'),
        ('media_press', 'Media/Press'),
    ]
    
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    full_name = models.CharField(max_length=255)
    email = models.EmailField()
    company_organization = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=20)
    message = models.TextField()
    attachment = models.FileField(
        upload_to='contact_attachments/',
        blank=True,
        null=True,
        validators=[FileExtensionValidator(allowed_extensions=['pdf', 'doc', 'docx', 'jpg', 'png'])]
    )
    agree_terms = models.BooleanField(default=False)
    receive_updates = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Contact Us'
        verbose_name_plural = 'Contact Us'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.full_name} - {self.category}"


class TechnicalEnquiry(models.Model):
    PRODUCT_CHOICES = [
        ('marine_gas_oil', 'Marine Gas Oil'),
        ('premium_crude_oil', 'Premium Crude Oil'),
    ]
    
    company_name = models.CharField(max_length=255)
    contact_person = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    product_of_interest = models.CharField(max_length=30, choices=PRODUCT_CHOICES)
    technical_requirements = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Technical Enquiry'
        verbose_name_plural = 'Technical Enquiries'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.company_name} - {self.product_of_interest}"

