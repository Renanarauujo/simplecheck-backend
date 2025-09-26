from dataclasses import dataclass
from datetime import datetime

@dataclass
class Todo:
    id: int
    content: str
    finish: int
    created_in: datetime
    due_date: datetime
