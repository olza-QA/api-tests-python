import pytest
from faker import Faker

from src.api_client.restful_booker_api import RestfulBooker
from src.config import load_settings
from src.models.auth_model import AuthApiResponse
from src.models.create_booking_model import CreateBookingResponse

fake = Faker()


@pytest.fixture(scope="session")
def settings():
    return load_settings()


@pytest.fixture(scope="session")
def create_client(settings):
    client = RestfulBooker(base_url=settings.base_url)
    yield client
    client.close()


@pytest.fixture(scope="session")
def get_token(settings, create_client):
    response = create_client.auth(
        {"username": settings.auth_username, "password": settings.auth_password}
    )
    return AuthApiResponse.model_validate_json(response.text).token


@pytest.fixture(scope="session")
def auth_headers(get_token):
    return {"Cookie": f"token={get_token}"}


@pytest.fixture
def booking_payload():
    return {
        "firstname": f"{fake.first_name()}_test",
        "lastname": f"{fake.last_name()}_test",
        "totalprice": 12,
        "depositpaid": True,
        "bookingdates": {"checkin": "2026-12-01", "checkout": "2026-12-05"},
        "additionalneeds": "Breakfast",
    }


@pytest.fixture
def created_booking(create_client, booking_payload, auth_headers):
    response = create_client.create_booking(booking_payload)
    booking = CreateBookingResponse.model_validate_json(response.text)
    yield booking
    create_client.delete_booking(booking.bookingid, headers=auth_headers)


@pytest.fixture
def booking_id(created_booking):
    return created_booking.bookingid
