from django.contrib import admin
from .models import Question, Choice
# Register your models here.

# class ChoiceInline(admin.StackedInline):
class ChoiceInline(admin.TabularInline):
    '''
    This tells Django: 
    “Choice objects are edited on the Question admin page. 
    By default, provide enough fields for 3 choices.”
    '''
    model = Choice
    extra = 3


class QuestionAdmin(admin.ModelAdmin):
    # fields = ["pub_date", "question_text"]

    fieldsets = [ #  split the form up into fieldsets
        (None, {"fields": ["question_text"]}),
        ("Date Information", {"fields": ["pub_date"], "classes": ["collapse"]}),
    ]

    inlines = [ChoiceInline] # this is a  continuation of ChoiceInline purpose

    list_display = ["question_text", "pub_date", "was_published_recently"] # the list of questions content

    list_filter = ["pub_date"] # adds the filter sidebar based on the field we specify

    search_fields = ["question_text"] # adds the search bar that will look through the field we specify
    # more things are available...

    
# admin.site.register(Question)
admin.site.register(Question, QuestionAdmin)  # a way to reorder fields of that model
# admin.site.register(Choice)

# admin.py
from django.contrib import admin

admin.site.site_header = "PollMaster Administration"
admin.site.site_title = "PollMaster Admin"
admin.site.index_title = "Welcome to PollMaster"