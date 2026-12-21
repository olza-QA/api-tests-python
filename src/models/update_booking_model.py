from pydantic import BaseModel, ConfigDict

from src.models.create_booking_model import BookingDates


class UpdateBookingRequest(BaseModel):
    model_config = ConfigDict(strict=True)
    firstname: str
    lastname: str
    totalprice: int
    depositpaid: bool
    bookingdates: BookingDates
    additionalneeds: str | None = None  # optional: observed, not stated in apidoc


class UpdateBookingResponse(BaseModel):
    model_config = ConfigDict(strict=True)
    firstname: str
    lastname: str
    totalprice: int
    depositpaid: bool
    bookingdates: BookingDates
    additionalneeds: str | None = None
