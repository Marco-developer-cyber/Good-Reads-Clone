from django.shortcuts import render, redirect
from django.views import View
from goodreads.models import Book, Review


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
    def post(self,request,pk):
        book = Book.objects.get(pk=pk)
        comment = request.POST['comment']

        Review.objects.create(book=book,user=request.user,comment=comment)
        return redirect('book_detail',pk=pk)

