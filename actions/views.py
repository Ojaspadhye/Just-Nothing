from rest_framework.exceptions import ValidationError
from rest_framework import viewsets
from rest_framework.parsers import JSONParser
from rest_framework.permissions import (AllowAny, IsAuthenticated)
from actions.serializers import (ActionsSerializers, GetActionSerializers, UpdateSerializers)
from actions.services import (ActionServices)
from actions.paginations import (ActionPagination)
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from actions.models import actions
from actions.tasks import get_unfinished_tasks
from rest_framework.decorators import api_view

# Create your views here.

class ActionsCreate(viewsets.ViewSet):
    parser_classes = [JSONParser]
    permission_classes = [AllowAny]
    throttle_classes = []

    @action(detail=False, methods=["post"], url_path="make_actions")
    def make_actions_views(self, request):
        serializer = ActionsSerializers(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            response = ActionServices.action_create(serializer.validated_data)
            return Response(
                response,
                status=status.HTTP_201_CREATED
            )
        
        except Exception as e:
            return Response(
                {"error": "Somthing went wrong"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class GetActions(viewsets.ReadOnlyModelViewSet):
    serializer_class = GetActionSerializers
    pagination_class = ActionPagination

    def get_queryset(self):
        return ActionServices.get_actions(self.request.GET)

'''
class GetActions(viewsets.ReadOnlyModelViewSet):
    parser_classes = [JSONParser]
    serializer_class = GetActionSerializers
    pagination_class = ActionPagination

    @action(detail=False, methods=["get"], url_path="get_actions")
    def get_actions_views(self, *args, **kwargs):
        try:
            return ActionServices.get_actions(self.request.GET)
        
        except Exception as e:
            return Response({"error": f"{e}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
'''

class UpdateActions(viewsets.ViewSet):
    parser_classes = [JSONParser]

    @action(detail=True, methods=["patch", "put"], url_path="update_actions")
    def update_sctions_views(self, request, pk=None):
        serializer = UpdateSerializers(data=request.data)
        serializer.is_valid(raise_exception=True)

        if not pk:
            raise ValidationError()

        try:
            response = ActionServices.update_actions(data=serializer.validated_data, pk=pk)
            return Response(response)

        except AttributeError as e:
            return Response({"error": f"{e}"})
        
        except Exception as e:
            return Response({"error": f"{e}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class DeleteActions(viewsets.ViewSet):
    parser_classes = [JSONParser]

    @action(detail=True, methods=["delete"], url_path="delete_action")
    def delete_action(self, request, pk=None):
        if not pk:
            raise actions.DoesNotExist
        
        try:
            response = ActionServices.delete_actions(pk)

            return Response(response)
        
        except Exception:
            return Response(
                {"error": "Somthing went wrong in system"}
            )


class Add(viewsets.ViewSet):

    @action(
        detail=False,
        methods=["post"],
        url_path=r"(?P<a>\d+)/(?P<b>\d+)"
    )
    def add(self, request, a=None, b=None):
        task = get_unfinished_tasks()
        return Response({
            "task_id": task.id,
            "status": task.status
        })
