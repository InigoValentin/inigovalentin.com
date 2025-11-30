from django.db import models
from datetime import datetime

class Profile(models.Model):
    id = models.IntegerField(primary_key=True)
    firstName = models.CharField(max_length=32)
    lastName = models.CharField(max_length=32)
    displayName = models.CharField(max_length=32)
    year = models.IntegerField()
    def mainImage(self):
        return self.profileImage.first()
    def images(self):
        return self.profileImage.all().order_by('priority')
    def texts(self, key):
        return self.profileText.filter(key=key).order_by('priority')
    def tagline(self):
        tagline = self.profileText.filter(key="TAGLINE").first()
        if tagline:
            return tagline.content
        return ""
    def bio(self):
        bio = self.profileText.filter(key="BIO").first()
        if bio:
            return bio.content
        return ""
    def copyright(self):
        return "Copyright {} {} {} - {}".format(self.firstName, self.lastName, self.year, datetime.now().year)

class ProfileText(models.Model):
    pk = models.CompositePrimaryKey("profile", "key")
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='profileText')
    key = models.CharField(max_length=32, unique=True)
    content = models.CharField()
    homePage = models.BooleanField()
    profilePage = models.BooleanField()
    priority = models.IntegerField()

class ProfileImage(models.Model):
    pk = models.CompositePrimaryKey("profile", "id")
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='profileImage')
    id = models.IntegerField()
    name = models.CharField(max_length=100, unique=True)
    image = models.FileField(upload_to="images/profile/", blank=True)
    priority = models.IntegerField()
    visible = models.BooleanField()