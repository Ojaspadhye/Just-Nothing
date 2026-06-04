from rest_framework import serializers
from actions.models import (actions)
from rest_framework.exceptions import ValidationError
from django.utils.timezone import now

class ActionsSerializers(serializers.Serializer):
    todo = serializers.CharField(max_length=100)
    discription = serializers.CharField(max_length=100, required=False)

    complition = serializers.DateTimeField(required=False) ## For now not required

    is_periodic = serializers.BooleanField(required=False)
    periodic = serializers.DateTimeField(required=False)

    def validate_todo(self, todo):

        todo = todo.strip().lower()

        if actions.objects.filter(todo__iexact=todo).exists():
            raise ValidationError("Todo already exists")

        return todo

    def validate(self, attrs):
        todo = attrs.get("todo")
        is_periodic = attrs.get("is_periodic", False)
        periodic = attrs.get("periodic")
        completion_time = attrs.get("completion_time") 

        if not todo:
            raise ValidationError("todo/Action not provided")

                
        attrs["is_periodic"] = is_periodic


        if (periodic and not is_periodic) or (is_periodic and not periodic):
            raise ValidationError(
                "is_periodic and periodic conflict"
            )
        
        '''
        if not periodic and (completion_time > now().time()):
            raise ValidationError("Action cannot be behid current time")
        '''

        return attrs


class UpdateSerializers(serializers.Serializer):
    todo = serializers.CharField(max_length=100, required=False)
    discription = serializers.CharField(max_length=100, required=False)
    complition = serializers.DateTimeField(required=False)\

    def validate(self, attrs):
        todo = attrs.get("todo")
        if todo:
            if actions.objects.filter(todo__iexact=todo).exists():
                return {"error": "todo title alredy taken"}
        
        return attrs


class GetActionSerializers(serializers.ModelSerializer):

    action = serializers.SerializerMethodField()
    periodicity = serializers.SerializerMethodField()
    completion_idea = serializers.SerializerMethodField()

    class Meta:
        model = actions
        fields = [
            'id',
            'action',
            'periodicity',
            'completion_idea',
        ]

    def get_action(self, obj):
        return {
            'action_title': obj.todo,
            'action_discription': obj.discription,
            'created_at': obj.created_at
        }

    def get_periodicity(self, obj):
        return {
            'is_periodic': obj.is_periodic,
            'periodic': obj.periodic
        }

    def get_completion_idea(self, obj):
        return {
            'status': obj.completed,
            'time': obj.complition
        }

