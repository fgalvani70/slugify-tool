from slugify import slugify


def test_basic():
    assert slugify("Hello World") == "hello-world"


def test_multiple_spaces():
    assert slugify("Hello   World") == "hello-world"


def test_punctuation():
    assert slugify("Coffee, Tea & Cake!") == "coffee-tea-cake"


def test_empty_string():
    assert slugify("") == ""
