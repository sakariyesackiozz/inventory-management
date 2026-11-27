from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Sum, Q, F

from .models import Category, Product, StockTransaction
from .forms import CategoryForm, ProductForm, StockTransactionForm


# Dashboard
def dashboard(request):
    products = Product.objects.all()

    total_units = products.aggregate(
        total=Sum("quantity")
    )["total"] or 0

    total_stock_value = products.aggregate(
        total=Sum(F("price") * F("quantity"))
    )["total"] or 0

    low_stock_count = products.filter(
        quantity__lte=F("low_stock_threshold")
    ).count()

    context = {
        "product_count": products.count(),
        "category_count": Category.objects.count(),
        "total_units": total_units,
        "total_stock_value": total_stock_value,
        "low_stock_count": low_stock_count,
        "recent_transactions": StockTransaction.objects.select_related(
            "product"
        ).order_by("-date")[:5],
    }

    return render(request, "inventory/dashboard.html", context)

# Category List and Search
def category_list(request):
    query = request.GET.get("q", "").strip()

    categories = Category.objects.all().order_by("name")

    if query:
        categories = categories.filter(
            name__icontains=query
        )

    context = {
        "categories": categories,
        "query": query,
        "category_count": Category.objects.count(),
    }

    return render(
        request,
        "inventory/category_list.html",
        context
    )


# Add Category
def category_create(request):
    form = CategoryForm(request.POST or None)

    if form.is_valid():
        form.save()
        messages.success(request, "Category added successfully!")
        return redirect("category_list")

    return render(request, "inventory/category_form.html", {
        "form": form
    })
# Edit Category
def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk)

    form = CategoryForm(request.POST or None, instance=category)

    if form.is_valid():
        form.save()
        messages.success(request, "Category updated successfully!")
        return redirect("category_list")

    return render(request, "inventory/category_form.html", {
        "form": form
    })


# Delete Category
def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)

    if request.method == "POST":
        if category.products.exists():
            messages.error(
                request,
                "Cannot delete category because it contains products."
            )
        else:
            category.delete()
            messages.success(request, "Category deleted successfully!")

        return redirect("category_list")

    return render(request, "inventory/category_confirm_delete.html", {
        "category": category
    })


# Product List, Search and Statistics
def product_list(request):
    query = request.GET.get("q", "").strip()

    all_products = Product.objects.select_related("category").all()

    products = all_products

    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(sku__icontains=query) |
            Q(category__name__icontains=query)
        )

    context = {
        "products": products,
        "query": query,
        "product_count": all_products.count(),
        "low_stock_count": Product.objects.filter(
            quantity__lte=F("low_stock_threshold")
        ).count(),
    }

    return render(
        request,
        "inventory/product_list.html",
        context
    )


# Add Product
def product_create(request):
    form = ProductForm(request.POST or None)

    if form.is_valid():
        form.save()
        messages.success(request, "Product added successfully!")
        return redirect("product_list")

    return render(request, "inventory/product_form.html", {
        "form": form
    })


# Edit Product
def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)

    form = ProductForm(request.POST or None, instance=product)

    if form.is_valid():
        form.save()
        messages.success(request, "Product updated successfully!")
        return redirect("product_list")

    return render(request, "inventory/product_form.html", {
        "form": form
    })


# Delete Product
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == "POST":
        product.delete()
        messages.success(request, "Product deleted successfully!")
        return redirect("product_list")

    return render(request, "inventory/product_confirm_delete.html", {
        "product": product
    })


# Low Stock Products
def low_stock(request):
    products = Product.objects.filter(
        quantity__lte=F("low_stock_threshold")
    ).select_related("category")

    return render(request, "inventory/low_stock.html", {
        "products": products
    })


# Transaction List
def transaction_list(request):
    transactions = StockTransaction.objects.select_related(
        "product"
    ).order_by("-date")

    return render(request, "inventory/transaction_list.html", {
        "transactions": transactions
    })


# Add Transaction
def transaction_create(request):
    form = StockTransactionForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        transaction = form.save(commit=False)
        product = transaction.product

        if transaction.transaction_type == StockTransaction.SALE:

            if transaction.quantity > product.quantity:
                form.add_error("quantity", "Not enough stock available.")

            else:
                product.quantity -= transaction.quantity
                product.save()
                transaction.save()

        elif transaction.transaction_type == StockTransaction.PURCHASE:
            product.quantity += transaction.quantity
            product.save()
            transaction.save()

        if not form.errors:
            messages.success(request, "Transaction saved successfully!")
            return redirect("transaction_list")

    return render(request, "inventory/transaction_form.html", {
        "form": form
    })