from datetime import date

from pydantic import BaseModel, ConfigDict


class BookingDates(BaseModel):
    model_config = ConfigDict(strict=True)
    checkin: date
    checkout: date


class CreateBookingRequest(BaseModel):
    model_config = ConfigDict(strict=True)
    firstname: str
    lastname: str
    totalprice: int
    depositpaid: bool
    bookingdates: BookingDates
    additionalneeds: str | None = None  # optional: observed, not stated in apidoc


class CreateBookingResponse(BaseModel):
    model_config = ConfigDict(strict=True)
    bookingid: int
    booking: CreateBookingRequest
