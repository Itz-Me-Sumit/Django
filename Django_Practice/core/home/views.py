from django.shortcuts import render
from django.http import HttpResponse

from rest_framework.decorators import api_view
from rest_framework.response import Response


# APIs
@api_view(["GET"])
def home_api(request):
    return Response({"message": "Hello , World!"})


# Create your views here.
def index(request):
    return render(request, "index.html")


def about(request):
    return HttpResponse("About Page !!")


def product_detail(request, product, color, price):
    print(f"Product : {product}")

    product_data = {
        "name": f"{product}",
        "color": f"{color}",
        "price": f"{price}",
    }

    return render(request, "products.html", context={"product": product_data})
