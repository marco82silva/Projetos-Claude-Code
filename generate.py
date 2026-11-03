import replicate
from dotenv import load_dotenv
import os

load_dotenv()  # reads .env

output = replicate.run(
    "black-forest-labs/flux-schnell",
    input={
        "prompt": "a beautiful sunset over mountains, photorealistic",
        "num_outputs": 1
    }
)
print("Image URL:", output[0])
