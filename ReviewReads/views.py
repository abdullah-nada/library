from django.shortcuts import render ,redirect

# Create your views here.

from .models import Book

from .forms import Bookform

def show_all_Data(request):
    data=Book.objects.all()
    context={
        'var':data
    }
    return render(request,'books/showbooks.html',context)


def show_speific_book(request,pk):
    data=Book.objects.get(id=pk)
    context={
    'data':data
    }
    return render(request,'books/showonebook.html',context)



def AddBook(request):
    if request.method == "POST":
        form=Bookform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/books/')

    else:
        form=Bookform()

    return render(request,'books/booklist.html',{'form':form})


def EditBook(request,pk):
    data=Book.objects.get(id=pk)
    if request.method == "POST":
        form=Bookform(request.POST,instance=data)
        if form.is_valid():
            form.save()
            return redirect('/books/')

    else:
        form=Bookform(instance=data)

    return render(request,'books/editbooklist.html',{'form':form})


def delete_Book(request,pk):
    data=Book.objects.get(id=pk)
    data.delete()
    return redirect('/books/')







