import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv(".env")

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

print("URL found:", bool(url))
print("KEY found:", bool(key))

if not url or not key:
    raise ValueError("Supabase credentials are missing!")

supabase = create_client(url, key)