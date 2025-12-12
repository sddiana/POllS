from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseRedirect
from .models import Question, Choice
from django.urls import reverse
from django.views import generic
from django.shortcuts import render, redirect 
from .forms import UserRegisterForm, AvatarUploadForm

class IndexView(generic.ListView):
    template_name = 'polls/index.html'
    context_object_name = 'latest_question_list'

    def get_queryset(self):
        return Question.objects.order_by('-pub_date')


class DetailView(generic.DetailView):
    model = Question
    template_name = 'polls/detail.html'


class ResultsView(generic.DetailView):
    model = Question
    template_name = 'polls/results.html'


def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST['choice'])
    except (KeyError, Choice.DoesNotExist):
        return render(request, 'polls/detail.html', {
            'question': question,
            'error_message': 'вы не сделали выбор'
        })
    else:
        selected_choice.votes += 1
        selected_choice.save()
        return HttpResponseRedirect(reverse('polls:results', args=(question.id,)))

def register(request): 
    if request.method == 'POST':
        #формы полей с данными пользователя
        user_form = UserRegisterForm(request.POST)
        avatar_form = AvatarUploadForm(request.POST, request.FILES)
        if user_form.is_valid() and avatar_form.is_valid():
           #создание и сохранение объекта в БД
           user = user_form.save()
           #создает но НЕ сохраняет объект профиль в БД(потому что пока у объекта нет связи с User)
           profile = avatar_form.save(commit=False)
           #связываем профиль с юзер
           profile.user = user # "Этот профиль принадлежит ЭТОМУ пользователю"
           profile.save()
           return redirect('polls:index')
    else:
        user_form = UserRegisterForm()
        avatar_form = AvatarUploadForm()

    return render(request, 'polls/register.html', {
        'user_form': user_form,
        'avatar_form': avatar_form
    })
