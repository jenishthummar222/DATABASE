import re

data = "my Programming Languge.."

result = re.findall(r"\w",data)
print(result)
print("".join(result))