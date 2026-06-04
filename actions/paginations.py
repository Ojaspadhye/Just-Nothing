from rest_framework.pagination import PageNumberPagination
from datetime import date

class ActionPagination(PageNumberPagination):
    
    def date_pagination(self, queryset, request, view=None):
        today = date.today()
        queryset = queryset.filter(created_at__date=today)

        return super().paginate_queryset(queryset, request, view)


