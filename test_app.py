import os, pytest
os.environ["DB"] = ":memory:"
import app

def test_guardrails_and_confirmation():
    app.R["r"] = dict(id="r", name="T", city="x", cuisine="", rating=4, lat=0, lng=0, raw={})
    base = dict(restaurant_id="r", name="n", veg=True, egg=False, jain=True, spice="", price=100, prep=10, rating=4)
    app.D["ok"] = dict(base, id="ok", allergens=[]); app.D["nut"] = dict(base, id="nut", allergens=["peanuts"])
    u = dict(id="u", diet="veg", allergens=["peanut"], city="x", budget=500)
    with pytest.raises(app.Err): app.add_to_cart(u, "nut")
    with pytest.raises(app.Err): app.place_order(u, "fake")
    app.add_to_cart(u, "ok"); c = app.preview_order(u)["confirmation_id"]
    app.add_to_cart(u, "ok", 2)
    with pytest.raises(app.Err): app.place_order(u, c)  # cart changed
    c = app.preview_order(u)["confirmation_id"]
    assert app.place_order(u, c)["status"] == "PLACED"
