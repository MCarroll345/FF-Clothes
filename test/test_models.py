from bson import ObjectId
from app.models import ItemClass, item_return, all_items
from test.conftest import FAKE_ITEM, FAKE_OID


def test_item_return_maps_fields():
    result = item_return(FAKE_ITEM)
    assert result["id"] == str(FAKE_OID)
    assert result["name"] == "Test Shirt"
    assert result["brand"] == "TestBrand"
    assert result["light"] == 1
    assert result["casual"] == 1
    assert result["img_url"] == "http://example.com/img.jpg"


def test_item_return_all_keys():
    result = item_return(FAKE_ITEM)
    expected_keys = {
        "id", "name", "brand", "light", "dark", "bright", "warm", "cool",
        "fancy", "casual", "business", "evening", "minimalist", "vintage",
        "modern", "floral", "colourful", "img_url",
    }
    assert set(result.keys()) == expected_keys


def test_all_items_returns_list():
    result = all_items([FAKE_ITEM, FAKE_ITEM])
    assert len(result) == 2
    assert result[0]["name"] == "Test Shirt"


def test_all_items_empty():
    assert all_items([]) == []


def test_item_class_valid():
    item = ItemClass(name="Jacket", brand="Nike", img_url="http://x.com/j.jpg")
    assert item.name == "Jacket"
    assert item.light is None


def test_item_class_with_attributes():
    item = ItemClass(name="Dress", brand="Zara", light=1, dark=0, img_url="http://x.com/d.jpg")
    assert item.light == 1
    assert item.dark == 0


def test_item_class_missing_required_fields():
    import pytest
    with pytest.raises(Exception):
        ItemClass(name="NoUrl", brand="X")
