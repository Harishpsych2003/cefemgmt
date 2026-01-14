# Cafeteria Management System

A modern, minimalist Django-based cafeteria management system with no database requirement. All data is stored in-memory.

## Features

✅ **Admin Dashboard** - Real-time statistics and quick actions  
✅ **Menu Management** - Add, edit, delete menu items  
✅ **Order Management** - Create and manage orders  
✅ **Billing Screen** - View, print, and export bills  
✅ **Search & Filter** - Quick search for items and orders  

## System Requirements

- Python 3.8+
- Django 4.2.0

## Installation & Setup

### 1. Navigate to project directory

```bash
cd c:\Users\Harish\OneDrive\Desktop\cefemgmt\cefemgmt_project
```

### 2. Create virtual environment (optional but recommended)

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the development server

```bash
python manage.py runserver
```

The application will be available at: **http://localhost:8000**

## Project Structure

```
cefemgmt_project/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── cefemgmt_project/        # Project settings
│   ├── settings.py          # Django settings
│   ├── urls.py              # Main URL routing
│   ├── wsgi.py              # WSGI application
│   └── __init__.py
├── cafeteria/               # Main app
│   ├── views.py             # View functions and API endpoints
│   ├── urls.py              # App URL routing
│   ├── data_store.py        # In-memory data storage (NO DATABASE)
│   ├── apps.py
│   ├── __init__.py
│   ├── templates/           # HTML templates
│   │   ├── base.html        # Base template
│   │   ├── dashboard.html   # Dashboard page
│   │   ├── menu_management.html
│   │   ├── order_management.html
│   │   ├── billing.html
│   │   └── search.html
│   └── static/              # CSS and JS
│       ├── css/
│       │   └── style.css    # Modern minimalist styles
│       └── js/
│           └── main.js      # Frontend functionality
```

## Features Overview

### 📊 Dashboard
- View total menu items count
- View total orders count
- See total revenue
- Calculate average order value
- Quick navigation to other sections

### 🍽️ Menu Management
- Add new menu items with name, price, and category
- Edit existing items
- Delete items
- Real-time search by name or category
- Table view of all items

### 📋 Order Management
- Select items from menu and add to order
- Adjust quantities
- View running total
- Create orders
- View all orders in the system
- Quick links to view bills

### 💳 Billing
- View detailed bill for any order
- Print bills
- Export bills as HTML
- Professional bill layout with itemized details
- Total amount calculation

### 🔍 Search & Filter
- Search menu items by name
- Search orders by ID
- Switch between search types
- Real-time results display

## Data Storage

This system uses **in-memory storage** (NO DATABASE):
- All data is stored in Python lists and dictionaries
- Default sample data is included (6 menu items, 0 orders)
- Data persists during the application session
- Data will be reset when the server restarts

To add persistent storage later, modify `cafeteria/data_store.py` to use files or databases.

## Default Menu Items

1. Burger - ₹150 (Fast Food)
2. Pizza - ₹250 (Fast Food)
3. Biryani - ₹120 (Rice)
4. Samosa - ₹30 (Snacks)
5. Tea - ₹20 (Beverages)
6. Coffee - ₹50 (Beverages)

## API Endpoints

### Menu Items
- `GET /api/menu-items/` - Get all menu items
- `POST /api/menu-items/add/` - Add new item
- `POST /api/menu-items/<id>/update/` - Update item
- `DELETE /api/menu-items/<id>/delete/` - Delete item

### Orders
- `GET /api/orders/` - Get all orders
- `POST /api/orders/create/` - Create new order

### Dashboard
- `GET /api/stats/` - Get dashboard statistics

## Design Features

🎨 **Modern Minimalist UI**
- Clean, flat design
- Responsive layout
- Intuitive navigation
- Professional color scheme
- Smooth animations and transitions
- Mobile-friendly sidebar

⚡ **Performance**
- No database queries
- Fast in-memory operations
- Lightweight CSS and JavaScript
- Optimized API responses

🔧 **Easy to Extend**
- Modular code structure
- Clear separation of concerns
- RESTful API design
- Easy to add new features

## Keyboard Shortcuts

- **Enter** on search box - Perform search
- **Esc** on modal - Close modal

## Browser Support

- Chrome/Chromium (Latest)
- Firefox (Latest)
- Safari (Latest)
- Edge (Latest)

## License

Free to use and modify.

## Support

For issues or suggestions, check the code comments in:
- `cafeteria/data_store.py` - Data management
- `cafeteria/views.py` - Business logic
- `cafeteria/static/js/main.js` - Frontend interactions

---

**Happy Managing! ☕**
