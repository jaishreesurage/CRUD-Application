from django.shortcuts import render,redirect
from .models import *
# Create your views here.

def InsertPageView(request):
    return render(request,"app/insert.html")

def InsertData(request):
    fname = request.POST['fname']
    lname = request.POST['lname']
    email = request.POST['email']
    contact = request.POST['contact']


    newuswe = student.objects.create(firstname=fname,lastname=lname,email=email,contact=contact)

# after inset render on showpage view
    return redirect('showpage')


def ShowPage(request):
    return render(request,"app/show.html")

#show page view
def ShowPage(request):
    # select * from tablename
    # for fetching all the data of the table 
    all_data = student.objects.all()
    return render(request,"app/show.html",{'key1':all_data}) 

# edit page view 
def EditPage(request,pk):
    # fetching the data of particular id
    get_data = student.objects.get(id=pk)
    return render(request,"app/edit.html",{'key2':get_data})

#update data view 
def UpdateData(request,pk):
    udata = student.objects.get(id=pk)

    
    udata.Firstname = request.POST['fname']
    udata.Lastname = request.POST['lname']
    udata.Email = request.POST['email']
    udata.Contact = request.POST['contact']
    
    # query for update
    udata.save()

    # render to show page
    return redirect('showpage')

#delete dta view 
def DeleteData(request,pk):
    ddata = student.objects.get(id=pk)

    #query for delete
    ddata.delete()
    return redirect('showpage')

