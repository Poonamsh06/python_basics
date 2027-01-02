from pydantic import BaseModel
from typing import List,Optional
class Comment(BaseModel):
    id: int
    content :str
    replies : Optional[List['Comment']] = None
    
Comment.model_rebuild()

comment = Comment(
    id = 101,
    content = 'First Comment',
    replies= [Comment( id = 102, content = 'First reply',
       replies=[Comment( id = 103, content = '2nd Reply',)]
)
])


print(comment)