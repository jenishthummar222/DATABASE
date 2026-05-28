
"""
\d : for digit value

\D non digit value.
"""

import re

data = "python programming score is 89"
result = re.findall(r"\D",data)
print(result)
print("".join(result))