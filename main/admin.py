from django.contrib import admin

# Register your models here.
from main.models.project import Project, License


class LicenseAdmin(admin.ModelAdmin):
    pass

class ProjectAdmin(admin.ModelAdmin):
    pass

admin.site.register(License, LicenseAdmin)
admin.site.register(Project, ProjectAdmin)