from django.contrib import admin
from .models import ContactUs, TechnicalEnquiry


@admin.register(ContactUs)
class ContactUsAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'category', 'email', 'company_organization', 'agree_terms', 'created_at']
    list_filter = ['category', 'agree_terms', 'receive_updates', 'created_at']
    search_fields = ['full_name', 'email', 'company_organization', 'message']
    readonly_fields = ['created_at']
    
    fieldsets = (
        ('Contact Information', {
            'fields': ('category', 'full_name', 'email', 'company_organization', 'phone_number')
        }),
        ('Message', {
            'fields': ('message', 'attachment')
        }),
        ('Preferences', {
            'fields': ('agree_terms', 'receive_updates')
        }),
        ('Metadata', {
            'fields': ('created_at',)
        }),
    )


@admin.register(TechnicalEnquiry)
class TechnicalEnquiryAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'contact_person', 'email', 'product_of_interest', 'created_at']
    list_filter = ['product_of_interest', 'created_at']
    search_fields = ['company_name', 'contact_person', 'email', 'technical_requirements']
    readonly_fields = ['created_at']
    
    fieldsets = (
        ('Company Information', {
            'fields': ('company_name', 'contact_person', 'email', 'phone')
        }),
        ('Product Interest', {
            'fields': ('product_of_interest', 'technical_requirements')
        }),
        ('Metadata', {
            'fields': ('created_at',)
        }),
    )
