from django.urls import path
from .views import api_root, RoomList, RoomDetail
from rest_framework.urlpatterns import format_suffix_patterns

urlpatterns =[
    path('', api_root, name='api_root'),
    path('rooms', RoomList.as_view(), name='room-list'),
    path('rooms/<int:pk>/', RoomDetail.as_view(), name='room-detail')

]

urlpatterns = format_suffix_patterns(urlpatterns)
