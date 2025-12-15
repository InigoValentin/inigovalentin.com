from rest_framework import serializers
from main.models import Project
from main.models.profile import Profile
from .project_image_serializer import ProjectImageSerializer
from .project_url_serializer import ProjectURLSerializer
from .tag_serializer import TagSerializer
from .license_serializer import LicenseSerializer


class ProjectSerializer(serializers.ModelSerializer):
    """ Handles the serialization of project models. """


    class Meta:
        """ Default values for the serializer. """

        model = Project
        """ The model consumed by the serializer. """

        fields = "__all__"
        """ Model fields to include (all of them). """

    images = ProjectImageSerializer(many = True, read_only = True)
    """ Include the project images. """

    urls = ProjectURLSerializer(many = True, read_only = True)
    """ Include the project URLs. """

    tags = TagSerializer(many = True, read_only = True)
    """ Include the project tags. """

    license = LicenseSerializer(read_only = True)
    """ Include the project tags. """

    def __init__(self, *args, **kwargs):
        """ Overrides the initialization for the serializer.

        Used to show different fields depending on wether the user has been
        authenticated in the request.

        Args:
            args (Array): Non keyword arguments.
            kwargs (Array): Keyword arguments.
        """

        super().__init__(*args, **kwargs)
        request = self.context.get("request")
        if request and request.user and isinstance(request.user, Profile):
            pass  # Keep all fields from Meta.fields
        else:
            disallowed_fields = ["visible"]
            # Remove fields in the list
            for field in list(disallowed_fields):
                self.fields.pop(field)
