from django.shortcuts import render
from django.views import View
from .models import DigitalCookBook
class AddRecipe(View):
    def get(self,request):
        return render(request,'digitalcookbook/addrecipe.html/')

    def post(self,request):
        id=int(request.POST['id'])
        title=request.POST['title']
        ingredients=request.POST['ingredients']
        ingred_list=[item.strip() for item in ingredients.split(',')]
        instructions=request.POST['instructions'].split('\n')
        image=request.FILES['recipeimage']
        DigitalCookBook.objects.create(id=id,title=title,ingredients=ingred_list,instructions=instructions,image=image)
        return render(request,'digitalcookbook/addrecipe.html/')
class ViewRecipe(View):
    def get(self,request):
        data=DigitalCookBook.objects.all()
        return render(request,'digitalcookbook/viewrecipe.html/',{'data':data})
    

        

# Create your views here.
