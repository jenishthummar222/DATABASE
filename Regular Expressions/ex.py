import re
data = "my contact number is 9874563210 and my subject is python"

result = re.search(r"\d+",data)

print(result)
print(result.group())
