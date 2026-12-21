import httpx
from httpx import Response


class RestfulBooker:
    def __init__(self, base_url: str, timeout: int = 30):
        self.client = httpx.Client(base_url=base_url, timeout=timeout)

    def auth(self, data: dict) -> Response:
        return self.client.post("/auth", json=data)

    def get_booking_ids(self) -> Response:
        return self.client.get("/booking")

    def get_booking(self, booking_id: int | str) -> Response:
        # str allowed for negative tests (NEG-06)
        return self.client.get(f"/booking/{booking_id}")

    def create_booking(self, data: dict) -> Response:
        return self.client.post("/booking", json=data)

    def update_booking(
        self, data: dict, booking_id: int | str, headers: dict | None = None
    ) -> Response:
        # str allowed for negative tests (NEG-06)
        return self.client.put(f"/booking/{booking_id}", json=data, headers=headers)

    def partial_update_booking(
        self, data: dict, booking_id: int | str, headers: dict | None = None
    ) -> Response:
        # str allowed for negative tests (NEG-06)
        return self.client.patch(f"/booking/{booking_id}", json=data, headers=headers)

    def delete_booking(self, booking_id: int | str, headers: dict | None = None) -> Response:
        # str allowed for negative tests (NEG-06)
        return self.client.delete(f"/booking/{booking_id}", headers=headers)

    def ping(self) -> Response:
        return self.client.get("/ping")

    def close(self) -> None:
        self.client.close()
