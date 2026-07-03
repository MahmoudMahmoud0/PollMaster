from django.urls import path
from .views import (
    index, detail, results, vote,
    Index, QuestionDetailView, QuestionChoiceResultView
)

app_name = "polls"

urlpatterns = [
    # path('', index, name='index'),
    path('', Index.as_view(), name='index'),
    # path('<int:question_id>', detail, name='detail'),
    path('<int:question_id>', QuestionDetailView.as_view(), name='detail'),
    # path('<int:question_id>/results', results, name='results'),
    path('<int:question_id>/results', QuestionChoiceResultView.as_view(), name='results'),
    path('<int:question_id>/vote', vote, name='vote'),
]