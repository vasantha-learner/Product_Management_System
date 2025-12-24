class Product:
    def __init__(self,pid,name,price,rating):
        self.id = pid
        self.name = name
        self.price = price
        self.rating = rating
        
class User:
    def __init__(self):
        self.products = []
        
        
    def add_product(self):
        pid = int(input("Enter Product ID: "))
        for p in self.products:
            if p.id == pid:
                print("Product with this ID is already Exist!")
                return
            
        name = input("Enter Product Name: ")
        price = int(input("Enter Product Price: "))
        rating = float(input("Enter Product Rating: "))
        product = Product(pid,name,price,rating)
        self.products.append(product)
        print("Product Added Successfully!")
        
        
    def remove_product(self):
        if not self.products:
            print("No Products Available!")
            return
        
        pid = int(input("Enter Product ID: "))
        
        for p in self.products:
            if p.id == pid:
                self.products.remove(p)
                print("Product Removed Successfully!")
                return
        print("Product with this ID Doesn't Exist")
        
        
    def show_products(self):
        if not self.products:
            print("No Products Available!")
            return
        
        print("ID  |  NAME  |  PRICE  |  RATING")
        print('-'*30)
        for p in self.products:
            print(f"{p.id} | {p.name} | {p.price} | {p.rating}")
        
        
    def search_product(self):
        if not self.products:
            print("No Products Available!")
            return
        
        pid = int(input("Enter Product ID: "))
        for p in self.products:
            if p.id == pid:
                print("ID  |  NAME  |  PRICE  |  RATING")
                print('-'*30)
                print(f"{p.id} | {p.name} | {p.price} | {p.rating}")
                return
        print("Product with this ID Doesn't Exist")
        
    
    def sort_price(self):
        if not self.products:
            print("No Products Available!")
            return
        
        self.products.sort(key=lambda p: p.price,reverse=False)
        print("Products Price Sorted from Low to High!")
    
    
    def sort_rating(self):
        if not self.products:
            print("No Products Available!")
            return
        
        self.products.sort(key=lambda p: p.rating,reverse=True)
        print("Products Rating Sorted from High to Low!")
    
user = User()

print("<----------------- Product Management System ----------------->")
while True:
    print("\n1. ADD PRODUCT")
    print("2. REMOVE PRODUCT")
    print("3. SHOW PRODUCTS")
    print("4. SEARCH PRODUCT")
    print("5. SORT PRODUCT PRICE")
    print("6. SORT PRODUCT RATING")
    print("7. EXIT APPLICATION")
    
    choice = input("Enter Your Choice: ")
    
    if choice == '1':
        user.add_product()
    elif choice == '2':
        user.remove_product()
    elif choice == '3':
        user.show_products()
    elif choice == '4':
        user.search_product()
    elif choice == '5':
        user.sort_price()
    elif choice == '6':
        user.sort_rating()
    elif choice == '7':
        print("THANK YOU, VISIT AGAIN!")
        break
    else:
        print("Invalid Choice, Try again..!")