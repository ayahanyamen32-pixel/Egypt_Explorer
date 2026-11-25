import json
import os
import re

# BY MARIAM AHMED

USERS_FILE = "users.json"
DEFAULT_ADMIN = {
    "admin@gmail.com": {
        "name": "System Admin",
        "phone": "01000000000",
        "email": "admin@gmail.com",
        "gender": "Male",
        "governorate": "Cairo",
        "age": 30,
        "national_id": "12345678901234",
        "password": "admin123",
        "role": "admin"
    }
}

class User:
    def __init__(self, user_dict):
        self.name = user_dict.get("name", "User")
        self.phone = user_dict.get("phone", "")
        self.email = user_dict.get("email", "")
        self.gender = user_dict.get("gender", "")
        self.governorate = user_dict.get("governorate", "Cairo")
        self.age = user_dict.get("age", 0)
        self.national_id = user_dict.get("national_id", "")
        self.password = user_dict.get("password", "")
        self.role = user_dict.get("role", "user")
        self.my_trip = []

def load_users():
    if not os.path.exists(USERS_FILE):
        save_users(DEFAULT_ADMIN)
        return DEFAULT_ADMIN
    try:
        with open(USERS_FILE, "r", encoding="utf-8") as f:
            users = json.load(f)
            if "admin@gmail.com" not in users:
                users["admin@gmail.com"] = DEFAULT_ADMIN["admin@gmail.com"]
                save_users(users)
            return users
    except (json.JSONDecodeError, Exception):
        save_users(DEFAULT_ADMIN)
        return DEFAULT_ADMIN

def save_users(users):
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, ensure_ascii=False, indent=4)

def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def register_user():
    print("\n--- User Registration ---")
    users = load_users()

    name = input("Enter your name: ").strip()
    if not name:
        print("Error: Name cannot be empty!")
        return None

    phone = input("Enter phone number (11 digits): ").strip()
    if not (phone.isdigit() and len(phone) == 11):
        print("Error: Invalid phone number! Must be 11 digits.")
        return None

    email = input("Enter email address: ").strip().lower()
    if not is_valid_email(email):
        print("Error: Invalid email format!")
        return None
    if email in users:
        print("Error: Email already registered!")
        return None

    gender = input("Enter gender (Male / Female): ").strip().title()
    if gender not in ["Male", "Female"]:
        print("Error: Please enter Male or Female.")
        return None

    governorate = input("Enter governorate (e.g., Cairo, Giza): ").strip().title()
    if not governorate:
        print("Error: Governorate cannot be empty!")
        return None

    age_str = input("Enter age: ").strip()
    if not (age_str.isdigit() and 10 <= int(age_str) <= 100):
        print("Error: Invalid age!")
        return None
    age = int(age_str)

    national_id = input("Enter National ID (14 digits): ").strip()
    if not (national_id.isdigit() and len(national_id) == 14):
        print("Error: National ID must be 14 digits.")
        return None

    password = input("Enter password (at least 6 characters): ")
    if len(password) < 6:
        print("Error: Password must be at least 6 characters.")
        return None

    confirm_password = input("Confirm password: ")
    if password != confirm_password:
        print("Error: Passwords do not match!")
        return None

    users[email] = {
        "name": name,
        "phone": phone,
        "email": email,
        "gender": gender,
        "governorate": governorate,
        "age": age,
        "national_id": national_id,
        "password": password,
        "role": "user"
    }

    save_users(users)
    print("\nAccount registered successfully! You can now log in.")
    return users[email]
def login_user():


    print("\n--- User Login ---")
    users = load_users()
    email = input("Enter email address: ").strip().lower()
    password = input("Enter password: ")
    if email in users and users[email]["password"] == password:
        user_obj = User(users[email])
        role_label = "Admin" if user_obj.role == "admin" else "User"
        print(f"\nLogin successful! Welcome, {user_obj.name} ({role_label}).")
        return user_obj
    else:
        print("\nError: Invalid email or password!")
        return None
    

# BY AYA AMIN

class Attraction:
    def __init__(self, att_id, name, category, governorate, price, rating, visit_time):
        self.id = att_id
        self.name = name
        self.category = category
        self.governorate = governorate
        self.price = float(price)
        self.rating = float(rating)
        self.visit_time = float(visit_time)

    def display_row(self, index):
        return (
            f"  {index:<3} | {self.name:<24} | {self.governorate:<12} | "
            f"{self.price:>6.2f} EGP | {self.rating:<4.1f}/5 | {self.visit_time:<4.1f}h"
        )

    def display_details(self, in_trip=False):
        if in_trip:
            status = "Added in My Trip"
        else:
            status = "Not in My Trip"
        print("\n" + "=" * 60)
        print(f"{'ATTRACTION DETAILS':^60}")
        print("=" * 60)
        print(f"  Name                 : {self.name}")
        print(f"  Category             : {self.category}")
        print(f"  Governorate          : {self.governorate}")
        print(f"  Ticket Price         : {self.price:.2f} EGP")
        print(f"  Rating               : {self.rating:.1f} / 5.0")
        print(f"  Estimated Visit Time : {self.visit_time:.1f} Hours")
        print(f"  Trip Status          : {status}")
        print("=" * 60)

categories = ["Museums", "Historical Sites", "Nature", "Adventure", "Cultural Attractions"]

attractions = [
    # Museums
    Attraction(1, "Egyptian Museum", "Museums", "Cairo", 200, 4.8, 3),
    Attraction(2, "Grand Egyptian Museum", "Museums", "Giza", 250, 4.9, 4),
    Attraction(3, "Nubian Museum", "Museums", "Aswan", 100, 4.5, 2),
    Attraction(4, "Bibliotheca Alexandrina", "Museums", "Alexandria", 70, 4.6, 2),

    # Historical Sites
    Attraction(5, "Pyramids of Giza", "Historical Sites", "Giza", 400, 4.9, 4),
    Attraction(6, "Karnak Temple", "Historical Sites", "Luxor", 150, 4.8, 3),
    Attraction(7, "Abu Simbel", "Historical Sites", "Aswan", 250, 4.9, 3),
    Attraction(8, "Salah El Din Citadel", "Historical Sites", "Cairo", 120, 4.5, 2),

    # Nature
    Attraction(9, "Ras Mohamed", "Nature", "South Sinai", 150, 4.7, 5),
    Attraction(10, "White Desert", "Nature", "New Valley", 200, 4.8, 6),
    Attraction(11, "Siwa Oasis", "Nature", "Matrouh", 100, 4.6, 8),

    # Adventure
    Attraction(12, "Mount Sinai", "Adventure", "South Sinai", 50, 4.7, 6),
    Attraction(13, "Blue Hole Diving", "Adventure", "South Sinai", 500, 4.8, 4),
    Attraction(14, "Sandboarding Fayoum", "Adventure", "Fayoum", 150, 4.4, 3),

    # Cultural Attractions
    Attraction(15, "Khan El Khalili", "Cultural Attractions", "Cairo", 0, 4.5, 2),
    Attraction(16, "El Moez Street", "Cultural Attractions", "Cairo", 0, 4.6, 2),
    Attraction(17, "Nubian Village", "Cultural Attractions", "Aswan", 80, 4.7, 3),
    Attraction(18, "Luxor Souq", "Cultural Attractions", "Luxor", 20, 4.2, 1),
]

ATTRACTIONS_FILE = "attractions.json"

def save_attractions(att_list):
    data = []
    for a in att_list:
        data.append({
            "id": a.id,
            "name": a.name,
            "category": a.category,
            "governorate": a.governorate,
            "price": a.price,
            "rating": a.rating,
            "visit_time": a.visit_time
        })
    with open(ATTRACTIONS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def load_attractions():
    if not os.path.exists(ATTRACTIONS_FILE):
        save_attractions(attractions)
        return attractions
    try:
        with open(ATTRACTIONS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            loaded_list = []
            for item in data:
                loaded_list.append(
                    Attraction(
                        item["id"],
                        item["name"],
                        item["category"],
                        item["governorate"],
                        item["price"],
                        item["rating"],
                        item["visit_time"]
                    )
                )
            return loaded_list
    except Exception:
        save_attractions(attractions)
        return attractions


attractions = load_attractions()

nav_stack = []

def go_to(page, info=None):
    nav_stack.append((page, info))

def go_back():
    if len(nav_stack) == 0:
        return None
    return nav_stack.pop()

def print_att(a):
    print(
        str(a.id) + ". " + a.name + " | " + a.governorate
        + " | " + str(a.price) + " EGP | rating " + str(a.rating)
        + " | " + str(a.visit_time) + " hrs"
    )

def show_categories_page():
    print()
    print("====== HOME - CATEGORIES ======")
    for i in range(len(categories)):
        print(str(i + 1) + ". " + categories[i])
    print("V. View My Trip & Final Summary")
    print("0. Logout")

def show_category_page(cat):

    print()
    print("====== " + cat + " ======")
    lst = [a for a in attractions if a.category == cat]
    for a in lst:
        print_att(a)
    return lst


# BY SHAHD KHEDR

def search_attraction_by_name(data_list, target_title):
    if not data_list:
        return None
    records = _quick_sort_names(data_list)
    start = 0
    end = len(records) - 1
    query = target_title.strip().lower()

    while start <= end:
        mid_idx = (start + end) // 2
        current_item = records[mid_idx]
        current_title = current_item.name.strip().lower()

        if current_title == query:
            return current_item
        elif current_title < query:
            start = mid_idx + 1
        else:
            end = mid_idx - 1
    return None

def _quick_sort_names(items):
    if len(items) <= 1:
        return items

    pivot = items[len(items) // 2].name.strip().lower()
    left_side = []
    middle_side = []
    right_side = []

    for element in items:
        val = element.name.strip().lower()
        if val < pivot:
            left_side.append(element)
        elif val == pivot:
            middle_side.append(element)
        else:
            right_side.append(element)

    return _quick_sort_names(left_side) + middle_side + _quick_sort_names(right_side)

def sort_by_ticket_price(data_list, is_ascending=True):
    if len(data_list) <= 1:
        return data_list
    middle = len(data_list) // 2
    left_part = sort_by_ticket_price(data_list[:middle], is_ascending)
    right_part = sort_by_ticket_price(data_list[middle:], is_ascending)

    return _merge_price_lists(left_part, right_part, is_ascending)

def _merge_price_lists(left, right, is_asc):
    merged = []
    idx_l = 0
    idx_r = 0

    while idx_l < len(left) and idx_r < len(right):
        price_l = left[idx_l].price
        price_r = right[idx_r].price

        if is_asc:
            should_pick_left = price_l <= price_r
        else:
            should_pick_left = price_l >= price_r

        if should_pick_left:
            merged.append(left[idx_l])
            idx_l += 1
        else:
            merged.append(right[idx_r])
            idx_r += 1

    while idx_l < len(left):
        merged.append(left[idx_l])
        idx_l += 1

    while idx_r < len(right):
        merged.append(right[idx_r])
        idx_r += 1

    return merged


# BY   MOHAMED HAANYY
def is_in_trip(user, attraction_name):
    target = attraction_name.strip().lower()
    for item in user.my_trip:
        if item.name.strip().lower() == target:
            return True
    return False

def add_to_trip(user, attraction):
    if is_in_trip(user, attraction.name):
        print(f"\n[Notice] '{attraction.name}' is already in your trip plan.")
        return False

    user.my_trip.append(attraction)
    print(f"\n[Success] '{attraction.name}' has been added to My Trip.")
    return True

def remove_from_trip(user, attraction_name):
    target = attraction_name.strip().lower()
    for i in range(len(user.my_trip)):
        if user.my_trip[i].name.strip().lower() == target:
            removed_item = user.my_trip.pop(i)
            print(f"\n[Success] '{removed_item.name}' was removed from My Trip.")
            return True

    print(f"\n[Error] '{attraction_name}' was not found in your trip plan.")
    return False

def calculate_tickets_recursive(trip_list, index=0):
    if index >= len(trip_list):
        return 0
    return trip_list[index].price + calculate_tickets_recursive(trip_list, index + 1)

def calculate_hours_recursive(trip_list, index=0):
    if index >= len(trip_list):
        return 0
    return trip_list[index].visit_time + calculate_hours_recursive(trip_list, index + 1)

GOVERNORATE_ZONES = {
    # Zone 1
    "Cairo": 1,
    "Giza": 1,
    "Qalyubia": 1,

    # Zone 2
    "Alexandria": 2,
    "Beheira": 2,
    "Gharbia": 2,
    "Monufia": 2,
    "Dakahlia": 2,
    "Sharqia": 2,
    "Damietta": 2,
    "Kafr El Sheikh": 2,
    "Port Said": 2,
    "Ismailia": 2,
    "Suez": 2,
    "Fayoum": 2,
    "Beni Suef": 2,

    # Zone 3
    "Minya": 3,
    "Assiut": 3,
    "Sohag": 3,
    "Matrouh": 3,
    "North Sinai": 3,
    "South Sinai": 3,
    "Red Sea": 3,
    "New Valley": 3,

    # Zone 4
    "Qena": 4,
    "Luxor": 4,
    "Aswan": 4
}

def get_single_transport_cost(user_gov, dest_gov):
    user_clean = user_gov.strip().title()
    dest_clean = dest_gov.strip().title()

    if user_clean == dest_clean:
        return 50

    user_zone = GOVERNORATE_ZONES.get(user_clean, 2)
    dest_zone = GOVERNORATE_ZONES.get(dest_clean, 3)

    zone_diff = abs(user_zone - dest_zone)
    if zone_diff == 0:
        return 100
    else:
        return 150 + (zone_diff * 150)

def calculate_transport_recursive(user_gov, trip_list, index=0):
    if index >= len(trip_list):
        return 0
    cost = get_single_transport_cost(user_gov, trip_list[index].governorate)
    return cost + calculate_transport_recursive(user_gov, trip_list, index + 1)

def final_summary(user):
    print("\n" + "=" * 80)
    print(f"{'FINAL TRIP SUMMARY & RECEIPT':^80}")
    print("=" * 80)

    if len(user.my_trip) == 0:
        print("  Your trip plan is empty. Add attractions first to calculate costs.")
        print("=" * 80)
        input("  Press Enter to go back...")
        return

    print(f"  Traveler Name        : {user.name}")
    print(f"  Starting Governorate : {user.governorate}")
    print(f"  Selected Attractions : {len(user.my_trip)}")
    print("-" * 80)
    print(
        f"  {'No.':<3} | {'Attraction Name':<24} | {'Governorate':<12} | "
        f"{'Ticket':<10} | {'Transport':<10} | {'Time':<5}"
    )
    print("-" * 80)

    for i in range(len(user.my_trip)):
        item = user.my_trip[i]
        trans_cost = get_single_transport_cost(user.governorate, item.governorate)
        print(
            f"  {i + 1:<3} | {item.name:<24} | {item.governorate:<12} | "
            f"{item.price:>6.2f} EGP | {trans_cost:>6.2f} EGP | {item.visit_time:<4.1f}h"
        )

    # Non-iterative calculations
    tickets_total = calculate_tickets_recursive(user.my_trip)
    transport_total = calculate_transport_recursive(user.governorate, user.my_trip)
    hours_total = calculate_hours_recursive(user.my_trip)

    # Bonus Feature : 50% Student Discount
    discount = 0.0
    if 10 <= user.age <= 22:
        discount = tickets_total * 0.50

    tickets_after_discount = tickets_total - discount
    total_cost = tickets_after_discount + transport_total

    print("-" * 80)
    print(f"  Total Estimated Visit Time      : {hours_total:.1f} Hours")
    print(f"  Total Tickets (Before Discount) : {tickets_total:.2f} EGP")
    if discount > 0:
        print(f"  Student Discount (50% - Age {user.age})  : -{discount:.2f} EGP")
        print(f"  Total Tickets (After Discount)  : {tickets_after_discount:.2f} EGP")
    print(f"  Total Transportation Cost       : {transport_total:.2f} EGP")
    print("=" * 80)
    print(f"  FINAL TOTAL TRIP COST           : {total_cost:.2f} EGP")
    print("=" * 80)
    input("\n  Press Enter to return...")

def view_my_trip(user):
    while True:
        print("\n" + "=" * 76)
        header_title = f"MY TRIP PLAN - USER: {user.name.upper()} (From: {user.governorate})"
        print(f"{header_title:^76}")
        print("=" * 76)

        if len(user.my_trip) == 0:
            print("  Your trip plan is currently empty.")
            print("-" * 76)
            input("  Press Enter to go back...")
            return

        print(
            f"  {'No.':<3} | {'Attraction Name':<24} | {'Governorate':<12} | "
            f"{'Ticket':<10} | {'Rating':<6} | {'Time':<5}"
        )
        print("-" * 76)

        for i in range(len(user.my_trip)):
            item = user.my_trip[i]
            print(item.display_row(i + 1))

        print("-" * 76)
        print("  Options:")
        print("    [1] View full details of a selected attraction")
        print("    [2] Remove an attraction from My Trip")
        print("    [3] Proceed to Final Trip Summary & Cost Calculation")
        print("    [0] Back to previous page")
        print("-" * 76)

        choice = input("  Enter your choice: ").strip()

        if choice == "1":
            idx_str = input("  Enter the attraction number to view details: ").strip()
            if idx_str.isdigit():
                idx = int(idx_str) - 1
                if 0 <= idx < len(user.my_trip):
                    user.my_trip[idx].display_details(True)
                    input("\n  Press Enter to return to My Trip...")
                else:
                    print("\n  [Error] Invalid attraction number.")
            else:
                print("\n  [Error] Please enter a valid number.")

        elif choice == "2":
            idx_str = input("  Enter the attraction number to remove: ").strip()
            if idx_str.isdigit():
                idx = int(idx_str) - 1
                if 0 <= idx < len(user.my_trip):
                    target_name = user.my_trip[idx].name
                    remove_from_trip(user, target_name)
                else:
                    print("\n  [Error] Invalid attraction number.")
            else:
                print("\n  [Error] Please enter a valid number.")

        elif choice == "3":
            final_summary(user)
        elif choice == "0":
            return
        else:
            print("\n  [Error] Invalid choice. Please select 0, 1, 2, or 3.")

def admin_add_attraction(attractions_list, categories_list):
    print("\n" + "=" * 65)
    print("ADMIN - ADD NEW ATTRACTION")
    print("=" * 65)

    name = input("Enter Attraction Name : ").strip()
    if name == "":
        print("\n[Error] Attraction name cannot be empty.")
        return

    for a in attractions_list:
        if a.name.strip().lower() == name.lower():
            print(f"\n[Error] '{name}' already exists in the system.")
            return

    print("\nSelect Category:")
    for i in range(len(categories_list)):
        print(f"  [{i + 1}] {categories_list[i]}")

    cat_choice = input("Enter category number : ").strip()
    if not cat_choice.isdigit() or not (1 <= int(cat_choice) <= len(categories_list)):
        print("\n[Error] Invalid category number.")
        return
    category = categories_list[int(cat_choice) - 1]

    governorate = input("Enter Governorate (e.g., Cairo, Giza, Luxor): ").strip().title()
    if governorate == "":
        print("\n[Error] Governorate cannot be empty.")
        return

    try:
        price = float(input("Enter Ticket Price (EGP): ").strip())
        if price < 0:
            print("\n[Error] Ticket price cannot be negative.")
            return

        rating = float(input("Enter Rating (from 1.0 to 5.0): ").strip())
        if rating < 1.0 or rating > 5.0:
            print("\n[Error] Rating must be between 1.0 and 5.0")
            return

        visit_time = float(input("Enter Estimated Visit Time (hours): ").strip())
        if visit_time <= 0:
            print("\n[Error] Visit time must be greater than 0.")
            return
    except ValueError:
        print("\n[Error] Invalid number entered. Operation cancelled.")
        return
    
    # Generate new ID automatically
    new_id = 1
    for a in attractions_list:
        if a.id >= new_id:
            new_id = a.id + 1

    new_att = Attraction(new_id, name, category, governorate, price, rating, visit_time)
    attractions_list.append(new_att)
    save_attractions(attractions_list)
    print(f"\n[Success] '{name}' (ID: {new_id}) added successfully to '{category}'.")

def print_admin_table(attractions_list):
    print("-" * 92)
    print(
        f"  {'ID':<3} | {'Attraction Name':<24} | {'Category':<20} | "
        f"{'Governorate':<12} | {'Ticket':<10} | {'Rating':<6} | {'Time':<5}"
    )
    print("-" * 92)
    for a in attractions_list:
        print(
            f"  {a.id:<3} | {a.name:<24} | {a.category:<20} | "
            f"{a.governorate:<12} | {a.price:>6.2f} EGP | {a.rating:<4.1f}/5 | {a.visit_time:<4.1f}h"
        )
    print("-" * 92)

def admin_update_attraction(attractions_list, categories_list):
    print("\n" + "=" * 92)
    print(f"{'ADMIN - UPDATE ATTRACTION INFORMATION / TICKET PRICE':^92}")
    print("=" * 92)

    if len(attractions_list) == 0:
        print("  No attractions available to update.")
        return

    print_admin_table(attractions_list)

    id_str = input("  Enter the Attraction ID you want to update: ").strip()
    if not id_str.isdigit():
        print("\n  [Error] Please enter a valid numeric ID.")
        return

    target_id = int(id_str)
    target_att = None
    for a in attractions_list:
        if a.id == target_id:
            target_att = a
            break

    if target_att is None:
        print(f"\n  [Error] No attraction found with ID {target_id}.")
        return

    print(f"\n  Selected Attraction : {target_att.name}")
    print("  What would you like to update ?")
    print("    [1] Update Ticket Price")
    print("    [2] Update Name")
    print("    [3] Update Governorate")
    print("    [4] Update Rating")
    print("    [5] Update Estimated Visit Time")
    print("    [6] Update Category")
    print("    [0] Cancel")

    choice = input("  Enter your choice : ").strip()

    if choice == "1":
        try:
            new_price = float(input("  Enter new Ticket Price (EGP): ").strip())
            if new_price < 0:
                print("\n  [Error] Price cannot be negative.")
                return
            target_att.price = new_price
            print(f"\n  [Success] Ticket price updated to {new_price:.2f} EGP.")
        except ValueError:
            print("\n  [Error] Invalid price entered.")

    elif choice == "2":
        new_name = input("  Enter new Attraction Name : ").strip()
        if new_name != "":
            target_att.name = new_name
            print(f"\n  [Success] Name updated to '{new_name}'.")
        else:
            print("\n  [Error] Name cannot be empty.")

    elif choice == "3":
        new_gov = input("  Enter new Governorate : ").strip().title()
        if new_gov != "":
            target_att.governorate = new_gov
            print(f"\n  [Success] Governorate updated to '{new_gov}'.")
        else:
            print("\n  [Error] Governorate cannot be empty.")

    elif choice == "4":
        try:
            new_rating = float(input("  Enter new Rating (1.0 to 5.0): ").strip())
            if 1.0 <= new_rating <= 5.0:
                target_att.rating = new_rating
                print(f"\n  [Success] Rating updated to {new_rating:.1f}.")
            else:
                print("\n  [Error] Rating must be between 1.0 and 5.0.")
        except ValueError:
            print("\n  [Error] Invalid rating entered.")

    elif choice == "5":
        try:
            new_time = float(input("  Enter new Visit Time (hours): ").strip())
            if new_time > 0:
                target_att.visit_time = new_time
                print(f"\n  [Success] Visit time updated to {new_time:.1f} hours.")
            else:
                print("\n  [Error] Visit time must be greater than 0.")
        except ValueError:
            print("\n  [Error] Invalid time entered.")

    elif choice == "6":
        for i in range(len(categories_list)):
            print(f"    [{i + 1}] {categories_list[i]}")
        cat_choice = input("  Select new category number: ").strip()
        if cat_choice.isdigit() and 1 <= int(cat_choice) <= len(categories_list):
            target_att.category = categories_list[int(cat_choice) - 1]
            print(f"\n  [Success] Category updated to '{target_att.category}'.")
        else:
            print("\n  [Error] Invalid category number.")

    elif choice == "0":
        print("\n  Update cancelled.")
    else:
        print("\n  [Error] Invalid choice.")

    save_attractions(attractions_list)

def admin_remove_attraction(attractions_list):
    print("\n" + "=" * 92)
    print(f"{'ADMIN - REMOVE ATTRACTION':^92}")
    print("=" * 92)

    if len(attractions_list) == 0:
        print("  No attractions available to remove.")
        return

    print_admin_table(attractions_list)

    id_str = input("  Enter the Attraction ID to remove (or 0 to cancel): ").strip()

    if id_str == "0":
        print("\n cancelled.")
        return

    if not id_str.isdigit():
        print("\n  [Error] Please enter a valid ID.")
        return

    target_id = int(id_str)
    for i in range(len(attractions_list)):
        if attractions_list[i].id == target_id:
            removed = attractions_list.pop(i)
            save_attractions(attractions_list)
            print(f"\n  [Success] '{removed.name}' (ID: {removed.id}) has been removed.")
            return

    print(f"\n  [Error] No attraction found with ID {target_id}.")

def admin_dashboard(attractions_list, categories_list):
    while True:
        print("\n" + "=" * 65)
        print(f"{'ADMIN DASHBOARD - EGYPT EXPLORER':^65}")
        print("=" * 65)
        print("  [1] View All Attractions")
        print("  [2] Add New Attraction")
        print("  [3] Update Attraction / Ticket Price")
        print("  [4] Remove Attraction")
        print("  [0] Logout")
        print("-" * 65)

        choice = input("  Enter your choice : ").strip()

        if choice == "1":
            print("\n" + "=" * 92)
            title = f"ALL ATTRACTIONS IN SYSTEM (Total : {len(attractions_list)})"
            print(f"{title:^92}")
            if len(attractions_list) == 0:
                print("-" * 92)
                print("  No attractions available.")
                print("-" * 92)
            else:
                print_admin_table(attractions_list)
            input("\n  Press Enter to continue...")

        elif choice == "2":
            admin_add_attraction(attractions_list, categories_list)

        elif choice == "3":
            admin_update_attraction(attractions_list, categories_list)

        elif choice == "4":
            admin_remove_attraction(attractions_list)

        elif choice == "0":
            print("\n  Logging out from Admin Dashboard...")
            return

        else:
            print("\n  [Error] Invalid choice. Please select 0, 1, 2, 3, or 4.")

# MAIN CONTROLLER
def run_user_session(current_user):
    nav_stack.clear()
    page = "categories"
    current_cat = ""
    current_list = []
    current_att = None

    while True:
        if page == "categories":
            show_categories_page()
            choice = input("Choose: ").strip()

            if choice == "0":
                print("Logging out...")
                break
            elif choice.upper() == "V":
                go_to("categories")
                page = "my_trip"
            elif choice.isdigit() and 1 <= int(choice) <= len(categories):
                current_cat = categories[int(choice) - 1]
                go_to("categories")
                current_list = show_category_page(current_cat)
                page = "category"
            else:
                print("Invalid choice!")

        elif page == "category":
            print("----------------------------------------")
            print("Enter ID number to view attraction details")
            print("A. Sort price ascending | D. Sort price descending")
            print("F. Find by name | B. Back | M. My trip")
            choice = input("Option: ").strip().lower()

            if choice == "b":
                prev = go_back()
                page = prev[0] if prev else "categories"
                if page == "category":
                    current_list = show_category_page(prev[1])
            elif choice == "m":
                go_to("category", current_cat)
                page = "my_trip"
            elif choice == "a":
                current_list = sort_by_ticket_price(current_list, is_ascending=True)
                for a in current_list:
                    print_att(a)
            elif choice == "d":
                current_list = sort_by_ticket_price(current_list, is_ascending=False)
                for a in current_list:
                    print_att(a)
            elif choice == "f":
                name = input("Enter attraction name: ").strip()
                cat_items = [a for a in attractions if a.category == current_cat]
                found = search_attraction_by_name(cat_items, name)
                if found:
                    print_att(found)
                else:
                    print("Not found.")
            elif choice.isdigit():
                att = None
                for a in current_list:
                    if a.id == int(choice):
                        att = a
                if att is None:
                    print("Invalid id!")
                else:
                    go_to("category", current_cat)
                    current_att = att
                    page = "details"
            else:
                print("Invalid option!")

        elif page == "details":
            current_att.display_details(is_in_trip(current_user, current_att.name))
            choice = input("A. Add to trip | R. Remove | B. Back : ").strip().lower()

            if choice == "b":
                prev = go_back()
                if prev and prev[0] == "category":
                    page = "category"
                    current_list = show_category_page(prev[1])
                else:
                    page = "categories"
            elif choice == "a":
                add_to_trip(current_user, current_att)
            elif choice == "r":
                remove_from_trip(current_user, current_att.name)
            else:
                print("Invalid option!")

        elif page == "my_trip":
            view_my_trip(current_user)
            prev = go_back()
            page = prev[0] if prev else "categories"
            if page == "category":
                current_list = show_category_page(prev[1])

def main():
    while True:
        print("\n==========================================")
        print(" Smart Tourism System - Egypt Explorer ")
        print("==========================================")
        print("1. Login")
        print("2. Register")
        print("3. Exit")
        choice = input("Select an option (1-3): ").strip()

        if choice == "1":
            current_user = login_user()
            if current_user:
                if current_user.role == "admin":
                    admin_dashboard(attractions, categories)
                else:
                    run_user_session(current_user)
        elif choice == "2":
            register_user()
        elif choice == "3":
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid selection! Please enter a number between 1 and 3.")

if __name__ == "__main__":
    main()
