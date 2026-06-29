import os
from dotenv import load_dotenv

load_dotenv()

print(os.getenv("UPSTOX_ACCESS_TOKEN"))