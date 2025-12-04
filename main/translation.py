from modeltranslation.translator import translator, TranslationOptions
from .models.profile_text import ProfileText
from .models.profile_image import ProfileImage
from .models.social import Social
from .models.project import Project
from .models.license import License
from .models.project_image import ProjectImage
from .models.project_url import ProjectUrl
from .models.tag import Tag

class CommonTranslationOptions(TranslationOptions):
    fields = ('name', 'description')

class ProjectTranslationOptions(CommonTranslationOptions):
    fields = ('header', 'comment', )

class ProfileTextTranslationOptions(TranslationOptions):
    fields = ('content', )

class ProfileImageTranslationOptions(TranslationOptions):
    fields = ('name', )

translator.register(Social, CommonTranslationOptions)
translator.register(License, CommonTranslationOptions)
translator.register(Project, ProjectTranslationOptions)
translator.register(ProjectImage, CommonTranslationOptions)
translator.register(ProjectUrl, CommonTranslationOptions)
translator.register(Tag, CommonTranslationOptions)
translator.register(ProfileText, ProfileTextTranslationOptions)
translator.register(ProfileImage, ProfileImageTranslationOptions)


