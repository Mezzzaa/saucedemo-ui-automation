from dataclasses import dataclass


@dataclass(frozen=True)
class CheckoutInfo:
    first_name: str = ""
    last_name: str = ""
    postal_code: str = ""


DEFAULT_CHECKOUT_INFO = CheckoutInfo(
    first_name="Mirza",
    last_name="QA",
    postal_code="50450",
)
