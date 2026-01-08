from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ContactUsViewSet, TechnicalEnquiryViewSet

router = DefaultRouter()
router.register(r'contact-us', ContactUsViewSet, basename='contact-us')
router.register(r'technical-enquiry', TechnicalEnquiryViewSet, basename='technical-enquiry')

urlpatterns = [
    path('', include(router.urls)),
]
