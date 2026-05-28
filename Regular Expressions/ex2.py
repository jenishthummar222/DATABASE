import re

data = "ram is 26 year old , jay is 15 years old, ramesh is 45 years old."

print(data)
result = re.findall(r"\d+",data)
print(result)