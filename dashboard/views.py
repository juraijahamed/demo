from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Expense, Sale, SupplierPayment, Staff, SalaryPayment, Remark
from .serializers import (
    ExpenseSerializer, SaleSerializer, SupplierPaymentSerializer,
    StaffSerializer, SalaryPaymentSerializer, RemarkSerializer
)
import json


def dashboard(request):
    """Main dashboard view"""
    return render(request, 'dashboard/index.html')


# ViewSets for all models
class ExpenseViewSet(viewsets.ModelViewSet):
    queryset = Expense.objects.all()
    serializer_class = ExpenseSerializer


class SaleViewSet(viewsets.ModelViewSet):
    queryset = Sale.objects.all()
    serializer_class = SaleSerializer


class SupplierPaymentViewSet(viewsets.ModelViewSet):
    queryset = SupplierPayment.objects.all()
    serializer_class = SupplierPaymentSerializer


class StaffViewSet(viewsets.ModelViewSet):
    queryset = Staff.objects.all()
    serializer_class = StaffSerializer


class SalaryPaymentViewSet(viewsets.ModelViewSet):
    queryset = SalaryPayment.objects.all()
    serializer_class = SalaryPaymentSerializer


class RemarkViewSet(viewsets.ModelViewSet):
    queryset = Remark.objects.all()
    serializer_class = RemarkSerializer


# API endpoints for bulk operations
@api_view(['GET'])
def get_all_data(request):
    """Get all data for initial page load"""
    data = {
        'expenses': list(Expense.objects.values()),
        'sales': list(Sale.objects.values()),
        'supplierPayments': list(SupplierPayment.objects.values()),
        'staffMembers': list(Staff.objects.values()),
        'salaryPayments': list(SalaryPayment.objects.values()),
        'remarks': {}
    }
    
    # Convert remarks to dictionary format
    for remark in Remark.objects.all():
        key = f"{remark.item_type}_{remark.item_id}"
        data['remarks'][key] = remark.status
    
    return Response(data)


@api_view(['POST'])
def save_remark(request):
    """Save or update a remark"""
    item_id = request.data.get('id')
    item_type, item_id_num = item_id.split('_')
    status = request.data.get('status')
    
    remark, created = Remark.objects.update_or_create(
        item_type=item_type,
        item_id=int(item_id_num),
        defaults={'status': status}
    )
    
    return Response({'success': True, 'remark': RemarkSerializer(remark).data})


@api_view(['POST'])
def export_csv(request):
    """Export data as CSV"""
    import csv
    from django.http import HttpResponse
    from datetime import datetime
    
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="hawk-financial-data-{datetime.now().strftime("%Y-%m-%d")}.csv"'
    
    writer = csv.writer(response)
    
    # Header
    writer.writerow(['HAWK TRAVELMATE - Financial Data Export'])
    writer.writerow([f'Generated on: {datetime.now().strftime("%Y-%m-%d")}'])
    writer.writerow([])
    
    # Sales Data
    writer.writerow(['SALES DATA'])
    writer.writerow(['Date', 'Agency', 'Supplier', 'National', 'Passport', 'Service', 'Net Rate', 'Sales Rate', 'Profit', 'Comments'])
    for sale in Sale.objects.all():
        writer.writerow([
            sale.date, sale.agency, sale.supplier, sale.national,
            sale.passport_number, sale.service, sale.net_rate,
            sale.sales_rate, sale.profit, sale.comment or ''
        ])
    writer.writerow([])
    
    # Expenses Data
    writer.writerow(['EXPENSES DATA'])
    writer.writerow(['Date', 'Category', 'Description', 'Amount', 'Receipt'])
    for expense in Expense.objects.filter(expense_type='general'):
        writer.writerow([
            expense.date, expense.category, expense.description,
            expense.amount, expense.receipt or 'No Receipt'
        ])
    writer.writerow([])
    
    # Supplier Payments
    writer.writerow(['SUPPLIER PAYMENTS'])
    writer.writerow(['Date', 'Supplier', 'Amount', 'Receipt'])
    for payment in SupplierPayment.objects.all():
        writer.writerow([
            payment.date, payment.supplier_name, payment.amount,
            payment.receipt or 'No Receipt'
        ])
    writer.writerow([])
    
    # Salary Payments
    writer.writerow(['SALARY PAYMENTS'])
    writer.writerow(['Date', 'Staff Name', 'Paid For Month', 'Advance', 'Salary', 'Total'])
    for salary in SalaryPayment.objects.all():
        writer.writerow([
            salary.date, salary.staff_name, salary.salary_for_month,
            salary.advance_amount, salary.salary_amount, salary.total_amount
        ])
    writer.writerow([])
    
    # Staff Data
    writer.writerow(['STAFF DATA'])
    writer.writerow(['Name', 'Staff ID', 'Role', 'Salary', 'Phone', 'Email', 'Join Date'])
    for staff in Staff.objects.all():
        writer.writerow([
            staff.name, staff.staff_id, staff.role, staff.salary,
            staff.phone or '', staff.email or '', staff.join_date
        ])
    
    return response


@api_view(['POST'])
def clear_all_data(request):
    """Clear all data"""
    Expense.objects.all().delete()
    Sale.objects.all().delete()
    SupplierPayment.objects.all().delete()
    Staff.objects.all().delete()
    SalaryPayment.objects.all().delete()
    Remark.objects.all().delete()
    
    return Response({'success': True, 'message': 'All data cleared successfully'})