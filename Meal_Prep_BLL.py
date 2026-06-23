import Meal_Prep_DAL
from datetime import datetime

def setCredentials(user, password, database):
    print("Setting", database, "credentials for", user)
    Meal_Prep_DAL.config = {"user": user, "password": password, "database": database}

def addCustomer(username, email, phone, gender):
    print(f"Adding customer {username} ({email})")
    return Meal_Prep_DAL.CustomerDAL.add_customer(username, email, phone, gender)

def getCustomers():
    return Meal_Prep_DAL.CustomerDAL.get_customers()

def getCustomerMeals(customer_id):
    return Meal_Prep_DAL.CustomerDAL.get_customer_meals(customer_id)

def addMeal(customer_id, meal_name, order_date, ingredients=[]):
    print(f"Adding meal '{meal_name}' for customer {customer_id} on {order_date}")
    Meal_Prep_DAL.MealDAL.add_meal(customer_id, meal_name, order_date)

    meals = Meal_Prep_DAL.CustomerDAL.get_customer_meals(customer_id)
    meal_id = meals[-1][0] if meals else None

    if meal_id and ingredients:
        for ing in ingredients:
            Meal_Prep_DAL.MealIngredientDAL.add_meal_ingredient(meal_id, ing["ingredient_id"], ing["qty"])

    return f"Meal {meal_name} (ID {meal_id}) created with {len(ingredients)} ingredients."

def deleteMeal(meal_id):
    return Meal_Prep_DAL.MealDAL.delete_meal(meal_id)

def updateMeal(meal_id, meal_name, order_date):
    return Meal_Prep_DAL.MealDAL.update_meal(meal_id, meal_name, order_date)

def getMealNutritionSummary():
    return Meal_Prep_DAL.MealDAL.meal_nutrition_summary()

def getIngredients():
    return Meal_Prep_DAL.IngredientDAL.get_ingredients()

def addMealIngredient(meal_id, ingredient_id, quantity):
    return Meal_Prep_DAL.MealIngredientDAL.add_meal_ingredient(meal_id, ingredient_id, quantity)

def listMealsWithIngredients(customer_id):
    meals = getCustomerMeals(customer_id)
    meal_ingredients = {}
    for m in meals:
        meal_id = m[0]
        meal_ingredients[meal_id] = []
        try:
            ingredients = Meal_Prep_DAL.MealIngredientDAL.get_ingredients_for_meal(meal_id)
            meal_ingredients[meal_id] = ingredients
        except AttributeError:
            pass
    return {"meals": meals, "ingredients": meal_ingredients}

def getMealNutritionSummaryView():
    return Meal_Prep_DAL.MealDAL.meal_nutrition_summary()

def getCustomerDailyIntakeView():
    return Meal_Prep_DAL.CustomerDAL.get_customer_daily_intake()
