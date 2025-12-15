from modeltranslation.translator import translator, TranslationOptions
from .models import \
  ProfileText, ProfileImage, Social, Project, License, ProjectImage, ProjectURL, Tag


class CommonTranslationOptions(TranslationOptions):
    """ Defines the translatable fields for a common model. """

    fields = ("name", "description",)
    """ The fields to translate. """


class ProjectTranslationOptions(CommonTranslationOptions):
    """ Defines the translatable fields for a project model. """

    fields = ("header", "comment",)
    """ The fields to translate. """


class ProfileTextTranslationOptions(TranslationOptions):
    """ Defines the translatable fields for a profile text model. """

    fields = ("content",)
    """ The fields to translate. """


class ProfileImageTranslationOptions(TranslationOptions):
    """ Defines the translatable fields for a profile image model. """

    fields = ("name",)
    """ The fields to translate. """


translator.register(Social, CommonTranslationOptions)
translator.register(License, CommonTranslationOptions)
translator.register(Project, ProjectTranslationOptions)
translator.register(ProjectImage, CommonTranslationOptions)
translator.register(ProjectURL, CommonTranslationOptions)
translator.register(Tag, CommonTranslationOptions)
translator.register(ProfileText, ProfileTextTranslationOptions)
translator.register(ProfileImage, ProfileImageTranslationOptions)


