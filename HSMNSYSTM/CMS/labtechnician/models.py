from django.db import models
from doctor.models import LabRequest
from adminapp.models import Staff

class LabReport(models.Model):
    lab_request = models.OneToOneField(LabRequest, on_delete=models.CASCADE)
    technician = models.ForeignKey(Staff, on_delete=models.CASCADE, limit_choices_to={'role': 'LABTECH'})
    result_file = models.FileField(upload_to="lab_reports/")
    comments = models.TextField(blank=True)
    status = models.CharField(max_length=20, default="Completed")

    def __str__(self):
        return f"Report for {self.lab_request.test_name}"
