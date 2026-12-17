from pydantic import BaseModel, Field
from model_setup import model

class CourseNote(BaseModel):
	topic: str = Field(description="Main topic")
	minutes: int = Field(description="study time in minutes")
	action: str = Field(description="Next study action")
extract = model.with_structured_output(CourseNote)
result=extract.invoke(
	"Today I studied Langchain for 30 minutes."
	"Next I will build a small chatbot"
)
print(result.model_dump())