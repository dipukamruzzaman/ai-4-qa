def test_addition():
    assert 1 + 1 == 2

def test_string():
    assert "qa" in "ai-4-qa"

def test_list():
    features = ["login", "checkout", "search"]
    assert len(features) == 3