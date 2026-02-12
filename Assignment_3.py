class Product:
    def __init__(self, product_id, name, unit_price, quantity):
        self.product_id = product_id
        self.name = name
        self.unit_price = unit_price
        self.quantity = quantity

class Customer:
    def __init__(self, customer_id, gender, name, loyalty_points, promotions, contact_no):
        self.customer_id = customer_id
        self.gender = gender
        self.name = name
        self.loyalty_points = loyalty_points
        self.promotions = promotions
        self.contact_no = contact_no
        self.payment_history = []  

class Invoice:
    def __init__(self, invoice_no, date, products, total_price):
        self.invoice_no = invoice_no
        self.date = date
        self.products = products  
        self.total_price = total_price

class POS_System:
    def __init__(self):
        self.products_list = {}
        self.customers_list = {}

    # Product Management
    def add_product(self, product):
        self.products_list[product.product_id] = product
        print(f"Product {product.name} added successfully.")

    # Customer Management
    def add_customer(self, customer):
        self.customers_list[customer.customer_id] = customer
        print(f"Customer {customer.name} added successfully.")

    # Invoice & Payment History Management
    def create_invoice(self, invoice_no, date, customer_id, product_ids):
        total = 0
        items = []
        
        for pid in product_ids:
            if pid in self.products_list:
                prod = self.products_list[pid]
                items.append(prod.name)
                total += prod.unit_price
        
        new_invoice = Invoice(invoice_no, date, items, total)
        
        
        if customer_id in self.customers_list:
            self.customers_list[customer_id].payment_history.append({
                'invoice_no': invoice_no,
                'amount': total,
                'date': date
            })
            
        print(f"Invoice {invoice_no} created. Total Amount: {total}")
        return new_invoice


pos = POS_System()


p1 = Product("P001", "Milk", 250, 10)
pos.add_product(p1)


c1 = Customer("C001", "Male", "Kamal", 100, "None", "0712345678")
pos.add_customer(c1)


pos.create_invoice("INV-1001", "2026-02-12", "C001", ["P001"])