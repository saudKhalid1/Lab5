from django.shortcuts import render

tax_rate = 15  # Tax rate in percentage

def home(request):
    return render(request, 'home.html')

def calculate_tax(request, price):
    total = price * (1 + tax_rate / 100)
    return render(request, 'calculate.html', {'price': price, 'total': total, 'tax_rate': tax_rate})

def show_taxrate(request):
    return render(request, 'taxrate.html', {'tax_rate': tax_rate})
