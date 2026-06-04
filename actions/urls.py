from django.urls import path
from rest_framework.routers import DefaultRouter
from actions.views import (
    ActionsCreate, GetActions, UpdateActions, DeleteActions, Add
)

router = DefaultRouter()
router.register("actions", ActionsCreate, basename="action")
router.register("actions", GetActions, basename="get-action")
router.register("actions", UpdateActions, basename="update-action")
router.register("actions", DeleteActions, basename="delete-action")
router.register("add", Add, basename="addition")

urlpatterns = router.urls

