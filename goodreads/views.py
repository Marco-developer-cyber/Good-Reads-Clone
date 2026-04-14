from django.shortcuts import render
from django.views import View
from goodreads.models import Book


# Create your views here.
class HomeView(View):
    def get(self, request):
        return render(request, 'home.html')
class BookListView(View):
   def get(self, request):
       books = Book.objects.all()
       return render(request, 'booklist.html', {'books': books})
class BookDetail(View):
    def get(self, request, pk):
        book = Book.objects.get(pk=pk)
        return render(request, 'bookdetail.html', {'book': book})

