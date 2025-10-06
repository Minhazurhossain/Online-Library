from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView
from django.views.generic.edit import FormMixin
from django.urls import reverse_lazy, reverse
from django.shortcuts import redirect
from django.db.models import Q
from .models import Book, Category
from .forms import RegisterForm, BookForm, ReviewForm

class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('login')

class HomeView(ListView):
    model = Book
    template_name = 'home.html'
    context_object_name = 'books'
    paginate_by = 12

    def get_queryset(self):
        qs = Book.objects.select_related('category').all().order_by('title')
        q = self.request.GET.get('q')
        cat = self.request.GET.get('category')
        if q:
            qs = qs.filter(Q(title__icontains=q) | Q(author__icontains=q))
        if cat:
            qs = qs.filter(category__slug=cat)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['categories'] = Category.objects.all().order_by('name')
        ctx['selected_category'] = self.request.GET.get('category','')
        ctx['q'] = self.request.GET.get('q','')
        return ctx

class BookDetailView(FormMixin, DetailView):
    model = Book
    template_name = 'book_detail.html'
    context_object_name = 'book'
    form_class = ReviewForm

    def get_success_url(self):
        return reverse('book_detail', kwargs={'pk': self.object.pk})

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        if not request.user.is_authenticated:
            return redirect('login')
        form = self.get_form()
        if form.is_valid():
            review = form.save(commit=False)
            review.book = self.object
            review.user = request.user
            review.save()
            return redirect(self.get_success_url())
        return self.form_invalid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['reviews'] = self.object.reviews.select_related('user')
        ctx['avg'] = self.object.average_rating()
        return ctx

class BookCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Book
    form_class = BookForm
    template_name = 'book_form.html'
    success_url = reverse_lazy('home')

    def test_func(self):
        return self.request.user.is_staff
