
# Create your views here.
from django.shortcuts import render, redirect
from .form import GuestEntryForm

def add_entry(request):
    if request.method == 'POST':
        # The user clicked Submit. The data is inside request.POST.
        form = GuestEntryForm(data=request.POST)
        
        if form.is_valid():
            form.save() # This writes the data to the database
            return redirect('thank_you') # Send them to a success page
            
    else:
        # The user just arrived (GET request). Give them an empty form.
        form = GuestEntryForm()

    # This runs if it's a GET, OR if it's a POST but the form was invalid.
    return render(request, 'guestbook/add_entry.html', {'form': form})


def thank_you(request):
    return render(request, 'guestbook/thank_you.html')