from django.contrib import admin
from .models.license import License
from .models.profile import Profile
from .models.profile_image import ProfileImage
from .models.profile_text import ProfileText
from .models.project import Project
from .models.project_image import ProjectImage
from .models.project_url import ProjectUrl
from .models.social import Social
from .models.tag import Tag

class ProfileImagesInline(admin.TabularInline):
    model = ProfileImage

class SocialsInline(admin.TabularInline):
    model = Social

class ProfileTextsInline(admin.TabularInline):
    model = ProfileText

class ProjectUrlsInline(admin.TabularInline):
    model = ProjectUrl

class ProjectImagesInline(admin.TabularInline):
    model = ProjectImage

class ProfileAdmin(admin.ModelAdmin):
    list_display = ('get_full_name', 'id', 'is_active', 'displayName')
    inlines = [SocialsInline, ProfileTextsInline, ProfileImagesInline]

class TagAdmin(admin.ModelAdmin):
    pass

class LicenseAdmin(admin.ModelAdmin):
    pass

class ProjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'id', 'visible')
    inlines = [ProjectImagesInline, ProjectUrlsInline]
    pass

admin.site.register(License, LicenseAdmin)
admin.site.register(Tag, TagAdmin)
admin.site.register(Project, ProjectAdmin)
admin.site.register(Profile, ProfileAdmin)