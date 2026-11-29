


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
    t1 = TrainingPydantic(id = 510,batch_size = 15 , learning_rate = 5.5, budget_used = 5555.66)
    print(t1)
except ValidationError as e:
    for err in e.errors():
        print(err['loc'],"    ",err['msg'])