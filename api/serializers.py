from rest_framework import serializers
from main.models import Project
from main.models.profile import Profile

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Get the request from context
        request = self.context.get('request')

        # Customize fields based on authentication
        if request and request.user and isinstance(request.user, Profile):
            pass  # Keep all fields from Meta.fields
        else:
            # Anonymous users see only public fields
            disallowed_fields = ['visible']
            # Remove fields not in allowed_fields
            for field in list(disallowed_fields):
                self.fields.pop(field)
