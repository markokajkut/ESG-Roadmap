from enum import Enum

class EsgTheme(Enum):
    """Enum representing ESG roadmap target themes"""
    CARBON = "carbon"
    RENEWABLES = "renewables"
    SUPPLIERS = "suppliers"
    WATER = "water"
    WASTE = "waste"
    GENDER = "gender"
    
    @classmethod
    def from_string(cls, value: str) -> "EsgTheme":
        try:
            return cls(value.lower())
        except ValueError:
            raise ValueError(f"Invalid ESG target: {value}. Must be one of: {[e.value for e in cls]}")