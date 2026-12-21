from pydantic import BaseModel, ConfigDict

from src.models.create_booking_model import BookingDates


class PartialUpdateBookingRequest(BaseModel):
    model_config = ConfigDict(strict=True)
    firstname: str | None = None
    lastname: str | None = None
    totalprice: int | None = None
    depositpaid: bool | None = None
    bookingdates: BookingDates | None = None
    additionalneeds: str | None = None


class PartialUpdateBookingResponse(BaseModel):
    model_config = ConfigDict(strict=True)
    firstname: str
    lastname: str
    totalprice: int
    depositpaid: bool
    bookingdates: BookingDates
    additionalneeds: str | None = None
