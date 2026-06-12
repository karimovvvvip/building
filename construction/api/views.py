from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from .serializers import ConstructionCompanySerializer, BuildingSerializer,CommentSerializer
from .models import ConstructionCompany, Building, Comment


class ConstructionCompanySet(ModelViewSet):
    queryset = ConstructionCompany.objects.all()
    serializer_class = ConstructionCompanySerializer
    permission_classes = [IsAuthenticated]


class BuildingSet(ModelViewSet):
    queryset = Building.objects.all()
    serializer_class = BuildingSerializer
    permission_classes = [IsAuthenticated]

class CommentSet(ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated]
    