from rest_framework.routers import DefaultRouter

from .views import ConstructionCompanySet, BuildingSet, CommentSet

router = DefaultRouter()

router.register('companies', ConstructionCompanySet)
router.register('buildings', BuildingSet)
router.register('comments', CommentSet)

urlpatterns = router.urls
