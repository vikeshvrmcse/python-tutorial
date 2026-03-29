# api/urls.py

from django.urls import path, include
from rest_framework_mongoengine.routers import SimpleRouter  # ✅ Use MongoEngine's router
from .views import BookViewSet

router = SimpleRouter()
router.register(r'books', BookViewSet, basename='book')  # ✅ Add basename to avoid .model error

urlpatterns = [
    path('', include(router.urls)),
]
