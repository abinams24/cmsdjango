from django.contrib import admin
from .models import Patient

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'gender', 'phone', 'created_by')
    exclude = ('created_by',)  # hide the field from the form

    def save_model(self, request, obj, form, change):
        if not change:  # only set on create
            obj.created_by = request.user
        obj.save()
