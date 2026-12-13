import tkinter as tk

from tkinter import ttk, messagebox



from gui.dashboard import DashboardFrame

from models.product import Product

from services.product_service import ProductService

from services.sales_service import SalesService

from analytics.inventory_analytics import InventoryAnalytics

from analytics.sales_analytics import SalesAnalytics

from analytics.visualization import SalesVisualization



class InventoryApp:

    def __init__(self, root):

        self.root = root

        self.root.title("Inventory Management System")

        self.root.geometry("1100x700")

        self.root.minsize(850, 580)



        self.product_service = ProductService()

        self.sales_service = SalesService()



        self.setup_style()

        self.create_header()

        self.create_tabs()



        self.refresh_products()

        self.refresh_sales()

        self.visualization = SalesVisualization()

        self.visualization.show_best_selling_chart()

        self.visualization.show_sales_distribution_chart()

        self.visualization.show_revenue_trend_chart()










    # -------------------------

    # STYLING

    # -------------------------

    def setup_style(self):

        style = ttk.Style()



        try:

            style.theme_use("clam")

        except tk.TclError:

            pass



        style.configure(

            "Header.TLabel",

            font=("Segoe UI", 20, "bold"),

            foreground="#16324F"

        )



        style.configure(

            "Section.TLabel",

            font=("Segoe UI", 12, "bold")

        )



        style.configure(

            "Treeview",

            rowheight=28,

            font=("Segoe UI", 10)

        )



        style.configure(

            "Treeview.Heading",

            font=("Segoe UI", 10, "bold")

        )



        style.configure("TButton", padding=6)



    # -------------------------

    # HEADER

    # -------------------------

    def create_header(self):

        header = ttk.Frame(self.root, padding=(18, 12))

        header.pack(fill="x")



        ttk.Label(

            header,

            text="Inventory Management System",

            style="Header.TLabel"

        ).pack(side="left")



        ttk.Label(

            header,

            text="Products • Stock • Sales • Analytics",

            font=("Segoe UI", 10)

        ).pack(side="right")



        ttk.Separator(self.root).pack(fill="x")



    # -------------------------

    # TABS

    # -------------------------

    def create_tabs(self):

        self.tabs = ttk.Notebook(self.root)

        self.tabs.pack(

            fill="both",

            expand=True,

            padx=15,

            pady=12

        )



        self.product_tab = ttk.Frame(self.tabs, padding=12)

        self.sales_tab = ttk.Frame(self.tabs, padding=12)

        self.tabs.add(self.product_tab, text="  Products  ")

        self.tabs.add(self.sales_tab, text="  Sales  ")

        self.dashboard_tab = DashboardFrame(self.tabs)
        self.tabs.add(self.dashboard_tab, text="  Dashboard  ")

        self.status_var = tk.StringVar(value="Ready")



        ttk.Label(

            self.root,

            textvariable=self.status_var,

            anchor="w",

            padding=(12, 7)

        ).pack(fill="x", side="bottom")



        self.create_product_tab()

        self.create_sales_tab()



    # -------------------------

    # PRODUCT TAB

    # -------------------------

    def create_product_tab(self):

        self.product_tab.columnconfigure(1, weight=1)

        self.product_tab.rowconfigure(0, weight=1)



        form = ttk.LabelFrame(

            self.product_tab,

            text="Product Details",

            padding=12

        )

        form.grid(

            row=0,

            column=0,

            sticky="ns",

            padx=(0, 12)

        )



        fields = [

            ("Product ID", "id"),

            ("Product Name", "name"),

            ("Category", "category"),

            ("Price (₹)", "price"),

            ("Quantity", "quantity"),

            ("Reorder Level", "reorder")

        ]



        self.product_entries = {}



        for row, (label_text, key) in enumerate(fields):

            ttk.Label(

                form,

                text=label_text

            ).grid(

                row=row,

                column=0,

                sticky="w",

                pady=6

            )



            entry = ttk.Entry(form, width=25)

            entry.grid(

                row=row,

                column=1,

                sticky="ew",

                padx=(10, 0),

                pady=6

            )



            self.product_entries[key] = entry



        form.columnconfigure(1, weight=1)



        ttk.Label(

            form,

            text="Select a table row to load a product.",

            wraplength=240

        ).grid(

            row=len(fields),

            column=0,

            columnspan=2,

            sticky="w",

            pady=(8, 12)

        )



        button_frame = ttk.Frame(form)

        button_frame.grid(

            row=len(fields) + 1,

            column=0,

            columnspan=2,

            sticky="ew"

        )



        ttk.Button(

            button_frame,

            text="Add Product",

            command=self.add_product

        ).pack(fill="x", pady=4)



        ttk.Button(

            button_frame,

            text="Update Product",

            command=self.update_product

        ).pack(fill="x", pady=4)



        ttk.Button(

            button_frame,

            text="Delete Product",

            command=self.delete_product

        ).pack(fill="x", pady=4)



        ttk.Button(

            button_frame,

            text="Clear Form",

            command=self.clear_product_form

        ).pack(fill="x", pady=4)



        ttk.Button(

            button_frame,

            text="Inventory Analytics",

            command=self.show_inventory_analytics

        ).pack(fill="x", pady=4)

        ttk.Button(

           self.sales_tab,

           text="Best-Selling Chart",

           command=self.show_best_selling_chart

        ).grid(row=5, column=0, sticky="w", pady=5)



        ttk.Button(

           self.sales_tab,

           text="Sales Distribution Chart",

           command=self.show_sales_distribution_chart

        ).grid(row=6, column=0, sticky="w", pady=5)



        ttk.Button(

           self.sales_tab,

           text="Revenue Trend Chart",

           command=self.show_revenue_trend_chart

        ).grid(row=7, column=0, sticky="w", pady=5)









        # Inventory table

        table_frame = ttk.LabelFrame(

            self.product_tab,

            text="Inventory",

            padding=8

        )

        table_frame.grid(

            row=0,

            column=1,

            sticky="nsew"

        )



        table_frame.rowconfigure(0, weight=1)

        table_frame.columnconfigure(0, weight=1)



        columns = (

            "id", "name", "category",

            "price", "quantity", "reorder"

        )



        self.product_tree = ttk.Treeview(

            table_frame,

            columns=columns,

            show="headings",

            selectmode="browse"

        )



        headings = {

            "id": ("ID", 45),

            "name": ("Product Name", 140),

            "category": ("Category", 105),

            "price": ("Price (₹)", 85),

            "quantity": ("Stock", 65),

            "reorder": ("Reorder At", 85)

        }



        for column, (heading, width) in headings.items():

            self.product_tree.heading(column, text=heading)

            self.product_tree.column(

                column,

                width=width,

                minwidth=40,

                anchor="center"

            )



        product_scroll = ttk.Scrollbar(

            table_frame,

            orient="vertical",

            command=self.product_tree.yview

        )



        self.product_tree.configure(

            yscrollcommand=product_scroll.set

        )



        self.product_tree.grid(

            row=0,

            column=0,

            sticky="nsew"

        )



        product_scroll.grid(

            row=0,

            column=1,

            sticky="ns"

        )



        self.product_tree.bind(

            "<<TreeviewSelect>>",

            self.select_product
        )



        ttk.Button(

            table_frame,

            text="Refresh Products",

            command=self.refresh_products

        ).grid(

            row=1,

            column=0,

            sticky="w",

            pady=(10, 2)

        )



    # -------------------------

    # SALES TAB

    # -------------------------

    def create_sales_tab(self):

        self.sales_tab.columnconfigure(0, weight=1)

        self.sales_tab.rowconfigure(2, weight=1)



        # Record sale form

        sale_form = ttk.LabelFrame(

            self.sales_tab,

            text="Record a Sale",

            padding=12

        )

        sale_form.grid(

            row=0,

            column=0,

            sticky="ew",

            pady=(0, 12)

        )



        self.sale_product_id = tk.StringVar()

        self.sale_quantity = tk.StringVar()

        self.sale_price = tk.StringVar()



        ttk.Label(

            sale_form,

            text="Product ID"

        ).grid(row=0, column=0, padx=6, pady=5)



        ttk.Entry(

            sale_form,

            textvariable=self.sale_product_id,

            width=15

        ).grid(row=1, column=0, padx=6, pady=5)



        ttk.Label(

            sale_form,

            text="Quantity to Sell"

        ).grid(row=0, column=1, padx=6, pady=5)



        ttk.Entry(

            sale_form,

            textvariable=self.sale_quantity,

            width=15

        ).grid(row=1, column=1, padx=6, pady=5)



        ttk.Label(

            sale_form,

            text="Unit Price (₹)"

        ).grid(row=0, column=2, padx=6, pady=5)



        ttk.Entry(

            sale_form,

            textvariable=self.sale_price,

            width=15

        ).grid(row=1, column=2, padx=6, pady=5)



        ttk.Button(

            sale_form,

            text="Record Sale",

            command=self.record_sale

        ).grid(row=1, column=3, padx=12, pady=5)



        ttk.Button(

            sale_form,

            text="Clear",

            command=self.clear_sale_form

        ).grid(row=1, column=4, padx=5, pady=5)



        # Sales history heading

        ttk.Label(

            self.sales_tab,

            text="Sales History",

            style="Section.TLabel"

        ).grid(

            row=1,

            column=0,

            sticky="w",

            pady=(0, 8)

        )



        # Sales history table

        history_frame = ttk.Frame(self.sales_tab)

        history_frame.grid(

            row=2,

            column=0,

            sticky="nsew"

        )



        history_frame.rowconfigure(0, weight=1)

        history_frame.columnconfigure(0, weight=1)



        sale_columns = (

            "sale_id",

            "product_id",

            "quantity",

            "unit_price",

            "total"

        )



        self.sales_tree = ttk.Treeview(

            history_frame,

            columns=sale_columns,

            show="headings"

        )



        sale_headings = {

            "sale_id": ("Sale ID", 80),

            "product_id": ("Product ID", 100),

            "quantity": ("Quantity Sold", 120),

            "unit_price": ("Unit Price (₹)", 140),

            "total": ("Total Amount (₹)", 160)

        }



        for column, (heading, width) in sale_headings.items():

            self.sales_tree.heading(column, text=heading)

            self.sales_tree.column(

                column,

                width=width,

                anchor="center"

            )



        sales_scroll = ttk.Scrollbar(

            history_frame,

            orient="vertical",

            command=self.sales_tree.yview

        )



        self.sales_tree.configure(

            yscrollcommand=sales_scroll.set

        )



        self.sales_tree.grid(

            row=0,

            column=0,

            sticky="nsew"

        )



        sales_scroll.grid(

            row=0,

            column=1,

            sticky="ns"

        )



        # Restock controls

        bottom_frame = ttk.Frame(self.sales_tab)

        bottom_frame.grid(

            row=3,

            column=0,

            sticky="ew",

            pady=(10, 0)

        )



        bottom_frame.columnconfigure(0, weight=1)



        restock_frame = ttk.LabelFrame(

            bottom_frame,

            text="Restock Product",

            padding=8

        )

        restock_frame.grid(

            row=0,

            column=0,

            sticky="ew",

            padx=(0, 10)

        )



        self.restock_product_id = tk.StringVar()

        self.restock_quantity = tk.StringVar()



        ttk.Label(

            restock_frame,

            text="Product ID:"

        ).grid(row=0, column=0, padx=5, pady=5)



        ttk.Entry(

            restock_frame,

            textvariable=self.restock_product_id,

            width=10

        ).grid(row=0, column=1, padx=5, pady=5)



        ttk.Label(

            restock_frame,

            text="Quantity to Add:"

        ).grid(row=0, column=2, padx=5, pady=5)



        ttk.Entry(

            restock_frame,

            textvariable=self.restock_quantity,

            width=10

        ).grid(row=0, column=3, padx=5, pady=5)



        ttk.Button(

            restock_frame,

            text="Restock",

            command=self.restock_product

        ).grid(row=0, column=4, padx=8, pady=5)



        ttk.Button(

            bottom_frame,

            text="Refresh Sales History",

            command=self.refresh_sales

        ).grid(

            row=0,

            column=1,

            padx=5,

            pady=5,

            sticky="e"

        )



        # Sales Analytics button

        ttk.Button(

            self.sales_tab,

            text="Sales Analytics",

            command=self.show_sales_analytics

        ).grid(

            row=4,

            column=0,

            sticky="w",

            pady=(10, 5)

        )



    # -------------------------

    # PRODUCT OPERATIONS

    # -------------------------

    def get_product_values(self):

        name = self.product_entries["name"].get().strip()

        category = self.product_entries["category"].get().strip()



        if not name or not category:

            raise ValueError(

                "Product name and category are required."

            )



        price = float(self.product_entries["price"].get())

        quantity = int(self.product_entries["quantity"].get())

        reorder = int(self.product_entries["reorder"].get())



        Product.validate_product_data(

            price, quantity, reorder

        )



        return name, category, price, quantity, reorder



    def add_product(self):

        try:

            name, category, price, quantity, reorder = (

                self.get_product_values()

            )



            product = Product(

                name, category, price, quantity, reorder

            )



            product_id = self.product_service.add_product(product)



            self.refresh_products()

            self.clear_product_form()



            self.set_status(

                f"Product added successfully. ID: {product_id}"

            )



            messagebox.showinfo(

                "Success",

                f"Product added successfully!\nProduct ID: {product_id}"

            )



        except (ValueError, TypeError) as error:

            messagebox.showerror("Invalid Input", str(error))



        except Exception as error:

            messagebox.showerror("Error", str(error))



    def update_product(self):

        try:

            product_id = int(

                self.product_entries["id"].get()

            )



            price = float(

                self.product_entries["price"].get()

            )



            quantity = int(

                self.product_entries["quantity"].get()

            )



            reorder = int(

                self.product_entries["reorder"].get()

            )



            Product.validate_product_data(

                price, quantity, reorder

            )



            rows = self.product_service.update_product(

                product_id, price, quantity, reorder

            )



            if rows == 0:

                messagebox.showwarning(

                    "Not Found",

                    "No product exists with that ID."

                )

                return



            self.refresh_products()

            self.set_status(f"Product {product_id} updated.")



            messagebox.showinfo(

                "Success",

                "Price, quantity and reorder level updated."

            )



        except (ValueError, TypeError) as error:

            messagebox.showerror("Invalid Input", str(error))



        except Exception as error:

            messagebox.showerror("Error", str(error))



    def delete_product(self):

        try:

            product_id = int(

                self.product_entries["id"].get()

            )



            confirmed = messagebox.askyesno(

                "Confirm Delete",

                f"Delete product ID {product_id}?"

            )



            if not confirmed:

                return



            rows = self.product_service.delete_product(product_id)



            if rows == 0:

                messagebox.showwarning(

                    "Not Found",

                    "No product exists with that ID."

                )

                return



            self.refresh_products()

            self.clear_product_form()



            self.set_status(f"Product {product_id} deleted.")



            messagebox.showinfo(

                "Success",

                "Product deleted successfully."

            )



        except ValueError:

            messagebox.showerror(

                "Invalid Input",

                "Enter a valid Product ID."

            )



        except Exception as error:

            messagebox.showerror(

                "Could Not Delete",

                "The product could not be deleted.\n"

                "If it has sales records, preserve those records "

                "and avoid deleting the product.\n\n"

                f"Details: {error}"

            )



    def select_product(self, event=None):

        selected = self.product_tree.selection()



        if not selected:

            return



        values = self.product_tree.item(

            selected[0], "values"

        )



        keys = (

            "id", "name", "category",

            "price", "quantity", "reorder"

        )



        for key, value in zip(keys, values):

            entry = self.product_entries[key]

            entry.delete(0, tk.END)

            entry.insert(0, str(value))



        self.sale_product_id.set(str(values[0]))

        self.sale_price.set(str(values[3]))

        self.restock_product_id.set(str(values[0]))



    def refresh_products(self):

        try:

            for item in self.product_tree.get_children():

                self.product_tree.delete(item)



            products = self.product_service.get_all_products()



            for product in products:

                self.product_tree.insert(

                    "",

                    tk.END,

                    values=product

                )



            self.set_status(

                f"Loaded {len(products)} products."

            )



        except Exception as error:

            messagebox.showerror(

                "Database Error",

                f"Could not load products:\n{error}"

            )



    def clear_product_form(self):

        for entry in self.product_entries.values():

            entry.delete(0, tk.END)



        self.product_tree.selection_remove(

            self.product_tree.selection()

        )



    # -------------------------

    # RESTOCK OPERATION

    # -------------------------

    def restock_product(self):

        try:

            product_id = int(

                self.restock_product_id.get().strip()

            )



            quantity = int(

                self.restock_quantity.get().strip()

            )



            if quantity <= 0:

                raise ValueError(

                    "Restock quantity must be greater than zero."

                )



            self.product_service.restock_product(

                product_id, quantity

            )



            self.refresh_products()

            self.restock_quantity.set("")



            self.set_status(

                f"Product {product_id} restocked by {quantity} units."

            )



            messagebox.showinfo(

                "Restock Successful",

                f"Added {quantity} units to product ID {product_id}."

            )



        except (ValueError, TypeError) as error:

            messagebox.showerror("Restock Error", str(error))



        except Exception as error:

            messagebox.showerror(

                "Restock Error",

                f"Could not restock product:\n{error}"

            )



    # -------------------------

    # SALES OPERATIONS

    # -------------------------

    def record_sale(self):

        try:

            product_id = int(self.sale_product_id.get())

            quantity = int(self.sale_quantity.get())

            unit_price = float(self.sale_price.get())



            if quantity <= 0:

                raise ValueError(

                    "Sale quantity must be greater than zero."

                )



            if unit_price < 0:

                raise ValueError(

                    "Unit price cannot be negative."

                )



            total = quantity * unit_price



            sale_id = self.sales_service.add_sale(

                product_id, quantity, unit_price

            )



            self.refresh_products()

            self.refresh_sales()

            self.clear_sale_form()



            self.set_status(

                f"Sale recorded. Total: ₹{total:.2f}"

            )



            messagebox.showinfo(

                "Sale Successful",

                f"Sale ID: {sale_id}\n"

                f"Quantity sold: {quantity}\n"

                f"Total amount: ₹{total:.2f}"

            )



        except (ValueError, TypeError) as error:

            messagebox.showerror("Sale Error", str(error))



        except Exception as error:

            messagebox.showerror(

                "Sale Error",

                f"Could not record sale:\n{error}"

            )



    def refresh_sales(self):

        try:

            for item in self.sales_tree.get_children():

                self.sales_tree.delete(item)



            sales = self.sales_service.get_all_sales()



            for sale in sales:

                self.sales_tree.insert(

                    "",

                    tk.END,

                    values=(

                        sale[0],

                        sale[1],

                        sale[2],

                        f"{float(sale[3]):.2f}",

                        f"{float(sale[4]):.2f}"

                    )

                )



        except Exception as error:

            messagebox.showerror(

                "Database Error",

                f"Could not load sales history:\n{error}"

            )



    def clear_sale_form(self):

        self.sale_product_id.set("")

        self.sale_quantity.set("")

        self.sale_price.set("")



    # -------------------------

    # INVENTORY ANALYTICS

    # -------------------------

    def show_inventory_analytics(self):

        try:

            analytics = InventoryAnalytics()

            summary = analytics.get_inventory_summary()



            message = (

                f"Total Products: {summary['total_products']}\n"

                f"Total Stock: {summary['total_stock']}\n"

                f"Inventory Value: ₹{summary['inventory_value']:.2f}\n"

                f"Low-Stock Products: {summary['low_stock_count']}"

            )



            low_stock = analytics.get_low_stock_products()



            if low_stock:

                message += "\n\nProducts Needing Restock:\n"



                for product in low_stock:

                    message += (

                        f"ID: {product[0]} | {product[1]} | "

                        f"Stock: {product[2]} | "

                        f"Reorder Level: {product[3]}\n"

                    )

            else:

                message += "\n\nNo products need restocking."



            messagebox.showinfo(

                "Inventory Analytics",

                message

            )



        except Exception as error:

            messagebox.showerror(

                "Analytics Error",

                f"Could not load inventory analytics:\n{error}"

            )



    # -------------------------

    # SALES ANALYTICS

    # -------------------------

    def show_sales_analytics(self):

        try:

            analytics = SalesAnalytics()

            summary = analytics.get_sales_summary()

            products = analytics.get_best_selling_products()



            report = (

                "SALES ANALYTICS REPORT\n"

                "======================\n\n"

                f"Total Transactions: {summary['total_transactions']}\n"

                f"Total Revenue: ₹{summary['total_revenue']:.2f}\n"

                f"Total Quantity Sold: {summary['total_quantity_sold']}\n"

                f"Average Sale Amount: ₹{summary['average_sale_amount']:.2f}\n\n"

                "BEST-SELLING PRODUCTS\n"

                "---------------------\n"

            )



            if products:

                for product in products:

                    report += (

                        f"\n{product[1]}\n"

                        f"  Quantity Sold: {product[2]}\n"

                        f"  Revenue: ₹{product[3]:.2f}\n"

                    )

            else:

                report += "\nNo sales recorded yet."



            messagebox.showinfo(

                "Sales Analytics",

                report

            )



        except Exception as error:

            messagebox.showerror(

                "Analytics Error",

                f"Could not load sales analytics:\n{error}"

            )



    # -------------------------

    # STATUS BAR

    # -------------------------

    def set_status(self, message):

        self.status_var.set(message)





    # -------------------------

    # SALES VISUALIZATION

    # -------------------------

    def show_best_selling_chart(self):

        try:

            SalesVisualization().show_best_selling_chart()

        except Exception as error:

            messagebox.showerror("Chart Error", str(error))



    def show_sales_distribution_chart(self):

        try:

            SalesVisualization().show_sales_distribution_chart()

        except Exception as error:

            messagebox.showerror("Chart Error", str(error))



    def show_revenue_trend_chart(self):

        try:

            SalesVisualization().show_revenue_trend_chart()

        except Exception as error:

            messagebox.showerror("Chart Error", str(error))





def run_app():

    root = tk.Tk()

    InventoryApp(root)

    root.mainloop()





if __name__ == "__main__":

    run_app()
