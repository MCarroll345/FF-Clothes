import pytest
from unittest.mock import MagicMock, patch
from bson import ObjectId

FAKE_OID = ObjectId("69b6c180493b02975ed0b85e")

FAKE_ITEM = {
    "_id": FAKE_OID,
    "name": "Test Shirt",
    "brand": "TestBrand",
    "light": 1, "dark": 0, "bright": 1, "warm": 0, "cool": 1,
    "fancy": 0, "casual": 1, "business": 0, "evening": 0,
    "minimalist": 1, "vintage": 0, "modern": 1, "floral": 0,
    "colourful": 1, "img_url": "http://example.com/img.jpg",
}

@pytest.fixture(scope="session")
def mock_db():
    db = MagicMock()
    db.list_collection_names.return_value = ["shirts", "trousers"]
    collection = MagicMock()
    collection.find.return_value = [FAKE_ITEM]
    collection.find_one.return_value = FAKE_ITEM
    collection.insert_one.return_value = MagicMock(inserted_id=FAKE_OID)
    db.__getitem__.return_value = collection
    return db

@pytest.fixture(scope="session")
def client(mock_db):
    with patch("app.config.MongoClient") as mock_client:
        mock_client.return_value.__getitem__.return_value = mock_db
        import app.config as cfg
        cfg.db = mock_db

        from fastapi.testclient import TestClient
        from app.main import app
        yield TestClient(app)
