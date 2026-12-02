"""
from decimal import Decimal
from datetime import datetime, UTC
from uuid import UUID, uuid4
from typing import Annotated

from pydantic import (
    BaseModel,
    Field,
    ValidationError,
    ConfigDict,
    PositiveInt,
    StringConstraints,
)
"""


# ============================================================
# BASIC LEVEL — QUESTIONS 1 TO 10
# ============================================================

# Q1. Student Registration
# Create a Student model with:
#   name: str
#   age: int
#   marks: float
# Create one valid student object and print it.
# Then try passing age as "21" and observe whether Pydantic converts it.
# TODO: Write your code below.

from pydantic import BaseModel

class Student(BaseModel):
    name : str
    age : int
    marks : float

s = Student(name = "Ganesh", age = 22, marks = 99.99)
print(s)
print()
# Q2. Strict Integer Validation
# Create a model named StrictEmployee.
# Add age: int using Field(strict=True).
# Test these inputs separately:
#   age=25
#   age="25"
# Catch and print ValidationError for the invalid input.
# TODO: Write your code below.

from pydantic import BaseModel,Field

class StrictEmployee(BaseModel):
    age : int = Field(strict = True)

s = StrictEmployee(age = 22)
print(s)

# Q3. Model-Wide Strict Mode
# Create a model named StrictProduct using ConfigDict(strict=True).
# Fields:
#   product_id: int
#   price: float
#   name: str
# Test one input with correct Python types and another with strings
# for product_id and price. Observe the validation results.
# TODO: Write your code below.
print()

from pydantic import BaseModel,ValidationError,ConfigDict

class StrictProduct(BaseModel):
    model_config = ConfigDict(strict = True)

    product_id : int
    price : float
    name : str
try:
    s = StrictProduct(name = "abc", product_id = 10, price = 2.22)
    print(s)
except ValidationError as e:
    for err in e.errors():
        print(f"{err['loc']} , {err['msg']}")

# Q4. Required Fields
# Create a Course model with:
#   course_id: int
#   course_name: str
# Try creating an object with only course_id.
# Catch ValidationError and print the number of errors and their details.
# TODO: Write your code below.
print()

from pydantic import BaseModel,ValidationError

class Course(BaseModel):
    course_id : int
    course_name : str

try:
    c = Course(course_id = 101)
    print(c)
except ValidationError as e:
    print("Total No of Errors", e.error_count())
    for err in e.errors():
        print(f"{err['loc']} , {err['msg']}")


# Q5. Nullable but Required
# Create a UserProfile model with:
#   user_id: int
#   middle_name: str | None
# Test:
#   a) middle_name is not supplied   give error
#   b) middle_name=None   none is print in output for middle name
#   c) middle_name="Kumar"   middle name is print
# Explain in comments which cases are valid.
# TODO: Write your code below.
print()
from pydantic import BaseModel,ValidationError

class UserProfile(BaseModel):
    user_id : int
    middle_name : str | None

u = UserProfile(user_id = 101, middle_name = None)
print(u)

# Q6. Optional and Non-Nullable
# Create an Employee model with:
#   employee_id: int
#   department: str = "IT"
# Test creating an object without department and with department=None.
# Observe the difference.
# TODO: Write your code below.
print()
from pydantic import BaseModel,ValidationError

class Employee(BaseModel):
    employee_id : int
    department : str = "IT"

e = Employee(employee_id = 101)
print(e)

# Q7. Optional and Nullable
# Create a Customer model with:
#   customer_id: int
#   phone_number: str | None = None
# Test the model when phone_number is:
#   a) not supplied
#   b) None
#   c) "9876543210"
# TODO: Write your code below.
print()

from pydantic import BaseModel

class Customer(BaseModel):
    customer_id : int
    phone_number : str | None = None

try:
    c = Customer(customer_id = 15635)
    print(c)
except ValidationError as e:
    for err in e.errors():
        print(f"{err['loc']} , {err['msg']}")

# Q8. Field Description and Required Input
# Create an APIRequest model with:
#   request_text: str, with a Field description
#   user_id: int, explicitly required using Field(...)
#   note: str | None, defaulting to None and with a description
# Create a valid object and print it.
# TODO: Write your code below.
print()

from pydantic import BaseModel,Field

class APIRequest(BaseModel):
    request_text : str = Field(description = "Request Text Field")
    user_id : int = Field(...,description = "User id Field")
    note : str | None = Field(default = None, description = "Noter Field")

a = APIRequest(request_text = "Ganesh", user_id = 123, note = None)
print(a)


# Q9. Default Factory for Lists
# Create a ShoppingCart model with:
#   user_id: int
#   items: list[str] using Field(default_factory=list)
# Create two carts without supplying items.
# Add an item to the first cart and prove that the second cart stays empty.
# TODO: Write your code below.
print()

from pydantic import BaseModel

class ShoppingCart(BaseModel):
    user_id : int
    items : list[str] = Field(default_factory = list)

s = ShoppingCart(user_id = 10, items = ["A","b","ss"])
print(s)


# Q10. Validation Errors
# Create a Product model with:
#   product_id: int
#   name: str
#   price: float
# Pass invalid values for at least two fields.
# Catch ValidationError and print:
#   e.error_count()
#   each error's loc, type, and msg
# TODO: Write your code below.
print()

from pydantic import BaseModel,ValidationError

class Product(BaseModel):
    product_id : int
    name : str
    price : float

try:
    p = Product(product_id = 101 , name = "Ganesh", price = 20.20)
    print(p)
except ValidationError as e:
    print("Total Number of Errors", e.error_count())
    for err in e.errors():
        print(f"{err['loc']} , {err['type']} , {err['msg']}")


# ============================================================
# MEDIUM LEVEL — QUESTIONS 11 TO 20
# ============================================================

# Q11. Numeric Field Constraints
# Create a TrainingConfig model with:
#   experiment_id: int, greater than 0 and at most 5000
#   batch_size: int, greater than 0 and a multiple of 8
#   learning_rate: float, greater than 0 and at most 1
# Test one valid and at least three invalid combinations.
# TODO: Write your code below.
print()

from pydantic import BaseModel

class TrainingCongig(BaseModel):
    experiment_id : int = Field(gt = 0 , lt = 5000)
    batch_size : int = Field(gt = 0 , multiple_of = 8)
    learning_rate : float = Field(gt = 0 , lt = 1)

try:
    t = TrainingCongig(experiment_id = 555, batch_size = 16 , learning_rate = 0.55)
    print(t)
except ValidationError as e:
    for err in e.errors():
        print(f"{err['loc']} , {err['msg']}")


# Q12. Decimal Budget Validation
# Create a ProjectBudget model with:
#   budget: Decimal
# The budget must be greater than 0, have at most 9 total digits,
# and at most 2 decimal places.
# Test values such as Decimal("12500.50"), Decimal("-10.00"),
# and Decimal("12345678.999").
# TODO: Write your code below.
print()

from decimal import Decimal
from pydantic import BaseModel,ValidationError

class ProjectBudget(BaseModel):
    budget : Decimal = Field(gt = 0 , max_digits = 9 , decimal_places = 2)

p = ProjectBudget(budget = "12500.50")
print(p)
#p = ProjectBudget(budget = "-10.00")
#print(p)
#p = ProjectBudget(budget = "12345678.999")
#print(p)

# Q13. Clean Text Using StringConstraints
# Create an Annotated string type named CleanName.
# Requirements:
#   - Remove whitespace from the beginning and end.
#   - Minimum length: 2
#   - Maximum length: 30
#   - Convert text to uppercase.
# Use it in an Employee model and test "  sanket  " and " A ".
# TODO: Write your code below.
print()

from pydantic import BaseModel,ValidationError,StringConstraints
from typing import Annotated

cleanname = Annotated[str , StringConstraints(strip_whitespace = True, 
                                                 min_length = 2, max_length = 30, 
                                                 to_upper = True)]
class Employee(BaseModel):

    name : cleanname
e = Employee(name = "     Ganesh Choudhari    ")
print(e)

# Q14. Roll Number Using Regular Expression
# Create an Annotated string type for a roll number.
# Requirements:
#   - 2 to 5 English letters
#   - A hyphen
#   - Exactly 3 digits
#   - Ignore surrounding whitespace by stripping it
# Use pattern: ^[A-Za-z]{2,5}-\d{3}$
# Test: "ab-123", "ABCDE-999", "A-12", and "abcdef-123".
# TODO: Write your code below.
print()

from pydantic import BaseModel,ValidationError,StringConstraints
from typing import Annotated

roll = Annotated[str, StringConstraints(strip_whitespace = True,
                                       pattern = r"^[A-Za-z]{2,5}-\d{3}$")]

class Roll_Number(BaseModel):
    roll_no : roll

r = Roll_Number(roll_no = "abcde-123")
print(r)

# Q15. List Length and Item Validation
# Create a Prediction model with:
#   request_id: PositiveInt
#   probabilities: list of floats
# Every probability must be between 0 and 1 inclusive.
# The list must contain at least 2 and at most 10 values.
# Use Annotated and Field for item validation.
# Test valid and invalid lists.
# TODO: Write your code below.
print()

from pydantic import BaseModel,ValidationError,PositiveInt,Field
from typing import Annotated

prob = Annotated[float, Field(gt=0, lt=1)]

class Prediction(BaseModel):
    request_id : PositiveInt
    probability : list[prob] = Field(max_length = 10, min_length = 2)

p = Prediction(request_id = 125 , probability = [0.1,0.8])
print(p)



# Q16. Hide a Field from Object Representation
# Create an APIConfig model with:
#   app_name: str
#   secret_key: str, using Field(repr=False)
# Create an object and print:
#   the object
#   the secret_key attribute
#   model_dump()
# Write a comment explaining what repr=False changes and what it does not.
# TODO: Write your code below.
print()
from pydantic import BaseModel,Field

class APIConfig(BaseModel):
    app_name : str
    secret_key : str = Field(repr = False)

a = APIConfig(app_name = "playapi", secret_key = "kick")
print(a)
print(a.secret_key)
print(a.model_dump())


# Q17. Exclude a Field from Serialization
# Create a LoginResponse model with:
#   username: str
#   access_token: str = Field(exclude=True)
#   email: str
# Print the object, access_token, model_dump(), and model_dump_json().
# Explain in a comment why exclude=True is not the same as repr=False.
# TODO: Write your code below.
print()
from pydantic import BaseModel,Field

class LoginResponse(BaseModel):
    username : str
    access_token : str = Field(exclude = True)
    email : str

l = LoginResponse(username = "ganesh", access_token = "twenty", email = "grc")
print(l)
print(l.model_dump())


# Q18. Frozen Field
# Create an Account model with:
#   account_id: int using Field(frozen=True)
#   balance: float
# Create an object, then try to change account_id.
# Catch and display the resulting exception.
# Also try changing balance and observe the difference.
# TODO: Write your code below.
print()

from pydantic import BaseModel,Field,ValidationError

class Accound(BaseModel):
    account_id : int = Field(frozen = True)
    balance : float 

try:
    a = Accound(account_id = 101, balance = 102.2)
    #a.account_id = 105
    print(a.model_dump())
except ValidationError as e:
    for err in e.errors():
        print(f"{err['msg']} , {err['loc']}")



# Q19. Validate Default Values
# Create a Server model with:
#   port: int = Field(default="8000", validate_default=True)
#   server_name: str = "localhost"
# Create an object without passing port and inspect its type.
# Then change the default port to an invalid value and observe the error.
# TODO: Write your code below.
print()

from pydantic import BaseModel, Field, ValidationError

class Server(BaseModel):
    port : int = Field(default = "8000", validate_default = True)
    server_name : str = "localhost"

s = Server()
print(s)


# Q20. Error Analysis with Multiple Constraints
# Create a Registration model with:
#   username: string, stripped, uppercase, length 3 to 15
#   age: int, between 18 and 60 inclusive
#   email: str
#   password: str, minimum length 8
# Test an input that breaks at least three rules.
# Print the total error count and each error's field, type, and message.
# TODO: Write your code below.
print()

from pydantic import BaseModel,Field,ValidationError,StringConstraints
from typing import Annotated

user = Annotated[str, StringConstraints(strip_whitespace = True, to_upper = True, min_length = 3, max_length = 15)]

class Registration(BaseModel):
    username : user
    age : int = Field(ge = 18, le = 60)
    email : str
    password : str = Field(min_length = 8)
try:
    r = Registration(username = "   Ganesh   ", age = 22, email = "grchoudhari1404@gmail.com", password = "1234@@abc")
    print(r)
except ValidationError as e:
    for err in e.errors():
        print(f"{err['loc']} , {err['msg']}")

# ============================================================
# HARD LEVEL — QUESTIONS 21 TO 25
# ============================================================

# Q21. Combined ML Training Configuration
# Create an MLTraining model with:
#   model_name: str, stripped and minimum length 3
#   version: int, greater than 0, default 1
#   learning_rate: float, greater than 0 and at most 1,
#                  and infinity/NaN must not be accepted
#   batch_size: int, positive and a multiple of 8
#   budget: Decimal, positive, max_digits=8, decimal_places=2
# Test one valid input and at least four invalid inputs.
# TODO: Write your code below.
print()

from pydantic import BaseModel,ValidationError,Field,StringConstraints
from typing import Annotated
from decimal import Decimal

model_value = Annotated[str, StringConstraints(strip_whitespace = True, min_length = 3)]
class MLTraining(BaseModel):
    model_name : model_value
    version : int = Field(default = 1, gt = 0)
    learning_rate : float = Field(gt = 0, le = 1, allow_inf_nan = True)
    batch_size : int = Field(ge = 0, multiple_of = 8)
    budget : Decimal = Field(ge = 0, max_digits = 8, decimal_places = 2)

try:
    m = MLTraining(model_name = "  ganesh  ", version = 555, learning_rate = 0.55, batch_size = 16, budget = 123.88)
    print(m)
except ValidationError as e:
    for err in e.errors():
        print(f"{err['loc']}, {err['msg']}")

# Q22. Dynamic Default Based on Earlier Fields
# Create a ModelMetadata model with:
#   model_name: str
#   version: int = 1
#   full_name: str generated using default_factory and the validated
#              earlier fields, in the format "model_name:version"
# Create objects with default and custom versions.
# TODO: Write your code below.
print()
from pydantic import BaseModel,Field

class ModelMetadata(BaseModel):
    model_name : str
    version : int = 1
    full_name : str = Field(default_factory = lambda data : f"{data['model_name']}:{data['version']}")

m = ModelMetadata(model_name = "abc", version = 5)
print(m)


# Q23. Fresh UUID and Timestamp for Every Object
# Create a Job model with:
#   job_id: UUID generated using Field(default_factory=uuid4)
#   created_at: datetime generated using a lambda with datetime.now(UTC)
#   job_name: str
# Create two objects and verify that their UUIDs and timestamps differ.
# TODO: Write your code below.
print()
from pydantic import BaseModel,Field
from uuid import UUID, uuid4
from datetime import datetime,UTC
class Job(BaseModel):
    job_id : UUID = Field(default_factory = uuid4)
    created_at : datetime = Field(default_factory = lambda : datetime.now(UTC))
    job_name : str

j = Job(job_name = "da")
j1 = Job(job_name = "db")

print(j)
print(j1)

# Q24. Nested List Validation and Hidden Internal Data
# Create an Experiment model with:
#   experiment_id: PositiveInt
#   scores: list of floats, each between 0 and 1
#   internal_vectors: list of floats, hidden from repr using repr=False
#   private_notes: str, excluded from model_dump using exclude=True
# Require scores to contain 2 to 8 values.
# Test valid and invalid data. Print the object and model_dump().
# TODO: Write your code below.
print()

from pydantic import BaseModel,Field,PositiveInt,StringConstraints
from typing import Annotated

value = Annotated[float,Field(ge = 0, le = 1)]
class Experiment(BaseModel):
    experiment_id : PositiveInt
    scores : list[float] = Field(max_length = 8, min_length = 2)
    internal_vectors : list[float] = Field(repr = False)
    private_notes : str = Field(exclude = True)

e1 = Experiment(experiment_id = 101, scores = [0.1,0.2,0.3,0.4], internal_vectors = [1.2,2.3,3.4], private_notes = "xyz")
print(e1)
print(e1.model_dump())

# Q25. Full Validation Challenge
# Create an EmployeeRecord model with:
#   employee_id: positive integer
#   name: stripped, title/uppercase text, 2 to 40 characters
#   email: string with a reasonable email-like pattern
#   experience: float, from 0 to 40 inclusive
#   salary: Decimal, greater than 0, max_digits=9, decimal_places=2
#   department: str with default "GENERAL"
#   api_secret: str excluded from serialization
#   record_id: UUID generated with default_factory
# Test:
#   a) valid employee data
#   b) invalid employee data
#   c) model_dump() output
#   d) whether two records receive different UUIDs
# TODO: Write your code below.
print()
from pydantic import BaseModel,Field,PositiveInt,StringConstraints
from decimal import Decimal
from uuid import UUID,uuid4

name_val = Annotated[str,StringConstraints(strip_whitespace = True, to_upper= True, max_length = 40, min_length = 2)]
email_val = Annotated[str,StringConstraints(pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')]

class EmployeeRecord(BaseModel):
    employee_id : PositiveInt 
    name : name_val
    email : email_val
    experience : float = Field(ge = 0, le = 40)
    salary : Decimal = Field(gt = 0, max_digits = 9, decimal_places = 2)
    department : str = 'GENERAL'
    api_secret : str = Field(exclude = True)
    record_id : UUID = Field(default_factory = uuid4)
# a) valid employee data
e1 = EmployeeRecord(employee_id = 105, name = "   Ganesh", email = "grc123@gmail.com", experience = 2.2, salary = 500000.50, api_secret = "AABBCC")
print(e1)
#b) invalid employee data
#e2 = EmployeeRecord(employee_id = 105, name = "   Ganesh", email = "grc123@gmail.com", experience = 2.2, salary = 500000000.50, api_secret = "AABBCC")
#print(e2)
#c) model_dump() output
print(e1.model_dump())

# ============================================================
# COMPANY / REAL-WORLD SCENARIOS — QUESTIONS 26 TO 30
# These are the final five questions. Treat them like small tasks
# assigned by a software development team.
# ============================================================

# Q26. Company HR — Employee Onboarding API
# Scenario:
# Your company is building an employee onboarding API. The API receives
# employee details from a web form.
#
# Create an EmployeeOnboarding model with:
#   employee_id: PositiveInt
#   full_name: stripped string, 3 to 50 characters
#   email: string validated with a suitable email-like pattern
#   age: int, 18 to 60 inclusive
#   department: one of the strings "IT", "HR", "FINANCE", "SALES"
#   joining_salary: Decimal, greater than 0, max_digits=9, decimal_places=2
#   temporary_password: excluded from serialization
#   created_at: current UTC datetime generated separately for each object
#
# Requirements:n
#   1. Test a valid employee.
#   2. Test invalid age, salary, and email.
#   3. Print validation errors clearly.
#   4. Show model_dump() and confirm the temporary password is absent.
# TODO: Write your code below.
print()
from pydantic import BaseModel,PositiveInt,Field
from typing import Literal
from decimal import Decimal
from datetime import datetime,UTC

full_name_val = Annotated[str, StringConstraints(strip_whitespace = True, max_length = 50, min_length = 3)]
eemail_val = Annotated[str,StringConstraints(pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')]

class EmployeeOnboarding(BaseModel):
    employee_id : PositiveInt
    full_name : full_name_val
    email : eemail_val
    age : int = Field(ge = 18, le = 60)
    department : Literal["IT","HR","FINANCE","SALES"]
    joining_salary : Decimal = Field(gt = 0, max_digits = 9, decimal_places = 2)
    temporary_password : str = Field(exclude = True)
    created_at : datetime = Field(default_factory = lambda : datetime.now(UTC))

try:
    e = EmployeeOnboarding(employee_id = 55, full_name = "   Ganesh Ramdas Choudhari", email = "grc556@gmail.com", age = 22, department = "IT", joining_salary = 55.66, temporary_password = "1234")
    print(e)
    print(e.model_dump())
except ValidationError as e:
    for err in e.errors():
        print(f"{err['loc']} , {err['msg']}")

# Q27. E-commerce Company — Product Inventory API
# Scenario:
# An online shopping company needs to validate products before saving them.
#
# Create an InventoryProduct model with:
#   product_id: PositiveInt
#   product_name: stripped string, 3 to 60 characters
#   price: Decimal, greater than 0, max_digits=10, decimal_places=2
#   discount_percent: float from 0 to 80 inclusive
#   stock_quantity: int, greater than or equal to 0
#   tags: list[str], default_factory=list, maximum 8 tags
#   supplier_api_key: excluded from serialized output
#
# Requirements:
#   1. Create two products without tags and prove their lists are independent.
#   2. Test a product with invalid price, discount, and stock.
#   3. Print the product and its model_dump().
# TODO: Write your code below.
print()
from pydantic import BaseModel,PositiveInt,Field,StringConstraints
from typing import Annotated
from decimal import Decimal

product_name_value = Annotated[str,StringConstraints(strip_whitespace = True, max_length = 60, min_length = 3)]
class InventoryProdcut(BaseModel):
    product_id : PositiveInt
    product_name : product_name_value
    price : Decimal = Field(gt = 0, max_digits = 10, decimal_places = 2)
    discount_percent : float = Field(ge = 0, le = 80)
    stock_quantity : int = Field(ge = 0)
    tags : list[str] = Field(default_factory = list, max_length = 8)
    supplier_api_key : str = Field(exclude = True)

#   1. Create two products without tags and prove their lists are independent.
i1 = InventoryProdcut(product_id = 105, product_name = "Oreo", price = 5.50, discount_percent = 70, stock_quantity = 50, supplier_api_key = "ab123")
print(i1)

i2 = InventoryProdcut(product_id = 15, product_name = "Dark Fantasy", price = 10.50, discount_percent = 20, stock_quantity = 500, supplier_api_key = "ab123")
print(i2)

#   2. Test a product with invalid price, discount, and stock.
try:
    i3 = InventoryProdcut(product_id = 15, product_name = "Dark Fantasy", price = 10.500, discount_percent = 200, stock_quantity = -5, supplier_api_key = "ab123")
    print(i3)
except ValidationError as e:
    for err in e.errors():
        print(f"{err['loc']} , {err['msg']}")

#   3. Print the product and its model_dump().
print(i1.model_dump())

# Q28. FinTech Company — Payment Request Validation
# Scenario:
# A payment service must validate payment requests before processing them.
#
# Create a PaymentRequest model with:
#   transaction_id: UUID generated using default_factory=uuid4
#   customer_id: PositiveInt
#   amount: Decimal, greater than 0, max_digits=10, decimal_places=2
#   currency: exactly 3 uppercase letters
#   payment_method: "CARD", "UPI", or "NETBANKING"
#   idempotency_key: stripped string, length 10 to 50
#   card_secret: excluded from serialization
#   created_at: current UTC datetime generated per object
#
# Requirements:
#   1. Test valid CARD and UPI requests.
#   2. Test invalid amount, currency, and payment method.
#   3. Catch ValidationError and print all error details.
#   4. Verify card_secret does not appear in model_dump().
# TODO: Write your code below.
print()

from pydantic import BaseModel,PositiveInt,Field,StringConstraints
from uuid import UUID, uuid4
from decimal import Decimal
from datetime import datetime,UTC
from typing import Literal

currency_val = Annotated[str,StringConstraints(to_upper = True, max_length = 3)]
idempotency_key_val = Annotated[str,StringConstraints(strip_whitespace = True, max_length = 50, min_length = 5)]

class PaymentRequest(BaseModel):
    transaction_id : UUID = Field(default_factory = uuid4)
    customer_id : PositiveInt
    amount : Decimal = Field(gt = 0, max_digits = 10, decimal_places = 2)
    currency : currency_val
    payment_method : Literal["CARD","UPI","NETBANKING"]
    idempotency_key : idempotency_key_val
    card_secret : str = Field(exclude = True)
    created_at : datetime = Field(default_factory = lambda : datetime.now(UTC))

#   1. Test valid CARD and UPI requests.
p1 = PaymentRequest(customer_id = 101, amount = 500.50, currency = "inr", payment_method = "CARD", idempotency_key = "A@B#CC", card_secret = "2004")
print(p1)
#   2. Test invalid amount, currency, and payment method.
#   3. Catch ValidationError and print all error details.

try:
    p2 = PaymentRequest(customer_id = 101, amount = 500.555, currency = "minr", payment_method = "CAaRD", idempotency_key = "A@B#CC", card_secret = "2004")
    print(p2)
except ValidationError as e:
    for err in e.errors():
        print(f"{err['loc']} , {err['msg']}")
#   4. Verify card_secret does not appear in model_dump().
print(p1.model_dump())


# Q29. AI/ML Company — Model Training Job API
# Scenario:
# An ML platform accepts training jobs from data scientists.
#
# Create a TrainingJob model with:
#   job_id: UUID generated using default_factory
#   experiment_name: stripped string, 3 to 50 characters
#   parent_run_id: str | None (required key; None is allowed)
#   learning_rate: float, greater than 0 and at most 1,
#                  allow_inf_nan=False, default 0.001
#   batch_size: positive integer and multiple of 8
#   epochs: int, from 1 to 500
#   budget: Decimal, greater than 0, max_digits=9, decimal_places=2
#   metrics: dict[str, float] using default_factory=dict
#   access_token: excluded from serialization
#   created_at: current UTC datetime generated per object
#
# Requirements:
#   1. Create two jobs and verify different job IDs.
#   2. Test parent_run_id=None and a string run ID.
#   3. Print model_dump() and confirm access_token is absent.
# TODO: Write your code below
print()
print()

from pydantic import BaseModel,Field
from uuid import UUID, uuid4
from typing import Annotated
from decimal import Decimal

exp_name_val = Annotated[str,StringConstraints(strip_whitespace = True, min_length = 3, max_length = 50)]

class TrainingJob(BaseModel):
    job_id : UUID = Field(default_factory = uuid4)
    experiment_name : exp_name_val
    parent_run_id : str | None = None
    learning_rate : float = Field(default = 0.001, gt = 0, lt = 1, allow_inf_nan = False)
    batch_size : PositiveInt = Field(multiple_of = 8)
    epochs : int = Field(gt = 1, lt = 500)
    budget : Decimal = Field(gt = 0, max_digits = 9, decimal_places = 2)
    metrics : dict[str,float] = Field(default_factory = dict)
    access_token : str = Field(exclude = True)
    created_at : datetime = Field(default_factory = lambda : datetime.now(UTC))

#   1. Create two jobs and verify different job IDs.
t1 = TrainingJob(experiment_name = "  pydantic  ", parent_run_id = "father", learning_rate = 0.2, batch_size = 32, epochs = 250, budget = 12345.55, metrics = {"a" : 0.1, "b" : 0.3, "c" : 0.4}, access_token = "twenty")
print(t1)
print(" - "*10)
t2 = TrainingJob(experiment_name = "  Fastapi  ", parent_run_id = "mother", learning_rate = 0.20, batch_size = 72, epochs = 50, budget = 8845.55, access_token = "twenty")
print(t2)
print()
#   2. Test parent_run_id=None and a string run ID.
t2 = TrainingJob(experiment_name = "  Fastapi  ", parent_run_id = None, learning_rate = 0.20, batch_size = 72, epochs = 50, budget = 8845.55, access_token = "twenty")
print(t2)
#   3. Print model_dump() and confirm access_token is absent.
print(t1.model_dump())

# Q30. SaaS Company — User Registration and API Profile
# Scenario:
# Your company is developing a SaaS application. A registration endpoint
# receives user details and creates a public API response.
#
# Create two models:
#
# A. UserRegistration:
#   user_id: PositiveInt
#   username: stripped, uppercase string, 3 to 20 characters
#   email: string validated with a suitable email-like pattern
#   age: int, at least 18
#   password: str, minimum 6 characters, excluded from serialization
#   phone_number: str | None = None
#   account_type: "FREE", "PRO", or "ENTERPRISE"
#   created_at: current UTC datetime generated per object
#   is_active: bool = True
#
# B. PublicUserResponse:
#   user_id: int
#   username: str
#   email: str
#   account_type: str
#   is_active: bool
#   created_at: datetime
#
# Requirements:
#   1. Validate a correct registration request.
#   2. Test missing required fields and invalid values.
#   3. Test phone_number both when omitted and when None is supplied.
#   4. Ensure password is not included in serialized registration output.
#   5. Build a PublicUserResponse using only safe public data from the
#      validated registration object.
#   6. Print the public response as a dictionary and JSON.
#   7. Explain in comments why an API should return a dedicated public
#      response model instead of exposing internal fields.
# TODO: Write your code below.
print()
from pydantic import BaseModel,Field,StringConstraints
from typing import Annotated,Literal
from datetime import datetime,UTC

username_val = Annotated[str,StringConstraints(strip_whitespace = True, min_length = 3, max_length =20)]
emaill_val = Annotated[str,StringConstraints(pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')]

class UserRegistration(BaseModel):
    user_id : PositiveInt
    username : username_val
    email : emaill_val
    age : int = Field(ge = 18)
    password : str = Field(min_length = 6, exclude = True)
    phone_number : str | None = None
    account_type : Literal["FREE","PRO","ENTERPRISE"]
    created_at : datetime = Field(default_factory = lambda : datetime.now(UTC))
    is_active : bool = True

class PublicUserResponse(BaseModel):
    user_id : int
    username : str
    email : str
    account_type : str
    is_active : bool
    created_at : datetime

u = UserRegistration(user_id = 101, username = "  Ganesh", email = "grc123@gmail.com", age = "25", password = "1425369", phone_number = None, account_type = "FREE", is_active = 0)

p = PublicUserResponse(user_id = u.user_id, username = u.username, email = u.email, account_type = u.account_type, is_active = u.is_active, created_at = u.created_at)

print(u)
print()
print(p)
print()
print(u.model_dump())
print()
print(p.model_dump())