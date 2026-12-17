from model_setup import model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

prompt = ChatPromptTemplate.from_messages([
	("system", "Teach beginners using simple English"),
	("human","Explain {topic} using a {analogy} analogy." )	
])
chain = prompt | model | StrOutputParser()
answer = chain.invoke({
	"topic": "database indexing",
	"analogy": "book"
})
print(answer)