from modeltranslation.translator import translator, TranslationOptions
from .models.profile import ProfileText, ProfileImage
from .models.social import Social
from .models.project import License, Project, ProjectImage, ProjectUrl, ProjectTag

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
translator.register(ProjectTag, CommonTranslationOptions)
translator.register(ProfileText, ProfileTextTranslationOptions)
translator.register(ProfileImage, ProfileImageTranslationOptions)


