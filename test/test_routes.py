import pytest
from unittest.mock import patch, MagicMock
from bson import ObjectId
from test.conftest import FAKE_ITEM, FAKE_OID

FAKE_ID = str(FAKE_OID)


# ── /health ────────────────────────────────────────────────────────────────────

def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


# ── /{cloth}/get ───────────────────────────────────────────────────────────────

def test_get_all_returns_list(client, mock_db):
    r = client.get("/shirts/get")
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    assert data[0]["name"] == "Test Shirt"


def test_get_all_db_error(client, mock_db):
    mock_db.__getitem__.side_effect = Exception("db down")
    r = client.get("/shirts/get")
    assert r.status_code == 500
    mock_db.__getitem__.side_effect = None


# ── /{cloth}/create ────────────────────────────────────────────────────────────

def test_create_item_success(client, mock_db):
    mock_db.__getitem__.side_effect = None
    collection = MagicMock()
    collection.insert_one.return_value = MagicMock(inserted_id=FAKE_OID)
    mock_db.__getitem__.return_value = collection

    payload = {
        "name": "New Shirt", "brand": "Adidas",
        "light": 1, "dark": 0, "bright": 1, "warm": 0, "cool": 1,
        "fancy": 0, "casual": 1, "business": 0, "evening": 0,
        "minimalist": 1, "vintage": 0, "modern": 1, "floral": 0,
        "colourful": 1, "img_url": "http://example.com/new.jpg",
    }
    r = client.post("/shirts/create", json=payload)
    assert r.status_code == 200
    assert r.json()["id"] == FAKE_ID


def test_create_item_db_error(client, mock_db):
    collection = MagicMock()
    collection.insert_one.side_effect = Exception("insert failed")
    mock_db.__getitem__.return_value = collection

    payload = {
        "name": "Fail Shirt", "brand": "X",
        "img_url": "http://example.com/f.jpg",
    }
    r = client.post("/shirts/create", json=payload)
    assert r.status_code == 500


def test_create_item_missing_fields(client):
    r = client.post("/shirts/create", json={"name": "No brand"})
    assert r.status_code == 422


# ── /geto/{iid} ───────────────────────────────────────────────────────────────

def test_get_item_found(client, mock_db):
    collection = MagicMock()
    collection.find_one.return_value = FAKE_ITEM
    mock_db.__getitem__.return_value = collection
    mock_db.list_collection_names.return_value = ["shirts"]

    r = client.get(f"/geto/{FAKE_ID}")
    assert r.status_code == 200
    assert r.json()["id"] == FAKE_ID


def test_get_item_not_found(client, mock_db):
    collection = MagicMock()
    collection.find_one.return_value = None
    mock_db.__getitem__.return_value = collection
    mock_db.list_collection_names.return_value = ["shirts"]

    r = client.get(f"/geto/{FAKE_ID}")
    assert r.status_code == 404


def test_get_item_invalid_id(client):
    r = client.get("/geto/not-a-valid-id")
    assert r.status_code == 500


def test_get_item_db_error(client, mock_db):
    mock_db.list_collection_names.side_effect = Exception("conn error")
    r = client.get(f"/geto/{FAKE_ID}")
    assert r.status_code == 500
    mock_db.list_collection_names.side_effect = None


# ── /{cloth}/geto/{id} ────────────────────────────────────────────────────────

def test_get_item_id_returns_list(client, mock_db):
    mock_db.list_collection_names.return_value = ["shirts"]
    collection = MagicMock()
    collection.find.return_value = []
    mock_db.__getitem__.return_value = collection

    r = client.get("/shirts/geto/somevalue")
    assert r.status_code == 200
    assert isinstance(r.json(), list)


def test_get_item_id_db_error(client, mock_db):
    collection = MagicMock()
    collection.find.side_effect = Exception("find failed")
    mock_db.__getitem__.return_value = collection

    r = client.get("/shirts/geto/somevalue")
    assert r.status_code == 500
    collection.find.side_effect = None
