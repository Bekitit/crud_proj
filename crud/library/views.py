from django.shortcuts import render,redirect
from .models import Book,Borrow,Publisher,Category,Author

def home(request):
    return render(request, 'home.html')

def books(request):
    book = Book.objects.filter(visible = True)
    publisher = Publisher.objects.all()
    category = Category.objects.all()
    authors = Author.objects.all()
    
    if request.method == 'POST':
        name = request.POST.get('name')
        year = request.POST.get('year')
        copies = request.POST.get('copies')
        book_author = request.POST.get('author')
        book_catgegory = request.POST.get('category')
        book_publisher = request.POST.get('publisher')
        image = request.FILES.get('image')
        
        obj = Book()
        obj.name = name
        obj.year = year
        obj.copies = copies
        obj.author = Author.objects.get(name = book_author)
        obj.category = Category.objects.get(name = book_catgegory)
        obj.publisher = Publisher.objects.get(name = book_publisher)
        obj.image = image
        
        obj.save()
        return redirect('books_url')
        
    return render(request, 'book.html', {'book':book, 'publisher':publisher, 'category':category, 'author': authors})

def delete_book(request,id):
    book = Book.objects.get(id = id)
    book.visible = False
    book.save()
    return redirect('books_url')

def edit_book(request,id):
    book = Book.objects.get(id = id)
    if request.method == 'POST':
        name = request.POST.get('name')
        year = request.POST.get('year')
        copies = request.POST.get('copies')
        author_id = request.POST.get('author')
        category_id = request.POST.get('category')
        publisher_id = request.POST.get('publisher')
        image = request.FILES.get('image')
        
        obj = book
        
        obj.name = name
        obj.year = year
        obj.copies = copies
        obj.author = Author.objects.get(id = author_id)
        obj.category = Category.objects.get(id = category_id)
        obj.publisher = Publisher.objects.get(id = publisher_id) 
        obj.image = image if image != None else obj.image
        obj.save()       
        return redirect('books_url')
    categories = Category.objects.values('id','name')
    authors = Author.objects.values('id','name')
    publishers = Publisher.objects.values('id', 'name')
    return render(request,'edit_book.html',{'categories':categories,'authors':authors,'publishers':publishers,'book':book})

def borrow(request):
    borrows = Borrow.objects.filter(visible = True)
    books = Book.objects.all()
    
    if request.method == 'POST':
        book_id = request.POST.get('book')
        borrower_name = request.POST.get('borrower_name')
        return_date = request.POST.get('return_date')
        obj = Borrow()
        obj.book = Book.objects.get(id = book_id)
        obj.borrower_name = borrower_name
        obj.return_date = return_date
        
        obj.save()
        return redirect('borrow_url')
    return render(request, 'borrow.html', {'borrows':borrows, 'books':books})

def delete_borrow(request,id):
    borrows = Borrow.objects.get(id = id)
    borrows.visible = False
    borrows.save()
    return redirect('borrow_url')

def edit_borrow(request,id):
    borrows = Borrow.objects.get(id = id)
    book = Book.objects.all()
    
    if request.method == 'POST':
        book_id = request.POST.get('book')
        borrower_name = request.POST.get('borrower_name')
        return_date = request.POST.get('return_date')
        
        obj = borrows
        
        obj.book = Book.objects.get(id = book_id)
        obj.borrower_name = borrower_name
        obj.return_date = return_date
        
        obj.save()
        return redirect('borrow_url')
    return render(request,'edit_borrow.html',{'books':book,'borrower':borrows})

def authors(request):
    author = Author.objects.all()
    if request.method == "POST":
        name = request.POST.get('name')
        country = request.POST.get('country')
        
        obj = Author()
        
        obj.name = name
        obj.country = country
        obj.save()
        return redirect('authors_url')
        
    return render(request, 'author.html', {'authors':author})

def delete_authors(request,id):
    author = Author.objects.get(id = id)
    author.delete()
    return redirect('authors_url')

def edit_authors(request,id):
    author = Author.objects.get(id = id)
    if request.method == 'POST':
        name = request.POST.get('name')
        country = request.POST.get('country')
        
        obj = author
        
        obj.name = name
        obj.country = country
        
        obj.save()
        return redirect('authors_url')
    return render(request,'author.html',{'b':author})
    
def publishers(request):
    publisher = Publisher.objects.all()
    if request.method == "POST":
        name = request.POST.get('name')
        address = request.POST.get('address')
        
        obj = Publisher()
        
        obj.name = name
        obj.address = address
        obj.save()
        return redirect('publishers_url')
        
    return render(request, 'publisher.html', {'publishers':publisher})

def delete_publisher(request,id):
    publisher = Publisher.objects.get(id = id)
    publisher.delete()
    return redirect('publishers_url')

def edit_publisher(request,id):
    publisher = Publisher.objects.get(id = id)
    if request.method == 'POST':
        name = request.POST.get('name')
        address = request.POST.get('address')
        
        obj = publisher
        
        obj.name = name
        obj.address = address
        
        obj.save()
        return redirect('publishers_url')
    return render(request,'publisher.html',{'b':publisher})
    

def categories(request):
    category = Category.objects.all()
    if request.method == "POST":
        name = request.POST.get('name')
        
        obj = Category()
        
        obj.name = name
        obj.save()
        return redirect('categories_url')
        
    return render(request, 'category.html', {'categories':category})

def delete_category(request,id):
    category = Category.objects.get(id = id)
    category.delete()
    return redirect('categories_url')

def edit_category(request,id):
    category = Category.objects.get(id = id)
    if request.method == 'POST':
        name = request.POST.get('name')
        
        obj = category
        
        obj.name = name
        
        obj.save()
        return redirect('categories_url')
    return render(request,'category.html',{'b':category})
    
