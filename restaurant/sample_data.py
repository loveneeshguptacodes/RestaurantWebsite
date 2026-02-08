from restaurant.models import MenuItem, Reservation

def run():
    MenuItem.objects.all().delete()
    Reservation.objects.all().delete()

    MenuItem.objects.create(name="Margherita Pizza", description="Classic cheese pizza with tomato sauce", price=299, category="Main Course")
    MenuItem.objects.create(name="Veggie Burger", description="Fresh vegetables with cheese and fries", price=199, category="Main Course")
    MenuItem.objects.create(name="Chicken Biryani", description="Spicy rice with chicken and herbs", price=349, category="Main Course")
    MenuItem.objects.create(name="Chocolate Shake", description="Thick chocolate milkshake", price=149, category="Drinks")
    MenuItem.objects.create(name="Paneer Tikka", description="Grilled paneer cubes marinated in Indian spices", price=249, category="Starters")
    MenuItem.objects.create(name="Caesar Salad", description="Fresh lettuce, parmesan, and Caesar dressing", price=189, category="Starters")
    MenuItem.objects.create(name="Mango Smoothie", description="Fresh mango blended with yogurt", price=129, category="Drinks")
    MenuItem.objects.create(name="Pasta Alfredo", description="Creamy white sauce pasta with herbs", price=279, category="Main Course")
    MenuItem.objects.create(name="Grilled Sandwich", description="Toasted bread with cheese and veggies", price=149, category="Starters")
    MenuItem.objects.create(name="Brownie Sundae", description="Chocolate brownie topped with ice cream", price=199, category="Desserts")

    Reservation.objects.create(name="Rahul Sharma", email="rahul@example.com", phone="9876543210", date="2025-12-10", time="19:00", num_people=2)
    Reservation.objects.create(name="Priya Mehta", email="priya@example.com", phone="9123456789", date="2025-12-12", time="20:30", num_people=4)

    print("✅ Added 10 menu items with categories and 2 reservations!")
