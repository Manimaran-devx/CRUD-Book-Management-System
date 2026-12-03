from django.shortcuts import render, redirect, get_object_or_404
from .models import Book

# CREATE - Add a new book
def add_book(request):
    if request.method == 'POST':
        title = request.POST['title']
        author = request.POST['author']
        price = request.POST['price']

        Book.objects.create(
            title=title,
            author=author,
            price=price
        )

        return redirect('home')

    return render(request, 'add_book.html')


# READ - Display all books
def home(request):
    books = Book.objects.all()
    return render(request, 'home.html', {'books': books})


# UPDATE - Modify book price
def edit_book(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        book.price = request.POST['price']
        book.save()
        return redirect('home')

    return render(request, 'edit_book.html', {'book': book})


# DELETE - Remove a book
def delete_book(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        book.delete()

    return redirect('home')
