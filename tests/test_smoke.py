from src.models.auth_model import AuthApiResponse
from src.models.create_booking_model import CreateBookingResponse
from src.models.get_booking_model import GetBookingResponse


def test_smk_01_health_check(create_client):
    response = create_client.ping()
    assert response.status_code == 201
    assert response.text == "Created"


def test_smk_02_get_auth_token(create_client, settings):
    response = create_client.auth(
        {"username": settings.auth_username, "password": settings.auth_password}
    )
    assert response.status_code == 200
    token = AuthApiResponse.model_validate_json(response.text).token
    assert token


def test_smk_03_create_booking(create_client, booking_payload, auth_headers):
    response_create_booking = create_client.create_booking(booking_payload)
    assert response_create_booking.status_code == 200
    assert response_create_booking.json()["booking"] == booking_payload
    booking = CreateBookingResponse.model_validate_json(response_create_booking.text)
    response_get_booking = create_client.get_booking(booking.bookingid)
    assert response_get_booking.status_code == 200
    GetBookingResponse.model_validate_json(response_get_booking.text)
    assert response_get_booking.json() == booking_payload
