from django.urls import path
from goodreads.views import HomeView, BookListView,BookDetail


urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('books/', BookListView.as_view(), name='books'),
    path('book/<int:pk>/', BookDetail.as_view(), name='book_detail'),
]
