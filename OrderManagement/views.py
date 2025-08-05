
from django.shortcuts import render,redirect
from django.http import HttpResponse
from .forms import *
from .models import *
from django.contrib.auth.decorators import login_required

@login_required(login_url='/')
def CustomerAdd(request):
    context= {
        'customer_form': Customer_Form()
    }
    if request.method=="POST":
        Customer_form=Customer_Form(request.POST)
        if Customer_form.is_valid():
           Customer_form.save()
    return render(request,'customers_add.html',context)

@login_required(login_url='/')
def CustomerList(request):
    all_customer=Customer.objects.all()
    return render(request,'customers.html',{'all_customer':all_customer})

@login_required(login_url='/')
def CustomerDelete(request,id):
    selected_customer=Customer.objects.get(id=id)
    selected_customer.delete()
    return redirect('/orders/customers/')
    
@login_required(login_url='/')    
def CustomerUpdate(request,id):
    selected_customer=Customer.objects.get(id=id)
    context={
        "customer_form":Customer_Form(instance=selected_customer)
    }
    if request.method =='POST':
         Customer_form=Customer_Form(request.POST,instance=selected_customer)    
         if Customer_form.is_valid():
            Customer_form.save()
            return redirect('/orders/customers/')
    return render(request,'customers_add.html',context)

@login_required(login_url='/')
def OrdersAdd(request):
    context={
       'order_form': Orders_Form()
    }
    if request.method=='POST':
        selected_product=Product.objects.get(id=request.POST['product_reference'])
        amount=float(selected_product.price) * float(request.POST['quantity'])
        gst=float((amount * selected_product.gst)/100)
        bill_amount = amount + gst
        new_order= Orders(customer_reference_id=request.POST['customer_reference'],product_reference_id=request.POST['product_reference'],order_number=request.POST['order_number'],order_date=request.POST['order_date'],quantity=request.POST['quantity'],amount=amount,gst=gst,bill_amount=bill_amount)
        new_order.save()
        return redirect('/orders/orders/')
    return render(request,'orders_add.html',context)
    
@login_required(login_url='/')
def OrdersList(request):
    context={
        'all_orders':Orders.objects.all()
    }
    return render(request,'orders.html',context)

@login_required(login_url='/')
def OrderDelete(request,id):
    selected_order=Orders.objects.get(id=id)
    selected_order.delete()
    return redirect('/orders/orders/')

@login_required(login_url='/')
def OrderUpdate(request,id):
    selected_order=Orders.objects.get(id=id)
    context={
        "order_form":Orders_Form(instance=selected_order)
    }
    if request.method =='POST':
         selected_product=Product.objects.get(id=request.POST['product_reference'])
         amount=float(selected_product.price) * float(request.POST['quantity'])
         gst=float(amount * selected_product.gst)/100
         bill_amount = amount + gst
         order_filter=Orders.objects.filter(id=id)
         order_filter.update(customer_reference_id=request.POST['customer_reference'],product_reference_id=request.POST['product_reference'],order_number=request.POST['order_number'],order_date=request.POST['order_date'],quantity=request.POST['quantity'],amount=amount,gst=gst,bill_amount=bill_amount)
         return redirect('/orders/orders/')
    return render(request,'orders_add.html',context)