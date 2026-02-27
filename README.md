# 🧪 QA Automation Project -- Selenium + Pytest

## 📌 Project Description

This project is a UI Automation Testing Framework built using Python,
Selenium, and Pytest. It automates a complete e-commerce workflow
including login and add-to-cart functionality using the Page Object
Model (POM) design pattern.

The framework is clean, scalable, and easy to maintain.

------------------------------------------------------------------------

## 🚀 Tech Stack

-   Python 3.x
-   Selenium WebDriver
-   Pytest
-   Page Object Model (POM)
-   VS Code

------------------------------------------------------------------------

## 📂 Project Structure

QA.final.boss/ │ ├── pages/ │ ├── login_page.py │ ├── inventory_page.py
│ └── cart_page.py │ ├── tests/ │ └── test_cart_flow.py │ ├──
conftest.py ├── requirements.txt └── README.md

------------------------------------------------------------------------

## ✅ Features Automated

-   User Login Test
-   Add Product to Cart
-   Cart Validation
-   End-to-End Cart Flow
-   Structured POM Framework
-   Pytest Execution with Fixtures

------------------------------------------------------------------------

## ⚙️ Installation Guide

### 1️⃣ Clone the Repository

git clone `<your-repo-link>`{=html} cd QA.final.boss

### 2️⃣ Install Dependencies

pip install -r requirements.txt

(If no requirements file: pip install selenium pytest)

### 3️⃣ Run the Tests

pytest -v

Expected Output:

test_cart_flow.py::test_add_to_cart_flow PASSED

------------------------------------------------------------------------

## 🧠 Framework Design

### Page Object Model (POM)

-   Separates test logic from UI actions
-   Improves code reusability
-   Easy maintenance

### Pytest Fixtures

-   WebDriver setup and teardown handled in conftest.py
-   Cleaner test execution

------------------------------------------------------------------------

## 🔄 Future Enhancements

-   Add Allure Reporting
-   Add Logging
-   Add Headless Browser Execution
-   Add Multiple Browser Support
-   Add CI/CD Integration (GitHub Actions)

------------------------------------------------------------------------

## 👨‍💻 Author

Abhi Ambhore\
Aspiring QA Automation Engineer 🚀
