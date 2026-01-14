from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_http_methods
import json
from . import data_store


def dashboard(request):
    """Admin Dashboard - Main Screen"""
    stats = data_store.get_dashboard_stats()
    context = {
        'stats': stats
    }
    return render(request, 'dashboard.html', context)


def menu_management(request):
    """Menu Management Page"""
    items = data_store.get_all_menu_items()
    context = {
        'items': items
    }
    return render(request, 'menu_management.html', context)


def order_management(request):
    """Order Management Page"""
    orders = data_store.get_all_orders()
    items = data_store.get_all_menu_items()
    context = {
        'orders': orders,
        'menu_items': items
    }
    return render(request, 'order_management.html', context)


def billing(request, order_id=None):
    """Billing Screen"""
    order = None
    if order_id:
        order = data_store.get_order(int(order_id))
    
    context = {
        'order': order
    }
    return render(request, 'billing.html', context)


def search(request):
    """Search functionality"""
    query = request.GET.get('q', '').strip()
    search_type = request.GET.get('type', 'items')
    
    results = []
    
    if search_type == 'items':
        results = data_store.search_menu_items(query)
    elif search_type == 'orders':
        results = data_store.search_orders(query)
    
    context = {
        'results': results,
        'query': query,
        'search_type': search_type
    }
    return render(request, 'search.html', context)


# API Endpoints

@require_http_methods(["GET"])
def api_get_menu_items(request):
    """Get all menu items"""
    items = data_store.get_all_menu_items()
    return JsonResponse({'status': 'success', 'data': items})


@require_http_methods(["POST"])
def api_add_menu_item(request):
    """Add new menu item"""
    try:
        data = json.loads(request.body)
        item = data_store.add_menu_item(
            name=data['name'],
            price=float(data['price']),
            category=data.get('category', '')
        )
        return JsonResponse({'status': 'success', 'data': item})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@require_http_methods(["POST"])
def api_update_menu_item(request, item_id):
    """Update menu item"""
    try:
        data = json.loads(request.body)
        item = data_store.update_menu_item(
            item_id=int(item_id),
            name=data['name'],
            price=float(data['price']),
            category=data.get('category', '')
        )
        if item:
            return JsonResponse({'status': 'success', 'data': item})
        return JsonResponse({'status': 'error', 'message': 'Item not found'}, status=404)
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@require_http_methods(["DELETE"])
def api_delete_menu_item(request, item_id):
    """Delete menu item"""
    try:
        data_store.delete_menu_item(int(item_id))
        return JsonResponse({'status': 'success', 'message': 'Item deleted'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@require_http_methods(["GET"])
def api_get_orders(request):
    """Get all orders"""
    orders = data_store.get_all_orders()
    return JsonResponse({'status': 'success', 'data': orders})


@require_http_methods(["POST"])
def api_create_order(request):
    """Create new order"""
    try:
        data = json.loads(request.body)
        order = data_store.create_order(data.get('items', []))
        return JsonResponse({'status': 'success', 'data': order})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@require_http_methods(["GET"])
def api_get_stats(request):
    """Get dashboard stats"""
    stats = data_store.get_dashboard_stats()
    return JsonResponse({'status': 'success', 'data': stats})
