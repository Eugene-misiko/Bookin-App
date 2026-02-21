from django.urls import path
from views import api_root,RoomList
from rest_framework.urlpatterns import format_suffix_patterns

urlpatterns =[
    path('', api_root, name='api_root'),
    path('rooms', RoomList.as_view(), name='room-list')

]

urlpatterns += format_suffix_patterns(urlpatterns)
