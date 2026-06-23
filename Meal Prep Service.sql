DROP DATABASE IF EXISTS MealPrepService;
CREATE DATABASE MealPrepService;
USE MealPrepService;

CREATE TABLE Customers (
	customer_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(20),
    gender ENUM("Male", "Female", "Other"),
    active TINYINT DEFAULT 1,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE Meals (
	meal_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    meal_name VARCHAR(100),
    order_date DATE NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES Customers(customer_id) ON UPDATE CASCADE ON DELETE CASCADE
);

CREATE TABLE Ingredients (
	ingredient_id INT AUTO_INCREMENT PRIMARY KEY,
    ingredient_name VARCHAR(100) UNIQUE NOT NULL,
    calories INT,
    protein DECIMAL(6,2),
    fat DECIMAL(6,2),
    carbs DECIMAL(6,2),
    unit ENUM('g', 'ml', 'tbsp', 'tsp', 'piece') NOT NULL
);

CREATE TABLE Meal_ingredients (
	meal_id INT NOT NULL,
    ingredient_id INT NOT NULL,
    quantity DECIMAL(8,2) NOT NULL,
    PRIMARY KEY (meal_id, ingredient_id),
    FOREIGN KEY (meal_id) REFERENCES Meals(meal_id) ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (ingredient_id) REFERENCES Ingredients(ingredient_id) ON DELETE CASCADE ON UPDATE CASCADE
);

INSERT INTO Customers (username, email, phone, gender)
VALUES
('alicej', 'alice@example.com', '123-456-7890', 'Female'),
('bobsmith', 'bob@example.com', '987-654-3210', 'Male'),
('charlieb', 'charlie@example.com', '555-111-2222', 'Male'),
('dianer', 'diane@example.com', '444-222-1111', 'Female'),
('evanm', 'evan@example.com', '666-777-8888', 'Male'),
('fionat', 'fiona@example.com', '222-333-4444', 'Female'),
('georger', 'george@example.com', '333-444-5555', 'Male'),
('hannahk', 'hannah@example.com', '444-555-6666', 'Female');

INSERT INTO Meals (customer_id, meal_name, order_date)
VALUES
(1, 'Grilled Chicken with Brown Rice & Broccoli', '2025-08-01'),
(1, 'Salmon with Quinoa & Spinach', '2025-08-02'),
(2, 'Turkey Breast with Sweet Potato & Green Beans', '2025-08-03'),
(2, 'Shrimp Stir Fry with Vegetables', '2025-08-04'),
(3, 'Beef and Broccoli with Brown Rice', '2025-08-05'),
(3, 'Tofu and Quinoa Bowl with Kale', '2025-08-06'),
(4, 'Egg Omelette with Avocado & Toast', '2025-08-07'),
(4, 'Greek Yogurt with Blueberries & Almonds', '2025-08-08'),
(5, 'Chicken Caesar Salad', '2025-08-09'),
(5, 'Ground Beef with Sweet Potato & Spinach', '2025-08-10'),
(6, 'Grilled Salmon with Asparagus & Brown Rice', '2025-08-11'),
(6, 'Turkey Chili with Beans', '2025-08-12'),
(7, 'Oatmeal with Banana & Peanut Butter', '2025-08-13'),
(7, 'Lentil Soup with Carrots & Onions', '2025-08-14'),
(8, 'Avocado Toast with Egg', '2025-08-15');

INSERT INTO Ingredients (ingredient_name, calories, protein, fat, carbs, unit)
VALUES
('Chicken Breast', 165, 31.0, 3.6, 0, 'g'),
('Brown Rice', 111, 2.6, 0.9, 23.0, 'g'),
('Broccoli', 34, 2.8, 0.4, 7.0, 'g'),
('Olive Oil', 119, 0, 14.0, 0, 'tbsp'),
('Salmon', 208, 25.0, 14.0, 0, 'g'),
('Sweet Potato', 86, 1.6, 0.1, 20.0, 'g'),
('Spinach', 23, 2.9, 0.4, 3.6, 'g'),
('Eggs', 78, 6.0, 5.0, 0.6, 'piece'),
('Milk', 42, 3.4, 1.0, 5.0, 'ml'),
('Cheddar Cheese', 402, 25.0, 33.0, 1.3, 'g'),
('Ground Beef', 250, 26.0, 20.0, 0, 'g'),
('Tofu', 76, 8.0, 4.0, 2.0, 'g'),
('Lentils', 116, 9.0, 0.4, 20.0, 'g'),
('Quinoa', 120, 4.4, 1.9, 21.0, 'g'),
('Almonds', 579, 21.0, 49.0, 22.0, 'g'),
('Peanut Butter', 588, 25.0, 50.0, 20.0, 'tbsp'),
('Avocado', 160, 2.0, 15.0, 9.0, 'g'),
('Greek Yogurt', 59, 10.0, 0.4, 4.0, 'g'),
('Blueberries', 57, 1.0, 0.3, 14.0, 'g'),
('Strawberries', 32, 0.8, 0.3, 8.0, 'g'),
('Banana', 89, 1.3, 0.3, 27.0, 'g'),
('Oats', 389, 17.0, 7.0, 66.0, 'g'),
('Shrimp', 99, 24.0, 0.3, 0.2, 'g'),
('Turkey Breast', 135, 29.0, 1.0, 0, 'g'),
('Zucchini', 17, 1.2, 0.3, 3.0, 'g'),
('Kale', 49, 3.0, 0.9, 9.0, 'g'),
('Cucumber', 16, 0.7, 0.1, 4.0, 'g'),
('Bell Pepper', 31, 1.0, 0.3, 6.0, 'g'),
('Carrots', 41, 0.9, 0.2, 10.0, 'g'),
('Onions', 40, 1.1, 0.1, 9.0, 'g'),
('Garlic', 149, 6.4, 0.5, 33.0, 'g'),
('Mushrooms', 22, 3.1, 0.3, 3.3, 'g');

INSERT INTO Meal_ingredients (meal_id, ingredient_id, quantity)
VALUES
(1, 1, 200),
(1, 2, 150),
(1, 3, 100),
(2, 5, 200),
(2, 14, 150),
(2, 7, 100),
(3, 23, 180),
(3, 6, 150),
(3, 25, 120),
(4, 22, 150),
(4, 28, 100),
(4, 30, 80),
(4, 29, 80),
(5, 11, 200),
(5, 3, 120),
(5, 2, 150),
(6, 12, 180),
(6, 14, 150),
(6, 26, 100),
(7, 8, 2),
(7, 17, 50),
(7, 22, 40),
(8, 18, 200),
(8, 19, 100),
(8, 15, 30);

-- Verify tables were created correctly and data was inserted correctly
-- 	SELECT * FROM Customers;
-- 	SELECT * FROM Meals;
-- 	SELECT * FROM Ingredients;
-- 	SELECT * FROM Meal_Ingredients;

-- View to show nutrition information for each meal
CREATE VIEW Meal_Nutrition_Summary AS
SELECT 
    m.meal_id,
    m.meal_name,
    SUM(ROUND(i.calories * mi.quantity / 100, 2)) AS total_calories_from_ingredients,
    SUM(ROUND(i.protein * mi.quantity / 100, 2)) AS total_protein_from_ingredients,
    SUM(ROUND(i.fat * mi.quantity / 100, 2)) AS total_fat_from_ingredients,
    SUM(ROUND(i.carbs * mi.quantity / 100, 2)) AS total_carbs_from_ingredients
FROM Meals m
JOIN Meal_ingredients mi ON m.meal_id = mi.meal_id
JOIN Ingredients i ON mi.ingredient_id = i.ingredient_id
GROUP BY m.meal_id, m.meal_name
ORDER BY m.meal_id;

-- View to show total caloric and nutritional intake per customer per day
CREATE VIEW Customer_Daily_Intake AS
SELECT 
    c.customer_id,
    c.username,
    m.order_date,
    SUM(mns.total_calories_from_ingredients) AS total_calories,
    SUM(mns.total_protein_from_ingredients) AS total_protein,
    SUM(mns.total_fat_from_ingredients) AS total_fat,
    SUM(mns.total_carbs_from_ingredients) AS total_carbs
FROM Customers c
JOIN Meals m ON c.customer_id = m.customer_id
JOIN Meal_Nutrition_Summary mns on m.meal_id = mns.meal_id
GROUP BY customer_id, order_date
ORDER BY c.customer_id, m.order_date;

-- View to get all customers
CREATE VIEW All_Customers AS
SELECT
	customer_id,
	username,
    email,
    phone,
    gender
FROM Customers
WHERE active = 1;

CREATE VIEW All_Ingredients AS
SELECT
	*
FROM ingredients;

-- Verify views return expected results
	SELECT * FROM Meal_Nutrition_Summary;
	SELECT * FROM Customer_Daily_Intake;
    SELECT * FROM All_Customers;
    SELECT * FROM All_Ingredients;meal_ingredients

-- Procedure to get subset data from meals table based on provided customer_id
DELIMITER $$
CREATE PROCEDURE GetCustomerMeals(IN cust_id INT)
BEGIN
    SELECT 
		m.meal_id,
        m.meal_name,
        m.order_date
    FROM Meals m
    WHERE m.customer_id = cust_id
    ORDER BY m.order_date;
END$$
DELIMITER ;

-- Verify procedure returns correct meal data
	CALL GetCustomerMeals(1);

-- Procedure to add a meal
DELIMITER $$
CREATE PROCEDURE AddMeal(
    IN p_customer_id INT,
    IN p_meal_name VARCHAR(100),
    IN p_order_date DATE
)
BEGIN
    INSERT INTO Meals (customer_id, meal_name, order_date)
    VALUES (p_customer_id, p_meal_name, p_order_date);
END$$
DELIMITER ;

-- Procedure to update a meal
DELIMITER $$
CREATE PROCEDURE UpdateMeal(
    IN p_meal_id INT,
    IN p_meal_name VARCHAR(100),
    IN p_order_date DATE
)
BEGIN
    UPDATE Meals
    SET 
        meal_name = p_meal_name,
        order_date = p_order_date
    WHERE meal_id = p_meal_id;
END$$
DELIMITER ;

-- Procedure to delete a meal
DELIMITER $$
CREATE PROCEDURE DeleteMeal(IN p_meal_id INT)
BEGIN
    DELETE FROM Meals
    WHERE meal_id = p_meal_id;
END$$
DELIMITER ;


CALL AddMeal(3, "Chicken Biryani", "2025-08-23");
CALL UpdateMeal(1, "Momos", "2025-08-24");
CALL DeleteMeal(5);

-- Recall views
	SELECT * FROM Meal_Nutrition_Summary;
	SELECT * FROM Customer_Daily_Intake;
    
-- Another useful procedure
DELIMITER $$
CREATE PROCEDURE AddCustomer(
    IN p_username VARCHAR(50),
    IN p_email VARCHAR(100),
    IN p_phone VARCHAR(20),
    IN p_gender ENUM('Male','Female','Other')
)
BEGIN
    INSERT INTO Customers (username, email, phone, gender)
    VALUES (p_username, p_email, p_phone, p_gender);
END$$
DELIMITER ;

DELIMITER $$
CREATE PROCEDURE AddMealIngredient(
    IN p_meal_id INT,
    IN p_ingredient_id INT,
    IN p_quantity DECIMAL(8,2)
)
BEGIN
    IF EXISTS (SELECT 1 
               FROM Meal_ingredients 
               WHERE meal_id = p_meal_id AND ingredient_id = p_ingredient_id) THEN
        UPDATE Meal_ingredients
        SET quantity = p_quantity
        WHERE meal_id = p_meal_id AND ingredient_id = p_ingredient_id;
    ELSE
        INSERT INTO Meal_ingredients (meal_id, ingredient_id, quantity)
        VALUES (p_meal_id, p_ingredient_id, p_quantity);
    END IF;
END$$
DELIMITER ;