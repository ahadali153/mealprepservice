import mysql.connector

config = {}

class Credentials:
    def __init__(self, user=None, password=None, database=None):
        self.user = user
        self.password = password
        self.database = database
        self.config = {
            "user": self.user,
            "password": self.password,
            "database": self.database,
        }

    def setCredentials(self, user, password, database):
        self.user = user
        self.password = password
        self.database = database
        self.config = {
            "user": self.user,
            "password": self.password,
            "database": self.database,
        }

    def getCredentials(self):
        return self.config


class DBConnection:
    def __init__(self, user="root", password="password", database="mealprepservice"):
        self.user = user
        self.password = password
        self.database = database
        self.credentials = Credentials()
        self.db = None
        self.cursor = None

    def connect(self):
        self.db = mysql.connector.connect(
            user=self.user, password=self.password, database=self.database
        )
        self.cursor = self.db.cursor()

    def commit(self):
        self.db.commit()
        print("Changes committed.")

class CustomerDAL:
    def add_customer(username, email, phone, gender):
        cnx = DBConnection(**config)
        cnx.connect()
        cursor = cnx.cursor
        cursor.callproc("AddCustomer", [username, email, phone, gender])
        cnx.commit()
        return f"Customer {username} added."

    def get_customers():
        cnx = DBConnection(**config)
        cnx.connect()
        cursor = cnx.cursor
        cursor.execute("SELECT * FROM All_Customers")
        result = cursor.fetchall()
        cursor.close()
        return result

    def get_customer_meals(customer_id):
        cnx = DBConnection(**config)
        cnx.connect()
        cursor = cnx.cursor
        cursor.callproc("GetCustomerMeals", [customer_id])
        for result in cursor.stored_results():
            return result.fetchall()
        cursor.close()

    def get_customer_daily_intake():
        cnx = DBConnection(**config)
        cnx.connect()
        cursor = cnx.cursor
        cursor.execute("SELECT * FROM Customer_Daily_Intake")
        result = cursor.fetchall()
        cursor.close()
        return result

class MealDAL:
    def add_meal(customer_id, meal_name, order_date):
        cnx = DBConnection(**config)
        cnx.connect()
        cursor = cnx.cursor
        try:
            cursor.callproc("AddMeal", [customer_id, meal_name, order_date])
            cnx.commit()
        except Exception as e:
            return "There was an error", e
        else:
            print("Meal added successfully")

    def delete_meal(meal_id):
        cnx = DBConnection(**config)
        cnx.connect()
        cursor = cnx.cursor
        try:
            cursor.callproc("DeleteMeal", [meal_id])
            cnx.commit()
        except Exception as e:
            return "There was an error", e
        else:
            print(f"Meal {meal_id} deleted.")

    def update_meal(meal_id, new_name, order_date):
        cnx = DBConnection(**config)
        cnx.connect()
        cursor = cnx.cursor
        try:
            cursor.callproc("UpdateMeal", [meal_id, new_name, order_date])
            cnx.commit()
        except Exception as e:
            return "There was an error", e
        else:
            print(f"Meal {meal_id} updated.")

    def meal_nutrition_summary():
        cnx = DBConnection(**config)
        cnx.connect()
        cursor = cnx.cursor
        cursor.execute("SELECT * FROM Meal_Nutrition_Summary")
        result = cursor.fetchall()
        cursor.close()
        return result

class IngredientDAL:
    def get_ingredients():
        cnx = DBConnection(**config)
        cnx.connect()
        cursor = cnx.cursor
        cursor.execute("SELECT * FROM All_Ingredients")
        result = cursor.fetchall()
        cursor.close()
        return result


class MealIngredientDAL:
    def add_meal_ingredient(meal_id, ingredient_id, quantity):
        cnx = DBConnection(**config)
        cnx.connect()
        cursor = cnx.cursor
        try:
            cursor.callproc("AddMealIngredient", [meal_id, ingredient_id, quantity])
            cnx.commit()
        except Exception as e:
            return "There was an error", e
