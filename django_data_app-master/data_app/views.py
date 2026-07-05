from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from .models import UserData
from .forms import UserDataForm
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.views.decorators.http import require_http_methods

# ... your other views ...

@require_http_methods(["POST"])
def custom_logout(request):
    """Simple logout view that accepts only POST"""
    logout(request)
    return redirect('home')  # Redirect to home after logout


def home(request):
    """
    Home page view - redirects to data list
    """
    return redirect('data_list')

def data_list(request):
    """
    View to display all data entries publicly.
    Anyone can view this page.
    """
    # Get all published data entries
    data_entries = UserData.objects.filter(is_published=True)
    
    # Pass data to template
    context = {
        'data_entries': data_entries,
        'title': 'Public Data Entries'
    }
    
    return render(request, 'data_app/data_list.html', context)

def data_detail(request, pk):
    """
    View to display a single data entry in detail.
    Anyone can view this page.
    """
    # Get the data entry or return 404 if not found
    data_entry = get_object_or_404(UserData, pk=pk, is_published=True)
    
    # Check if user is authenticated and is staff/admin
    can_edit = request.user.is_authenticated and (request.user.is_staff or request.user.is_superuser)
    
    # Pass data to template
    context = {
        'data_entry': data_entry,
        'can_edit': can_edit,
        'title': data_entry.title
    }
    
    return render(request, 'data_app/data_detail.html', context)

def create_data(request):
    """
    View to create a new data entry.
    Anyone can submit data (no login required).
    """
    if request.method == 'POST':
        # If form is submitted
        form = UserDataForm(request.POST)
        
        if form.is_valid():
            # Save the form data
            data_entry = form.save(commit=False)
            
            # If user is logged in, associate with their account
            if request.user.is_authenticated:
                data_entry.user = request.user
            
            # Save to database
            data_entry.save()
            
            # Show success message
            messages.success(request, 'Your data has been submitted successfully!')
            
            # Redirect to the list page
            return redirect('data_list')
    else:
        # If it's a GET request, show empty form
        form = UserDataForm()
    
    # Pass form to template
    context = {
        'form': form,
        'title': 'Submit New Data'
    }
    
    return render(request, 'data_app/data_form.html', context)

class DataUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    """
    View to update an existing data entry.
    Only accessible to staff/admin users.
    Uses Django's class-based views for simplicity.
    """
    model = UserData
    form_class = UserDataForm
    template_name = 'data_app/data_form.html'
    
    def form_valid(self, form):
        """
        If form is valid, save and show message
        """
        messages.success(self.request, 'Data has been updated successfully!')
        return super().form_valid(form)
    
    def test_func(self):
        """
        Check if user has permission to edit.
        Only staff or superusers can edit.
        """
        return self.request.user.is_staff or self.request.user.is_superuser
    
    def get_context_data(self, **kwargs):
        """
        Add extra context to template
        """
        context = super().get_context_data(**kwargs)
        context['title'] = 'Edit Data Entry'
        context['editing'] = True
        return context

class DataDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    """
    View to delete a data entry.
    Only accessible to staff/admin users.
    """
    model = UserData
    template_name = 'data_app/data_confirm_delete.html'
    success_url = reverse_lazy('data_list')
    
    def test_func(self):
        """
        Check if user has permission to delete.
        Only staff or superusers can delete.
        """
        return self.request.user.is_staff or self.request.user.is_superuser
    
    def delete(self, request, *args, **kwargs):
        """
        Override delete to show message
        """
        messages.success(request, 'Data has been deleted successfully!')
        return super().delete(request, *args, **kwargs)
    
    