from django.shortcuts import render, redirect
from django.http import HttpResponseRedirect, HttpResponse
import json
from .models import Mark
# Create your views here.
choices = ['A','B','C','D']



        
def index(response,pk):
    mark = Mark.objects.get(id=1)
    file = open("quiz_app/questions.json", 'r')
    questions = json.load(file)
    
    choices = ['A','B','C','D','E']
    
    
    if pk < len(questions) and pk >= 0: 
        question = questions[pk]
        text = f"Question ({pk+1}). {question["Question"]}"
        A = question["Choices"][0]
        B = question["Choices"][1]
        C = question["Choices"][2]
        D = question["Choices"][3]
        answer = response.GET.get("choice")
        print(answer)
        if response.GET.get("Submit"):
            try:
                if choices.index(answer) == question["Choices"].index(question["Answer"]):
                    mark.mark += 1
                    print(answer)
                    mark.save()
                    pk+=1
                    return HttpResponseRedirect(f"/index/{pk}")
                else:
                    pk+=1
                    return HttpResponseRedirect(f"/index/{pk}")
            except ValueError:
                pass
        else:
            pk= pk
    elif pk == len(questions):
        return HttpResponseRedirect("/score/")
    context = {
        "question":text, 
        "A":A,
        "B":B,
        "C":C,
        "D":D,
        "pk":pk,
        "mark":mark
    }
    return render(response, 'quiz_app/index.html', context=context)
def home(response):
    mark = Mark.objects.get(id=1)
    mark.mark = 0
    mark.save()
    return render(response, 'quiz_app/home.html',{})
def score(response):
    mark = Mark.objects.get(id=1)
    file = open("quiz_app/questions.json", 'r')
    questions = json.load(file)
    percent = mark.mark*100/len(questions)
    performance = ""
    if percent >= 90:
        performance = "Excellent!"
    elif percent >= 70:
        performance = "Very Good!"
    elif percent >= 50:
        performance = "Good!"
    elif percent >= 30:
        performance = "Fair!"
    else:
        performance = "Poor!"
    context = {
        "NUM":len(questions),
        "score":mark.mark,
        "performance":performance
    }
    return render(response, 'quiz_app/score.html',context=context)