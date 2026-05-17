from django.shortcuts import render, redirect
from minhaj_app.models import *

def ProductPage(request):
    if request.method == 'POST':

        name = request.POST.get('name')
        price = float(request.POST.get('price'))
        quantity = float(request.POST.get('quantity'))
        discount_percent = float(request.POST.get('discount_percent'))
        tax_percent = float(request.POST.get('tax_percent'))
        image = request.FILES.get('image')

        subtotal = price * quantity
        discount_amount = subtotal * (discount_percent / 100)
        tax_amount = (subtotal - discount_amount) * (tax_percent / 100)
        final_price = subtotal - discount_amount + tax_amount

        ProductModel.objects.create(
            name=name,
            price=price,
            quantity=quantity,
            discount_percent=discount_percent,
            tax_percent=tax_percent,
            subtotal=subtotal,
            final_price=final_price,
            image=image,
        )
    
    data = ProductModel.objects.all()
    context = {
        'key': data
    }
    return render(request, "product.html", context)



def ProductEdit(request, f_id):
    data = ProductModel.objects.get(id=f_id)
    
    if request.method == "POST":
        r_name = request.POST.get('name')
        r_price = float(request.POST.get('price'))
        r_quantity = float(request.POST.get('quantity'))
        r_discount_percent = float(request.POST.get('discount_percent'))
        r_tax_percent = float(request.POST.get('tax_percent'))
        r_image = request.FILES.get('image')

        subtotal = r_price * r_quantity
        discount_amount = subtotal * (r_discount_percent / 100)
        tax_amount = (subtotal - discount_amount) * (r_tax_percent / 100)
        final_price = subtotal - discount_amount + tax_amount

        
        data.name = r_name
        data.price = r_price
        data.quantity = r_quantity
        data.discount_percent = r_discount_percent
        data.tax_percent = r_tax_percent
        data.subtotal = subtotal
        data.final_price = final_price
        data.image = r_image
        data.save()
        return redirect('product')

    context = {
        'key': data
    }
    return render(request, 'productedit.html', context)



def ProductDelete(request, f_id):
    ProductModel.objects.get(id=f_id).delete()
    return redirect('product')


