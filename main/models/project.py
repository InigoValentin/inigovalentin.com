from django.db import models

class License(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=32, unique=True)
    description = models.CharField(max_length=100)
    icon = models.FileField(upload_to="icons/license/", blank=True)
    url = models.CharField()

class Project(models.Model):
    id = models.IntegerField(primary_key=True)
    permalink = models.CharField(max_length=64, unique=True)
    name = models.CharField(max_length=100, unique=True)
    header = models.CharField(max_length=400)
    description = models.TextField()
    comment = models.TextField()
    icon = models.FileField(upload_to="icons/project/", blank=True)
    license = models.ForeignKey(License, on_delete=models.CASCADE, related_name='projectLicense')
    priority = models.IntegerField()
    visible = models.BooleanField()

class ProjectImage(models.Model):
    pk = models.CompositePrimaryKey("project", "id")
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='projectImage')
    id = models.IntegerField()
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.FileField(upload_to="images/projects/", blank=True)
    priority = models.IntegerField()
    visible = models.BooleanField()

class ProjectUrl(models.Model):
    pk = models.CompositePrimaryKey("project", "id")
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='projectUrl')
    id = models.IntegerField()
    name = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.TextField(max_length=100)
    url = models.TextField()
    description = models.TextField()
    priority = models.IntegerField()
    visible = models.BooleanField()

class ProjectTag(models.Model):
    pk = models.CompositePrimaryKey("project", "id")
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='projectTag')
    id = models.IntegerField()
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    icon = models.FileField(upload_to="icons/tag/", blank=True)
    priority = models.IntegerField()
    visible = models.BooleanField()
    def className(self):
        return self.name.replace(" ", "").replace("+", "p").lower()