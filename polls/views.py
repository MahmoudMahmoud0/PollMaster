from django.http import Http404, HttpResponse, HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse

from polls.models import Choice, Question
from django.db.models import F
from django.views import generic
from django.utils import timezone

# Create your views here.

def index(request):
    latest_question_list = Question.objects.order_by("-pub_date")[:5]
    # output = ", ".join([q for q in latest_question_list])
    # return HttpResponse(output)
    context = {
        "latest_question_list": latest_question_list
    }
    return render(request, "polls/poll_list.html", context)

class Index(generic.ListView):
    template_name = "polls/poll_list.html"
    context_object_name = "latest_question_list"
    queryset = Question.objects.filter(pub_date__lte=timezone.now()).order_by("-pub_date")[:5]

def detail(request, question_id):
    # try:
    #     question = Question.objects.get(pk=question_id)
    #     context = {
    #         "question": question
    #     }
    #     return render(request,"polls/poll_detail.html", context)
    # except Question.DoesNotExist:
    #     raise Http404("Question does not exist")

    question = get_object_or_404(Question, pk=question_id) # get_list_or_404, used for listview
    context = {
        "question": question,
    }
    return render(request, "polls/poll_detail.html", context)

class QuestionDetailView(generic.DetailView):
    template_name = "polls/poll_detail.html"
    context_object_name = "question"
    pk_url_kwarg = "question_id"
    queryset = Question.objects.all()
    

def results(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    context = {
        "question": question
    }
    return render(
        request,
        "polls/poll_result.html",
        context
    )

class QuestionChoiceResultView(generic.DetailView):
    model = Question
    template_name = "polls/poll_result.html"
    context_object_name = "question"
    pk_url_kwarg = "question_id"

def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choice = question.choices.get(pk=request.POST["choice"])
    except (KeyError, Choice.DoesNotExist):
        context = {
            "question": question,
            "error_message": "You did not select a choice"
        }
        return render(
            request,
            "polls/poll_detail.html",
            context
        )
    else:
        selected_choice.votes = F("votes") + 1
        selected_choice.save()
    return HttpResponseRedirect(reverse("polls:results", args=(question.id,)))

