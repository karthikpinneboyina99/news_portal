from django.shortcuts import render,redirect
from django.core.paginator import Paginator,PageNotAnInteger,EmptyPage
from django.contrib.auth.decorators import login_required
# Create your views here.

from .models import News_app,news_category,logo
from .forms import News_Form

def allnews(request):

    category = request.GET.get('category')
    if category == None:
        allnews = News_app.objects.filter(is_published=True).order_by('-created_at')

    else:
        allnews = News_app.objects.filter(category__name= category)

    page_num = request.GET.get("page")
    paginator = Paginator(allnews, 4)

    try:
        allnews = paginator.page(page_num)
    except PageNotAnInteger:
        allnews = paginator.page(1)

    except EmptyPage:
        allnews = paginator.page(paginator.num_pages)

    categories = news_category.objects.all()
    context = {

        'allnews' : allnews,
        'categories': categories,
    }

    return render(request,'shownews.html',context)

def newsdetail(request,pk):

    category = request.GET.get('category')
    if category == None:
        eachnews = News_app.objects.get(id=pk)  # each news = [id , name , price, description]
    else:
        eachnews = News_app.objects.filter(category__name= category)

    categories = news_category.objects.all()

    context = {
        'eachnews' : eachnews,
        'categories': categories,
    }


    return render(request,"newsDetails.html",context)

def addnews(request):
    form = News_Form()
    if request.method == 'POST':
        form = News_Form(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('allnews')

    context = {
        'form': form

    }
    return render(request,'addNews.html',context)

def updatenews(request,pk):

    news = News_app.objects.get(id=pk)

    form = News_Form(instance=news)

    if request.method == 'POST':
        form = News_Form(request.POST, request.FILES,instance=news)
        if form.is_valid():
            form.save()
            return redirect('allnews')

    context = {
        'form' : form
    }

    return render(request,'updatenews.html',context)

def deletenews(request,pk):
    news = News_app.objects.get(id=pk)
    news.delete()

    return redirect('allnews')

def searchbar(request):
    if request.method == 'GET': # get = get => TRUE
        query = request.GET.get('query')
        if query:
            search = News_app.objects.filter(name__icontains = query)
            return render(request,'searchbar.html',{'search':search})
        else:
            print("No information")
            return request(request,'searchbar.html',{})


# def logos(request):
#     logo = request.GET.get('image')
#     logo1= logo.objects.all()
#
#
#     context = {
#         'logo1': logo1
#
#     }
#
#     return render(request,'shownews.html',context)


def Tech(request):

    category = request.GET.get('category')
    if category == None:
        allnews = News_app.objects.filter(is_published=True).order_by('-created_at')

    else:
        allnews = News_app.objects.filter(category__name=category)

    page_num = request.GET.get("page")
    paginator = Paginator(allnews, 4)

    try:
        allnews = paginator.page(page_num)
    except PageNotAnInteger:
        allnews = paginator.page(1)

    except EmptyPage:
        allnews = paginator.page(paginator.num_pages)

    categories = news_category.objects.all()
    context = {

        'allnews': allnews,
        'categories': categories,
    }

    return render(request, 'Tech.html', context)


def Sports(request):

    category = request.GET.get('category')
    if category == None:
        allnews = News_app.objects.filter(is_published=True).order_by('-created_at')

    else:
        allnews = News_app.objects.filter(category__name=category)

    page_num = request.GET.get("page")
    paginator = Paginator(allnews, 4)

    try:
        allnews = paginator.page(page_num)
    except PageNotAnInteger:
        allnews = paginator.page(1)

    except EmptyPage:
        allnews = paginator.page(paginator.num_pages)

    categories = news_category.objects.all()
    context = {

        'allnews': allnews,
        'categories': categories,
    }

    return render(request, 'sports.html', context)

def entertainment(request):

    category = request.GET.get('category')
    if category == None:
        allnews = News_app.objects.filter(is_published=True).order_by('-created_at')

    else:
        allnews = News_app.objects.filter(category__name=category)

    page_num = request.GET.get("page")
    paginator = Paginator(allnews, 4)

    try:
        allnews = paginator.page(page_num)
    except PageNotAnInteger:
        allnews = paginator.page(1)

    except EmptyPage:
        allnews = paginator.page(paginator.num_pages)

    categories = news_category.objects.all()
    context = {

        'allnews': allnews,
        'categories': categories,
    }

    return render(request, 'Entertainment.html', context)


def health(request):

    category = request.GET.get('category')
    if category == None:
        allnews = News_app.objects.filter(is_published=True).order_by('-created_at')

    else:
        allnews = News_app.objects.filter(category__name=category)

    page_num = request.GET.get("page")
    paginator = Paginator(allnews, 4)

    try:
        allnews = paginator.page(page_num)
    except PageNotAnInteger:
        allnews = paginator.page(1)

    except EmptyPage:
        allnews = paginator.page(paginator.num_pages)

    categories = news_category.objects.all()
    context = {

        'allnews': allnews,
        'categories': categories,
    }

    return render(request, 'Health.html', context)

def Lifestyle(request):

    category = request.GET.get('category')
    if category == None:
        allnews = News_app.objects.filter(is_published=True).order_by('-created_at')

    else:
        allnews = News_app.objects.filter(category__name=category)

    page_num = request.GET.get("page")
    paginator = Paginator(allnews, 4)

    try:
        allnews = paginator.page(page_num)
    except PageNotAnInteger:
        allnews = paginator.page(1)

    except EmptyPage:
        allnews = paginator.page(paginator.num_pages)

    categories = news_category.objects.all()
    context = {

        'allnews': allnews,
        'categories': categories,
    }

    return render(request, 'Lifestyle.html', context)

def Business(request):

    category = request.GET.get('category')
    if category == None:
        allnews = News_app.objects.filter(is_published=True).order_by('-created_at')

    else:
        allnews = News_app.objects.filter(category__name=category)

    page_num = request.GET.get("page")
    paginator = Paginator(allnews, 4)

    try:
        allnews = paginator.page(page_num)
    except PageNotAnInteger:
        allnews = paginator.page(1)

    except EmptyPage:
        allnews = paginator.page(paginator.num_pages)

    categories = news_category.objects.all()
    context = {

        'allnews': allnews,
        'categories': categories,
    }

    return render(request, 'Buisness.html', context)


def Politics(request):

    category = request.GET.get('category')
    if category == None:
        allnews = News_app.objects.filter(is_published=True).order_by('-created_at')

    else:
        allnews = News_app.objects.filter(category__name=category)

    page_num = request.GET.get("page")
    paginator = Paginator(allnews, 4)

    try:
        allnews = paginator.page(page_num)
    except PageNotAnInteger:
        allnews = paginator.page(1)

    except EmptyPage:
        allnews = paginator.page(paginator.num_pages)

    categories = news_category.objects.all()
    context = {

        'allnews': allnews,
        'categories': categories,
    }

    return render(request, 'Politics.html', context)