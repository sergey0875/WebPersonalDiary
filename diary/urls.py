
from django.urls import path

from diary import views
from diary.apps import DiaryConfig
from diary.views import EntryListView, PublicDetailFeed, EntryCreateView, EntryDetailView, EntryDeleteView, \
    EntryUpdateView, PublicFeedListView, CommentCreateView, CommentDeleteView

app_name = DiaryConfig.name

urlpatterns = [ path('base/', EntryListView.as_view(), name='base'),

                path('', PublicFeedListView.as_view(), name='public'),
                path('comments/delete/<int:pk>', CommentDeleteView.as_view(), name='comment_delete'),
                path('public/detail/<int:pk>', PublicDetailFeed.as_view(), name='public_detail'),

                path('entry/create/', EntryCreateView.as_view(), name='entry_create_list'),
                path('entry/detail/<int:pk>', EntryDetailView.as_view(), name='entry_detail'),
                path('entry/delete/<int:pk>', EntryDeleteView.as_view(), name='entry_delete'),
                path('entry/update/<int:pk>', EntryUpdateView.as_view(), name='entry_update'),
                path('entry/<int:pk>/unpublish/', views.unpublish_entry, name='unpublish_entry'),

                path('comment/<int:pk>', CommentCreateView.as_view(), name='comment'),



]