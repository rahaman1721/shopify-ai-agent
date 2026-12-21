"""Unit tests validating Gemini tool schemas in Shopify AI Agent."""
from app.tools.definitions import TOOL_DEFINITIONS


def test_tool_definitions_count_and_names():
    names = [tool["name"] for tool in TOOL_DEFINITIONS]
    assert len(names) == 5
    assert set(names) == {
        "search_products",
        "get_product_details",
        "check_order_status",
        "get_store_policy",
        "recommend_products",
    }


def test_order_status_requires_order_number_and_email():
    order_tool = next(
        t for t in TOOL_DEFINITIONS if t["name"] == "check_order_status"
    )
    required = order_tool["parameters"]["required"]
    assert "order_number" in required
    assert "email" in required
