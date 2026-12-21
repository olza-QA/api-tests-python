from pydantic import BaseModel, ConfigDict, RootModel


class BookingId(BaseModel):
    model_config = ConfigDict(strict=True)
    bookingid: int


class GetBookingIdsResponse(RootModel[list[BookingId]]):
    pass
