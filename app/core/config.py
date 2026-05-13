from dataclasses import dataclass
from dotenv import load_dotenv
import os

load_dotenv()

@dataclass
class AppSettings:
    business_name: str = os.getenv("BUSINESS_NAME", "AXIS 3D")
    default_tax: float = float(os.getenv("DEFAULT_TAX", "0.16"))
    quote_prefix: str = os.getenv("QUOTE_PREFIX", "AX")
    order_prefix: str = os.getenv("ORDER_PREFIX", "OT")
    quote_initial: int = int(os.getenv("QUOTE_INITIAL", "150"))
    order_initial: int = int(os.getenv("ORDER_INITIAL", "1"))
