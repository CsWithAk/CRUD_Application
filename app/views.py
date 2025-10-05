from django.shortcuts import render,redirect
from .models import *

# Create your views here.

def InsertpageView(request):
    return render(request,"app/insert.html")


def InsertData(request): #data come from html to view
    firstname = request.POST['firstname']
    lastname = request.POST['lastname']
    email = request.POST['email']
    contact = request.POST['contact']
    
    #creating an object of model class
    #Inserting data into table
    newuser =student.objects.create(Firstname=firstname,Lastname=lastname,
                                    Email=email,Contact=contact)
    
    #after insert render on showpage view
    return redirect('showpage')

# Show page view
def ShowPage(request):
    #fetching data from table
    all_data = student.objects.all()
    #sending data to show.html
    return render(request,"app/show.html",{'all_data':all_data})

# Edit page view
def EditPage(request,pk):
    #fetching data from table for particular id to edit
    get_data=student.objects.get(id=pk)
    #sending data to edit.html
    return render(request,"app/edit.html",{'get_data':get_data})



# Update Data View
def UpdateData(request,pk):
    #fetching data from table for particular id to update
    get_data=student.objects.get(id=pk)
    
    #updating data into table
    get_data.Firstname = request.POST['firstname']
    get_data.Lastname = request.POST['lastname']
    get_data.Email = request.POST['email']
    get_data.Contact = request.POST['contact']
    
    #saving updated data into table Query object
    get_data.save()
    
    #after update render on showpage view
    return redirect('showpage')

# Delete data view
def DeleteData(request,pk):
    #fetching data from table for particular id to delete
    delete_data=student.objects.get(id=pk)
    
    #deleting data from table Query
    delete_data.delete()
    
    #after delete render on showpage view
    return redirect('showpage')