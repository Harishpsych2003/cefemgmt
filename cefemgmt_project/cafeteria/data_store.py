"""
In-memory data storage for cafeteria system - NO DATABASE
"""

# In-memory storage
menu_items = [
    {'id': 1, 'name': 'Burger', 'price': 150, 'category': 'Fast Food'},
    {'id': 2, 'name': 'Pizza', 'price': 250, 'category': 'Fast Food'},
    {'id': 3, 'name': 'Biryani', 'price': 120, 'category': 'Rice'},
    {'id': 4, 'name': 'Samosa', 'price': 30, 'category': 'Snacks'},
    {'id': 5, 'name': 'Tea', 'price': 20, 'category': 'Beverages'},
    {'id': 6, 'name': 'Coffee', 'price': 50, 'category': 'Beverages'},
]

orders = []
next_order_id = 1
next_item_id = 7


def get_all_menu_items():
    """Get all menu items"""
    return menu_items


def get_menu_item(item_id):
    """Get single menu item by ID"""
    for item in menu_items:
        if item['id'] == item_id:
            return item
    return None


def add_menu_item(name, price, category):
    """Add new menu item"""
    global next_item_id
    item = {
        'id': next_item_id,
        'name': name,
        'price': price,
        'category': category
    }
    menu_items.append(item)
    next_item_id += 1
    return item


def update_menu_item(item_id, name, price, category):
    """Update menu item"""
    item = get_menu_item(item_id)
    if item:
        item['name'] = name
        item['price'] = price
        item['category'] = category
        return item
    return None


def delete_menu_item(item_id):
    """Delete menu item"""
    global menu_items
    menu_items = [item for item in menu_items if item['id'] != item_id]
    return True


def search_menu_items(query):
    """Search menu items by name"""
    query = query.lower()
    return [item for item in menu_items if query in item['name'].lower()]


def get_all_orders():
    """Get all orders"""
    return orders


def get_order(order_id):
    """Get single order by ID"""
    for order in orders:
        if order['id'] == order_id:
            return order
    return None


def create_order(items_data):
    """Create new order
    items_data: list of {'item_id': x, 'quantity': y}
    """
    global next_order_id
    
    order_items = []
    total = 0
    
    for item_data in items_data:
        item = get_menu_item(item_data['item_id'])
        if item:
            quantity = item_data['quantity']
            subtotal = item['price'] * quantity
            order_items.append({
                'id': item['id'],
                'name': item['name'],
                'price': item['price'],
                'quantity': quantity,
                'subtotal': subtotal
            })
            total += subtotal
    
    order = {
        'id': next_order_id,
        'items': order_items,
        'total': total,
        'status': 'Completed'
    }
    
    orders.append(order)
    next_order_id += 1
    return order


def search_orders(query):
    """Search orders by ID"""
    query = query.lower()
    return [order for order in orders if str(order['id']).lower().__contains__(query)]


def get_dashboard_stats():
    """Get dashboard statistics"""
    return {
        'total_items': len(menu_items),
        'total_orders': len(orders),
        'total_revenue': sum(order['total'] for order in orders),
        'avg_order_value': sum(order['total'] for order in orders) / len(orders) if orders else 0
    }
