from tests.asserts import assert_equal, assert_status_code


def test_smk_01_health_check(create_client):
    response = create_client.ping()
    assert_status_code(response.status_code, 201)
    assert_equal(response.text, "Created", "body text")
