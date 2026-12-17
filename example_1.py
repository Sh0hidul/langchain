from model_setup import model

response=model.invoke(
	"Explain redix sort algorithm in three simple sentences"
)
print(response.content)