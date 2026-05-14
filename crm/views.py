from datetime import datetime

from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, TemplateView
from django.db.models import Sum, Count

from .models import Product, Sale, Seller, Buyer

class ProductListView(ListView):
    model = Product
    template_name = "crm/product_list.html"
    context_object_name = "products"


class ProductCreateView(LoginRequiredMixin, CreateView):
    model = Product
    fields = ['name', 'description', 'stock_quantity']
    template_name = "crm/form_template.html"
    success_url = reverse_lazy("product_list")


class ProductUpdateView(LoginRequiredMixin, UpdateView):
    model = Product
    fields = ['name', 'description', 'stock_quantity']
    template_name = "crm/form_template.html"
    success_url = reverse_lazy("product_list")


class ProductDeleteView(LoginRequiredMixin, DeleteView):
    model = Product
    template_name = "crm/confirm_delete.html"
    success_url = reverse_lazy("product_list")


class SellerListView(ListView):
    model = Seller
    template_name = "crm/seller_list.html"
    context_object_name = "sellers"


class SellerCreateView(LoginRequiredMixin, CreateView):
    model = Seller
    fields = ['first_name', 'last_name', 'phone', 'email', 'hire_date', 'position']
    template_name = "crm/form_template.html"
    success_url = reverse_lazy("seller_list")


class SellerUpdateView(LoginRequiredMixin, UpdateView):
    model = Seller
    fields = ['first_name', 'last_name', 'phone', 'email', 'hire_date', 'position']
    template_name = "crm/form_template.html"
    success_url = reverse_lazy("seller_list")


class SellerDeleteView(LoginRequiredMixin, DeleteView):
    model = Seller
    template_name = "crm/confirm_delete.html"
    success_url = reverse_lazy("seller_list")


class BuyerListView(ListView):
    model = Buyer
    template_name = "crm/buyer_list.html"
    context_object_name = "buyers"


class BuyerCreateView(LoginRequiredMixin, CreateView):
    model = Buyer
    fields = ['first_name', 'last_name', 'phone', 'email']
    template_name = "crm/form_template.html"
    success_url = reverse_lazy("buyer_list")


class BuyerUpdateView(LoginRequiredMixin, UpdateView):
    model = Buyer
    fields = ['first_name', 'last_name', 'phone', 'email']
    template_name = "crm/form_template.html"
    success_url = reverse_lazy("buyer_list")


class BuyerDeleteView(LoginRequiredMixin, DeleteView):
    model = Buyer
    template_name = "crm/confirm_delete.html"
    success_url = reverse_lazy("buyer_list")


class SaleListView(ListView):
    model = Sale
    template_name = "crm/sale_list.html"
    context_object_name = "sales"


class SaleCreateView(LoginRequiredMixin, CreateView):
    model = Sale
    fields = ['buyer', 'seller', 'product', 'amount']
    template_name = "crm/form_template.html"
    success_url = reverse_lazy("sale_list")


class SaleUpdateView(LoginRequiredMixin, UpdateView):
    model = Sale
    fields = ['buyer', 'seller', 'product', 'amount']
    template_name = "crm/form_template.html"
    success_url = reverse_lazy("sale_list")


class SaleDeleteView(LoginRequiredMixin, DeleteView):
    model = Sale
    template_name = "crm/confirm_delete.html"
    success_url = reverse_lazy("sale_list")


class ReportView(TemplateView):
    template_name = "crm/reports.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        request = self.request

        # Отримання параметрів фільтрації з URL
        seller_id = request.GET.get('seller_id')
        product_id = request.GET.get('product_id')
        target_date = request.GET.get('target_date')
        start_date = request.GET.get('start_date')
        end_date = request.GET.get('end_date')

        context['all_sellers'] = Seller.objects.all()
        context['all_products'] = Product.objects.all()

        if seller_id:
            context['buyers_by_seller'] = Buyer.objects.filter(purchases__seller_id=seller_id).distinct()

        if target_date:
            sales_qs = Sale.objects.filter(sale_date__date=target_date)
            context['sales_on_date'] = sales_qs
            context['total_sales_on_date'] = sales_qs.aggregate(Sum('amount'))['amount__sum'] or 0

        if product_id:
            context['sellers_by_product'] = Seller.objects.filter(sales__product_id=product_id).distinct()
            context['buyers_by_product'] = Buyer.objects.filter(purchases__product_id=product_id).distinct()

        context['top_product'] = Product.objects.annotate(
            sales_count=Count('sales')).order_by('-sales_count').first()

        context['best_seller'] = Seller.objects.annotate(
            total_earned=Sum('sales__amount')).order_by('-total_earned').first()

        context['best_buyer'] = Buyer.objects.annotate(
            total_spent=Sum('purchases__amount')).order_by('-total_spent').first()

        if start_date and end_date:
            context['top_product_range'] = Product.objects.filter(
                sales__sale_date__date__range=[start_date, end_date]
            ).annotate(sales_count=Count('sales')).order_by('-sales_count').first()

            context['best_seller_range'] = Seller.objects.filter(
                sales__sale_date__date__range=[start_date, end_date]
            ).annotate(total_earned=Sum('sales__amount')).order_by('-total_earned').first()

            context['best_buyer_range'] = Buyer.objects.filter(
                purchases__sale_date__date__range=[start_date, end_date]
            ).annotate(total_spent=Sum('purchases__amount')).order_by('-total_spent').first()

        return context