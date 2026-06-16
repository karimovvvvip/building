from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from .serializers import ConstructionCompanySerializer,BuildingSerializer,CommentSerializer
from .models import ConstructionCompany, Building, Comment


class ConstructionCompanySet(ModelViewSet):
    queryset = (
        ConstructionCompany.objects
        .prefetch_related('buildings')
        .only('id', 'name')
    )
    serializer_class = ConstructionCompanySerializer
    permission_classes = [IsAuthenticated]


class BuildingSet(ModelViewSet):
    queryset = (
        Building.objects
        .select_related('company')
        .prefetch_related('comments')
        .only(
            'id',
            'name',
            'address',
            'company__name'
        )
    )
    serializer_class = BuildingSerializer
    permission_classes = [IsAuthenticated]


class CommentSet(ModelViewSet):
    queryset = (
        Comment.objects
        .select_related('building', 'user')
        .defer('text')
    )
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated]