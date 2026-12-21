from pydantic import BaseModel, ConfigDict

from src.models.create_booking_model import BookingDates


class GetBookingResponse(BaseModel):
    model_config = ConfigDict(strict=True)
    firstname: str
    lastname: str
    totalprice: int
    depositpaid: bool
    bookingdates: BookingDates
    additionalneeds: str | None = None  # optional: observed, not stated in apidoc
