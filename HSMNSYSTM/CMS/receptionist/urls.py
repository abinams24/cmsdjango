from django.urls import path
from .views import PatientListCreateView, PatientDetailView

urlpatterns = [
    path('patients/', PatientListCreateView.as_view(), name='patients'),
    path('patients/<int:pk>/', PatientDetailView.as_view(), name='patient_detail'),
]
