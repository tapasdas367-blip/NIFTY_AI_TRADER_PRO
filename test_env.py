from dotenv import load_dotenv
from pathlib import Path
import os

# Load the .env file from the project folder
env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

print("ENV FILE:", env_path)
print("ENV EXISTS:", env_path.exists())
print("API KEY FOUND:", bool(os.getenv("UPSTOX_API_KEY")))
print("ACCESS TOKEN FOUND:", bool(os.getenv("UPSTOX_ACCESS_TOKEN")))