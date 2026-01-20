from django.shortcuts import render,get_object_or_404
from django.http import HttpResponse
from .models import Article
from .forms import SearchForm
from .forms import ArticleForm

def index(request):

    searchForm = SearchForm(request.GET)
    if searchForm.is_valid():
        keyword = searchForm.cleaned_data['keyword']
        articles = Article.objects.filter(content__contains=keyword).order_by('-id')
    else:
        searchForm = SearchForm()
        articles = Article.objects.all().order_by('-id')

    context = {'message': "Welcome my BBS",
                'articles': articles,
                'searchForm': searchForm,
                }
    return render(request, 'bbs/index.html', context)



def create(request):
    if request.method == 'POST':
        articleForm = ArticleForm(request.POST)

        if articleForm.is_valid():

            article = articleForm.save()

    context = {'message': str(article.id)+"をArticleに追加",
                'article': article,
                }

    return render(request, 'bbs/detail.html', context)

def new(request):

    articleForm = ArticleForm()

    context = {
        'message': 'new Article',
        'articleForm':articleForm,
    }
    return render(request, 'bbs/new.html', context)

def detail(request, id):

    article = get_object_or_404(Article, pk=id)
    context = {
        'message': 'ページID:'+ str(id),
        'article': article,
    }
    return render(request, 'bbs/detail.html', context)

def delete(request, id):
    article = get_object_or_404(Article, pk=id)
    article.delete()

    articles = Article.objects.all().order_by('-id')
    context = {
        "article": articles,
        "message": "削除" + str(id)
    }
    return render(request, "bbs/index.html", context)

def edit(request, id):

    article = get_object_or_404(Article, pk=id)
    articleForm = ArticleForm(instance=article)

    context = {
        'message': 'ページID:'+ str(id) +"を編集",

        'article': article,

        'articleForm': articleForm,
    }
    return render(request, 'bbs/edit.html', context)


def update(request, id):
    if request.method == 'POST':
        article = get_object_or_404(Article, pk=id)
        articleForm = ArticleForm(request.POST, instance=article)
        if articleForm.is_valid():
            article.save()

    context = {

        'message': 'ページID:'+ str(id) +"を更新",
        'article': article,

    }
    return render(request, 'bbs/detail.html', context)

