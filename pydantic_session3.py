


""""
Create an ExperimentRun(BaseModel) for an ML training tracker with:

experiment_name: str (required, non-nullable)
parent_run_id: str | None (required key, can be None)
learning_rate: float = 0.001 (optional, non-nullable)
run_id: UUID (auto-generated fresh UUID per instance via default_factory)
metrics: dict[str, float] (defaults to a fresh empty dict {} via
default_factory)


Test creating 2 separate runs and verify run1.run_id != run2.run_id!
"""

from pydantic import BaseModel,Field
from uuid import UUID,uuid4
from datetime import datetime

class ExperimentRun(BaseModel):
    experiment_name : str
    parent_run_id : str | None
    learning_rate : float = 0.001
    run_id : UUID = Field(default_factory = uuid4)
    metrics : dict[str,float] = Field(default_factory = dict)


run1 = ExperimentRun(experiment_name = "Abc" , parent_run_id = None )

run2 = ExperimentRun(experiment_name = "xyz" , parent_run_id = "mno")

run1.metrics["abc"] = 200
print(run1)
print(run2)

print()
from pydantic import BaseModel,Field,ValidationError
from decimal import Decimal

class TrainingPydantic(BaseModel):
    id : int = Field(gt=0 , lt=100)
    batch_size : int = Field(gt=0 , multiple_of = 8)
    learning_rate : float = Field(gt=0 , lt = 2, allow_inf_nan = False)
    budget_used : Decimal = Field(gt=0, max_digits=8 , decimal_places = 2)

t = TrainingPydantic(id = 51,batch_size = 16 , learning_rate = 1.5, budget_used = 5555.66)
print(t)
print()
try:
    t1 = TrainingPydantic(id = 51,batch_size = 32 , learning_rate = 1.5, budget_used = 5555.66)
    print(t1)
except ValidationError as e:
    for err in e.errors():
        print(err['loc'],"    ",err['msg'])


from pydantic import BaseModel,ValidationError,StringConstraints
from typing import Annotated

stringname = Annotated[str,StringConstraints(min_length = 1,strip_whitespace = True,to_upper = True)]
checkroll_no = Annotated[str , StringConstraints(strip_whitespace = True, pattern = r"^[A-Z]{2}-\d{3}$")]

class BWT(BaseModel):
    name : stringname
    roll_no : checkroll_no

try:
    b = BWT(name="  Ganesh  ",roll_no="AB-124")
    print(b)
except ValidationError as e:
    for err in e.errors():
        print(f"{err['loc']} , {err['msg']}")

print()
print(" * " * 10)

from pydantic import BaseModel,Field,ValidationError,PositiveInt
from typing import Annotated

values = Annotated[float,Field(ge = 0.0 , le = 2.0 , allow_inf_nan = False)]

class NewClass(BaseModel):
    request_id : PositiveInt
    class_prob: list[values] = Field(min_length = 2 , max_length = 10)
    embedding : list[values] = Field(min_length = 2 , max_length = 4, repr = False)


n = NewClass(request_id = 101, class_prob = [0.1,1.1,1.8], embedding = [1.1,1.2,1.3])
print(n)
print(n.embedding)

try:
    nn = NewClass(request_id = 222 , class_prob = [1.2,1.6,1.3], embedding = [1.0,1.9,1.2])
    print(nn)
    print(nn.embedding)
except ValidationError as e:
    for err in e.errors():
        print(f"{err['loc']} , {err['msg']}")

print()
print()

from pydantic import BaseModel,ValidationError,Field

class ABC(BaseModel):
    user : int = Field(strict = True, frozen = True)
    value : int


a = ABC(user = 10, value = 10)

print(a)

print(a)

print()
print()

from pydantic import BaseModel,Field

class X(BaseModel):
    var : str
    value : int = Field(exclude = True)


x = X(var = "aabb", value = 50)
print(x)
print(x.model_dump())
print(x.model_dump_json())
