from pydantic import BaseModel,Field
from datetime import datetime,UTC
from uuid import UUID,uuid4

class BadExample(BaseModel):
    created_at : datetime = datetime.now(UTC)
    request_id : UUID = uuid4

b1 = BadExample()
b2 = BadExample()

print(b1)
print(b2)


print("*" * 50)

from pydantic import BaseModel,Field
from datetime import datetime,UTC
from uuid import UUID,uuid4

class GoodExample(BaseModel):
    created_at : datetime = Field(default_factory = lambda : datetime.now(UTC))
    request_at : UUID = Field(default_factory = uuid4)

g1 = GoodExample()
g2 = GoodExample()

print(g1)
print(g2)

print("*" * 50)

from pydantic import BaseModel,Field
from uuid import UUID,uuid4
from datetime import datetime

class LLMChatRequest(BaseModel):
    prompt : str

    model : str = "gpt-4o-mini"
    temperature : float = 0.7
    max_tokens : int | None = None

    system_prompt : str | None = None
    stop_sequence : list[str] = Field(default_factory = list)

    trace_id : UUID = Field(default_factory = uuid4)
    created_at : datetime = Field(default_factory = lambda : datetime.now(UTC))

req = LLMChatRequest(prompt = "Hi how are you")
print(req)

req.stop_sequence.append("Hello Ganesh")
print(req)


print("+" * 50)
class prompt(BaseModel):
    text : str = Field(description = "Text in str format")
    user_id : str = Field(...,description = "User id format")
    value : str | None = None

p = prompt(user_id = "aaa",text = "bbb")
print(p)

from pydantic import ValidationError
print("*" * 50)
class validateval(BaseModel):
    value : int = Field(default = "gg" ,validate_default = True)

try:
    v = validateval()
    print(v)
except ValidationError as e:
    print(e.errors()[0]["msg"])

print()

class sample(BaseModel):
    var : str
    value : int = 1
    attritute : str = Field(default_factory = lambda x : f"{x["var"]}:{x["value"]}")

s = sample(var = "abc")
print(s)