from django.contrib.auth.models import User
from django.db import models


class ConstructionCompany(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class Building(models.Model):
    company = models.ForeignKey(ConstructionCompany, on_delete=models.CASCADE, related_name='buildings')
    name = models.CharField(max_length=255)
    address = models.CharField(max_length=500)

    def __str__(self):
        return self.name

class Comment(models.Model):
    building = models.ForeignKey(Building, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text

