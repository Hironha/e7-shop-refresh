from src.result import Error, Ok

# def test_ok():
#     result = Ok("Test")
#     assert Ok.is_ok(result)


def test_error():
    result = Error("Test")
    assert Error.is_error(result)
