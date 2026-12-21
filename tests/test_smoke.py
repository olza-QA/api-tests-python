
def test_smk_01_health_check(create_client):
    response = create_client.ping()
    assert response.status_code==201
    assert response.text=="Created"
