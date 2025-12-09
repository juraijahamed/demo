from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Router for ViewSets
router = DefaultRouter()
router.register(r'expenses', views.ExpenseViewSet, basename='expense')
router.register(r'sales', views.SaleViewSet, basename='sale')
router.register(r'supplier-payments', views.SupplierPaymentViewSet, basename='supplier-payment')
router.register(r'staff', views.StaffViewSet, basename='staff')
router.register(r'salary-payments', views.SalaryPaymentViewSet, basename='salary-payment')
router.register(r'remarks', views.RemarkViewSet, basename='remark')

urlpatterns = [
    # Main dashboard view
    path('', views.dashboard, name='dashboard'),
    
    # API endpoints
    path('api/', include(router.urls)),
    path('api/get-all-data/', views.get_all_data, name='get-all-data'),
    path('api/save-remark/', views.save_remark, name='save-remark'),
    path('api/export-csv/', views.export_csv, name='export-csv'),
    path('api/clear-all-data/', views.clear_all_data, name='clear-all-data'),
]