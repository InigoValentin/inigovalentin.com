from django.contrib import admin
from .models import License, Profile, ProfileImage, ProfileText, Project, ProjectImage, ProjectUrl, Social, Tag, Message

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
    list_display = ('name', 'id', 'priority', 'visible')
    inlines = [ProjectImagesInline, ProjectUrlsInline]
    pass

class MessageAdmin(admin.ModelAdmin):
    list_display = ('id', 'sent', 'name', 'email', 'short_text')

admin.site.register(License, LicenseAdmin)
admin.site.register(Tag, TagAdmin)
admin.site.register(Project, ProjectAdmin)
admin.site.register(Profile, ProfileAdmin)
admin.site.register(Message, MessageAdmin)