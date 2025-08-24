import os
from dotenv import load_dotenv

load_dotenv()

SERP_API_KEY = os.getenv("SERP_API_KEY")
ABSTRACT_GEO_API_KEY = os.getenv("ABSTRACT_GEO_API_KEY")
#SOCIAL_SEARCHER_API_KEY = os.getenv("SOCIAL_SEARCHER_API_KEY")

RESET = "\033[0m"
GREEN = "\033[1;32m"
RED = "\033[1;31m"
YELLOW = "\033[1;33m"
BLUE = "\033[1;36m"
