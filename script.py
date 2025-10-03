import math
import os
import sys

import requests

print(os.name, math.pi)


print(sys.executable)


r = requests.get("https://coreyms.com")
print(r.status_code)
