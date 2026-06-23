import tkinter as tk
from tkinter import ttk, messagebox
import Meal_Prep_BLL
from tkcalendar import DateEntry
from tkinter import filedialog
import csv

class MealPrepApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Meal Prep Service")
        self.root.geometry("900x600")

        self.login_frame = tk.Frame(root)
        self.main_frame = tk.Frame(root)
        self.login_frame.pack(fill="both", expand=True)

        tk.Label(self.login_frame, text="Meal Prep Service Login", font=("Arial", 16)).pack(pady=10)

        self.database = tk.StringVar()
        tk.Label(self.login_frame, text='Database').pack()
        tk.Entry(self.login_frame, textvariable=self.database).pack()

        self.username = tk.StringVar()
        tk.Label(self.login_frame, text='Username').pack()
        tk.Entry(self.login_frame, textvariable=self.username).pack()

        self.password = tk.StringVar()
        tk.Label(self.login_frame, text='Password').pack()
        tk.Entry(self.login_frame, textvariable=self.password, show="*").pack()

        tk.Button(self.login_frame, text="Login", command=self.login).pack(pady=10)

    def login(self):
        try:
            Meal_Prep_BLL.setCredentials(
                self.username.get(),
                self.password.get(),
                self.database.get()
            )
            self.show_main()
        except Exception as e:
            messagebox.showerror("Login Failed", str(e))

    def show_main(self):
        self.login_frame.pack_forget()
        self.main_frame.pack(fill="both", expand=True)

        tabControl = ttk.Notebook(self.main_frame)

        self.customer_tab = ttk.Frame(tabControl)
        self.meal_tab = ttk.Frame(tabControl)
        self.ingredient_tab = ttk.Frame(tabControl)
        self.nutrition_tab = ttk.Frame(tabControl)

        tabControl.add(self.customer_tab, text="Customers")
        tabControl.add(self.meal_tab, text="Meals")
        tabControl.add(self.ingredient_tab, text="Ingredients")
        tabControl.add(self.nutrition_tab, text="Nutrition")
        tabControl.pack(expand=1, fill="both")

        self.build_customer_tab()
        self.build_meal_tab()
        self.build_ingredient_tab()
        self.build_nutrition_tab()
        self.load_ingredients()

    def build_customer_tab(self):
        frame = ttk.LabelFrame(self.customer_tab, text="Add Customer")
        frame.pack(fill="x", padx=10, pady=10)

        ttk.Label(frame, text="Username").grid(row=0, column=0, padx=5, pady=5)
        self.username_entry = ttk.Entry(frame)
        self.username_entry.grid(row=0, column=1)

        ttk.Label(frame, text="Email").grid(row=1, column=0, padx=5, pady=5)
        self.email_entry = ttk.Entry(frame)
        self.email_entry.grid(row=1, column=1)

        ttk.Label(frame, text="Phone").grid(row=2, column=0, padx=5, pady=5)
        self.phone_entry = ttk.Entry(frame)
        self.phone_entry.grid(row=2, column=1)

        ttk.Label(frame, text="Gender").grid(row=3, column=0, padx=5, pady=5)
        self.gender_entry = ttk.Combobox(frame, values=["Male", "Female", "Other"], state="readonly")
        self.gender_entry.grid(row=3, column=1)

        add_btn = ttk.Button(frame, text="Add Customer", command=self.add_customer)
        add_btn.grid(row=4, column=0, columnspan=2, pady=10)

        ttk.Button(frame, text="Import Customers", command=self.import_customers).grid(row=5, column=0, columnspan=2, pady=5)

        self.customer_table = ttk.Treeview(
            self.customer_tab,
            columns=("Username", "Email", "Phone", "Gender"),
            show="headings"
        )
        for col in ("Username", "Email", "Phone", "Gender"):
            self.customer_table.heading(col, text=col)
        self.customer_table.pack(fill="both", expand=True, padx=10, pady=10)

        self.load_customers()

    def add_customer(self):
        name = self.username_entry.get()
        email = self.email_entry.get()
        phone = self.phone_entry.get()
        gender = self.gender_entry.get()

        if not name or not email:
            messagebox.showerror("Error", "Name and Email are required")
            return

        msg = Meal_Prep_BLL.addCustomer(name, email, phone, gender)
        messagebox.showinfo("Success", msg)
        self.load_customers()

    def import_customers(self):
        file_path = filedialog.askopenfilename(
            title="Select CSV File",
            filetypes=[("CSV Files", "*.csv")]
        )
        if not file_path:
            return

        try:
            with open(file_path, newline='', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                count = 0
                for row in reader:
                    name = row.get('Username')
                    email = row.get('Email')
                    phone = row.get('Phone', '')
                    gender = row.get('Gender', '')

                    if name and email:
                        Meal_Prep_BLL.addCustomer(name, email, phone, gender)
                        count += 1

            messagebox.showinfo("Import Successful", f"Imported {count} customers")
            self.load_customers()
            self.load_customer_dropdown()

        except Exception as e:
            messagebox.showerror("Error", f"Failed to import customers: {e}")

    def load_customers(self):
        for row in self.customer_table.get_children():
            self.customer_table.delete(row)
        for c in Meal_Prep_BLL.getCustomers():
            self.customer_table.insert("", "end", values=c[1:])

    def build_meal_tab(self):
        frame = ttk.LabelFrame(self.meal_tab, text="Add Meal")
        frame.pack(fill="x", padx=10, pady=10)

        ttk.Label(frame, text="Customer").grid(row=0, column=0, padx=5, pady=5)
        self.customer_choice = ttk.Combobox(frame, state="readonly")
        self.customer_choice.grid(row=0, column=1)

        ttk.Label(frame, text="Meal Name").grid(row=1, column=0, padx=5, pady=5)
        self.meal_name_entry = ttk.Entry(frame)
        self.meal_name_entry.grid(row=1, column=1)

        ttk.Label(frame, text="Order Date").grid(row=2, column=0, padx=5, pady=5)
        self.order_date_entry = DateEntry(frame, date_pattern="yyyy-mm-dd")
        self.order_date_entry.grid(row=2, column=1)

        ttk.Button(frame, text="Add Meal", command=self.add_meal).grid(row=3, column=0, columnspan=2, pady=5)

        update_frame = ttk.LabelFrame(self.meal_tab, text="Update Meal")
        update_frame.pack(fill="x", padx=5, pady=5)

        ttk.Label(update_frame, text="Meal ID:").grid(row=0, column=0, padx=5, pady=5)
        self.update_meal_id_entry = ttk.Entry(update_frame)
        self.update_meal_id_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(update_frame, text="New Meal Name:").grid(row=1, column=0, padx=5, pady=5)
        self.update_meal_name_entry = ttk.Entry(update_frame)
        self.update_meal_name_entry.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(update_frame, text="New Order Date:").grid(row=2, column=0, padx=5, pady=5)
        self.update_meal_date_entry = DateEntry(
            update_frame,
            width=12,
            background="darkblue",
            foreground="white",
            borderwidth=2,
            date_pattern="yyyy-mm-dd"
        )
        self.update_meal_date_entry.grid(row=2, column=1, padx=5, pady=5)

        update_button = ttk.Button(update_frame, text="Update Meal", command=self.update_meal)
        update_button.grid(row=3, column=0, columnspan=2, pady=10)

        self.customer_meals_table = ttk.Treeview(
            self.meal_tab,
            columns=("Meal ID", "Meal Name", "Order Date"),
            show="headings"
        )
        self.customer_meals_table.heading("Meal ID", text="Meal ID")
        self.customer_meals_table.heading("Meal Name", text="Meal Name")
        self.customer_meals_table.heading("Order Date", text="Order Date")
        self.customer_meals_table.bind("<<TreeviewSelect>>", self.enable_ingredient_form)
        self.customer_meals_table.pack(fill="both", expand=True, padx=10, pady=10)

        ttk.Button(frame, text="Delete Selected Meal", command=self.delete_meal).grid(row=8, column=0, columnspan=2, pady=5)

        self.load_customer_dropdown()
        self.customer_choice.bind("<<ComboboxSelected>>", lambda e: self.load_customer_meals())

        self.meal_table = ttk.Treeview(
            self.meal_tab,
            columns=("Meal Name", "Total Calories", "Protein", "Fat", "Carbs"),
            show="headings"
        )
        for col in ("Meal Name", "Total Calories", "Protein", "Fat", "Carbs"):
            self.meal_table.heading(col, text=col)
        self.meal_table.pack(fill="both", expand=True, padx=10, pady=10)

        self.load_meals()

    def enable_ingredient_form(self, event):
        if self.customer_meals_table.selection():
            self.ingredient_choice.config(state="readonly")
            self.quantity_entry.config(state="normal")
            self.add_ingredient_btn.config(state="normal")
        else:
            self.ingredient_choice.config(state="disabled")
            self.quantity_entry.config(state="disabled")
            self.add_ingredient_btn.config(state="disabled")

    def add_meal(self):
        selected = self.customer_choice.get()
        if not selected:
            messagebox.showerror("Error", "Please select a customer")
            return

        customer_id = self.customer_map[selected]
        meal_name = self.meal_name_entry.get()
        order_date = self.order_date_entry.get()

        if not meal_name:
            messagebox.showerror("Error", "Meal name is required")
            return

        msg = Meal_Prep_BLL.addMeal(customer_id, meal_name, order_date)
        messagebox.showinfo("Success", msg)

        self.load_customer_meals()
        self.load_meals()

    def update_meal(self):
        meal_id = self.update_meal_id_entry.get()
        new_name = self.update_meal_name_entry.get()
        new_date = self.update_meal_date_entry.get()

        if not meal_id or not new_name or not new_date:
            messagebox.showerror("Error", "All fields are required")
            return

        try:
            Meal_Prep_BLL.updateMeal(int(meal_id), new_name, new_date)
            messagebox.showinfo("Success", f"Meal ID {meal_id} updated successfully")
            self.load_customer_meals()
            self.load_meals()
        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    def delete_meal(self):
        selected = self.customer_meals_table.selection()
        if not selected:
            messagebox.showerror("Error", "Select a meal to delete")
            return

        meal_values = self.customer_meals_table.item(selected[0])["values"]
        meal_id = meal_values[0]
        meal_name = meal_values[1]

        confirm = messagebox.askyesno("Confirm Delete", f"Delete meal '{meal_name}'?")
        if confirm:
            try:
                Meal_Prep_BLL.deleteMeal(meal_id)
                messagebox.showinfo("Deleted", f"Meal '{meal_name}' deleted")
                self.load_customer_meals()
                self.load_meals()
            except Exception as e:
                messagebox.showerror("Error", str(e))

    def load_customer_dropdown(self):
        customers = Meal_Prep_BLL.getCustomers()
        self.customer_map = {f"{c[1]} (ID: {c[0]})": c[0] for c in customers}
        self.customer_choice['values'] = list(self.customer_map.keys())
        if customers:
            self.customer_choice.current(0)
            self.load_customer_meals()

    def load_customer_meals(self):
        selected = self.customer_choice.get()
        if not selected:
            return
        customer_id = self.customer_map[selected]

        meals = Meal_Prep_BLL.getCustomerMeals(customer_id)

        for row in self.customer_meals_table.get_children():
            self.customer_meals_table.delete(row)

        for m in meals:
            self.customer_meals_table.insert("", "end", values=m)

    def load_meals(self):
        for row in self.meal_table.get_children():
            self.meal_table.delete(row)

        try:
            meals = Meal_Prep_BLL.getMealNutritionSummary()
            for meal in meals:
                self.meal_table.insert("", "end", values=meal[1:])
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def build_ingredient_tab(self):
        frame = ttk.LabelFrame(self.ingredient_tab, text="Ingredients")
        frame.pack(fill="both", expand=True, padx=10, pady=10)

        table_frame = tk.Frame(frame)
        table_frame.pack(fill="both", expand=True)

        self.ingredient_table = ttk.Treeview(
            table_frame, columns=("ID", "Name", "Calories", "Protein", "Fat", "Carbs"),
            show="headings"
        )
        for col in ("ID", "Name", "Calories", "Protein", "Fat", "Carbs"):
            self.ingredient_table.heading(col, text=col)
        self.ingredient_table.pack(fill="both", expand=True)

        form_frame = tk.Frame(frame)
        form_frame.pack(fill="x", pady=10)

        ttk.Label(form_frame, text="Ingredient").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.ingredient_choice = ttk.Combobox(form_frame, state="readonly")
        self.ingredient_choice.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        ttk.Label(form_frame, text="Quantity (grams)").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.quantity_entry = ttk.Entry(form_frame)
        self.quantity_entry.grid(row=1, column=1, padx=5, pady=5, sticky="w")

        self.ingredient_choice.config(state="disabled")
        self.quantity_entry.config(state="disabled")

        self.add_ingredient_btn = ttk.Button(
            form_frame, text="Add Ingredient", command=self.add_meal_ingredient, state="disabled"
        )
        self.add_ingredient_btn.grid(row=2, column=0, columnspan=2, pady=5)


    def load_ingredients(self):
        for row in self.ingredient_table.get_children():
            self.ingredient_table.delete(row)
        ingredients = Meal_Prep_BLL.getIngredients()
        self.ingredient_map = {ing[1]: ing[0] for ing in ingredients}
        for ing in ingredients:
            self.ingredient_table.insert("", "end", values=ing)
        self.ingredient_choice['values'] = [ing[1] for ing in ingredients]
        if ingredients:
            self.ingredient_choice.current(0)

    def add_meal_ingredient(self):
        selected_meal = self.customer_meals_table.selection()
        if not selected_meal:
            messagebox.showerror("Error", "Select a meal first")
            return

        meal_values = self.customer_meals_table.item(selected_meal[0])["values"]
        meal_id = meal_values[0]
        meal_name = meal_values[1]

        ingredient_name = self.ingredient_choice.get()
        quantity = self.quantity_entry.get()
        if not ingredient_name or not quantity:
            messagebox.showerror("Error", "Ingredient and quantity required")
            return

        try:
            # Map ingredient name to ID if needed
            ingredient_id = self.ingredient_map[ingredient_name]
            Meal_Prep_BLL.addMealIngredient(meal_id, ingredient_id, float(quantity))
            messagebox.showinfo("Success", f"Added {ingredient_name} to {meal_name}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def build_nutrition_tab(self):
        frame = ttk.LabelFrame(self.nutrition_tab, text="Meal Nutrition Summary")
        frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.nutrition_table = ttk.Treeview(
            frame,
            columns=("MealID", "MealName", "Calories", "Protein", "Fat", "Carbs"),
            show="headings"
        )
        for col in ("MealID", "MealName", "Calories", "Protein", "Fat", "Carbs"):
            self.nutrition_table.heading(col, text=col)
        self.nutrition_table.pack(fill="both", expand=True)

        ttk.Button(frame, text="Refresh Nutrition", command=self.load_nutrition).pack(pady=5)
        ttk.Button(frame, text="View Customer Daily Intake", command=self.view_daily_intake).pack(pady=5)

        self.daily_intake_table = ttk.Treeview(
            frame,
            columns=("CustomerID", "Username", "Date", "Calories", "Protein", "Fat", "Carbs"),
            show="headings"
        )
        for col in ("CustomerID", "Username", "Date", "Calories", "Protein", "Fat", "Carbs"):
            self.daily_intake_table.heading(col, text=col)
        self.daily_intake_table.pack(fill="both", expand=True)

        self.load_nutrition()

    def load_nutrition(self):
        for row in self.nutrition_table.get_children():
            self.nutrition_table.delete(row)
        try:
            meals = Meal_Prep_BLL.getMealNutritionSummaryView()
            for meal in meals:
                self.nutrition_table.insert("", "end", values=meal)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def view_daily_intake(self):
        for row in self.daily_intake_table.get_children():
            self.daily_intake_table.delete(row)
        for c in Meal_Prep_BLL.getCustomerDailyIntakeView():
            self.daily_intake_table.insert("", "end", values=c)

if __name__ == "__main__":
    root = tk.Tk()
    app = MealPrepApp(root)
    root.mainloop()
