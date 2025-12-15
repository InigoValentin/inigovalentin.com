from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from main.models import Profile

class APIKeyAuthentication(BaseAuthentication):
    """ Manages API key authentication. """

    def authenticate(self, request):
        """
        Checks request authentication.

        It uses the header 'Authorization' to match the value against profiles
        API keys.

        Args:
            request (Request): The received request.

        Returns:
            int | None: The ID of the profile the API key belongs to, or None.
        """
        api_key = request.headers.get('Authorization')
        if not api_key:
            return None
        try:
            if len(api_key) > 7 and api_key[0:7].lower() == "bearer ":
                api_key = api_key.split(" ")[1]
            profile = Profile.objects.get(api_key=api_key)
        except (IndexError, Profile.DoesNotExist):
            raise AuthenticationFailed('Invalid API Key')
        return (profile, None)