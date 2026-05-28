import re

data = "j.k@gmail.com"

result = re.findall(r"\w",data)

print(result)

result = re.findaall(r"\W",data)
print(result)