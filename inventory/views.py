from django.shortcuts import render,redirect
from django.http import HttpResponse
from .forms import *
from .models import *
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin

    
# def ProductsAdd(request):
#     context= {
#         'product_form':Product_Form()
#     }
#     if request.method=="POST":
#         Product_form=Product_Form(request.POST)
#         if Product_form.is_valid():
#             Product_form.save()
#             return redirect('/inventory/products/')
#     return render(request,'products_add.html',context)

# def AllProducts(request):
#     all_products=Product.objects.all()
#     return render(request,'products.html',{'all_products':all_products})

# def DeleteProducts(request,id):
#     selected_product=Product.objects.get(id=id)
#     selected_product.delete()
#     return redirect('/inventory/products/')
    
# def ProductUpdate(request,id):
#     selected_product=Product.objects.get(id=id)
#     context={
#         "product_form":Product_Form(instance=selected_product)
#     }
#     if request.method =='POST':
#          Product_form=Product_Form(request.POST,instance=selected_product)    
#          if Product_form.is_valid():
#             Product_form.save()
#             return redirect('/inventory/products/')
#     return render(request,'products_add.html',context)


class ProductsAddView(LoginRequiredMixin,View):
    login_url='/'
    def get(self,request):
         context= {
         'product_form':Product_Form()
         }
         return render(request,'products_add.html',context)

    def post(self,request):
         Product_form=Product_Form(request.POST,request.FILES)
         if Product_form.is_valid():
            Product_form.save()
            return redirect('/inventory/products/')
        
class ProductsListView(LoginRequiredMixin,View):
    login_url='/'
    def get(self,request):
        all_products=Product.objects.all()
        return render(request,'products.html',{'all_products':all_products})
    
class ProductDeleteView(LoginRequiredMixin,View):
    login_url='/'
    def get(self,request,id):
         selected_product=Product.objects.get(id=id)
         selected_product.delete()
         return redirect('/inventory/products/')
     
class ProductUpdateView(LoginRequiredMixin,View):
    login_url='/'
    def get(self,request,id):
         selected_product=Product.objects.get(id=id)
         context={
          "product_form":Product_Form(instance=selected_product)
         }
         return render(request,'products_add.html',context)
     
    def post(self,request,id):
         selected_product=Product.objects.get(id=id)
         Product_form=Product_Form(request.POST,instance=selected_product)    
         if Product_form.is_valid():
            Product_form.save()
            return redirect('/inventory/products/')
        
    
        
        