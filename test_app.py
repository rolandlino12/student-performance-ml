from app import app

def test_home():
    assert app.test_client().get('/').status_code == 200

def test_prediction():
    response = app.test_client().post('/', data={'math':75,'reading':80,'writing':85})
    assert response.status_code == 200
    assert b'Prediction:' in response.data

def test_invalid():
    assert app.test_client().post('/', data={'math':101,'reading':80,'writing':85}).status_code == 400

def test_missing():
    assert app.test_client().post('/', data={}).status_code == 400
