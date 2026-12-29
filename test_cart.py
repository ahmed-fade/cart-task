import pytest

from cart import cart_total


def items(*pairs):
    return [{"price": price, "qty": qty} for price, qty in pairs]


def case(tc_id, pairs, coupon, expected):
    return pytest.param(pairs, coupon, expected, id=tc_id)


@pytest.mark.parametrize("pairs, coupon, expected", [
    case("TC01", [(12.50, 2), (3.25, 4)], None, 43.00),
    case("TC02", [(0.10, 3)], None, 5.30),
    case("TC03", [(0.00, 1)], None, 5.00),
    case("TC09", [(99.99, 1)], None, 99.99),
    case("TC10", [(100.00, 1)], None, 90.00),
    case("TC11", [(60.00, 2)], None, 108.00),
    case("TC12", [(100.00, 1)], "SAVE20", 70.00),
    case("TC13", [(49.99, 1)], "SAVE20", 54.99),
    case("TC14", [(50.00, 1)], "SAVE20", 35.00),
    case("TC15", [(80.00, 1)], "save20", 60.00),
    case("TC16", [(80.00, 1)], "SaVe20", 60.00),
    case("TC19", [(80.00, 1)], None, 80.00),
    case("TC20", [(49.99, 1)], None, 54.99),
    case("TC21", [(50.00, 1)], None, 50.00),
    case("TC22", [(69.99, 1)], "SAVE20", 54.99),
    case("TC23", [(70.00, 1)], "SAVE20", 50.00),
    case("TC24", [], None, 0.00),
    case("TC25", [], "SAVE20", 0.00),
])
def test_total(pairs, coupon, expected):
    result = cart_total(items(*pairs), coupon=coupon)
    assert result == pytest.approx(expected, abs=0.001)


@pytest.mark.parametrize("pairs, coupon", [
    pytest.param([(10.00, 0)], None, id="TC04"),
    pytest.param([(10.00, -1)], None, id="TC05"),
    pytest.param([(10.00, 1.5)], None, id="TC06"),
    pytest.param([(-0.01, 1)], None, id="TC07"),
    pytest.param([(10.00, 1), (5.00, 0)], None, id="TC08"),
    pytest.param([(80.00, 1)], "SAVE10", id="TC17"),
    pytest.param([(10.00, 1)], "BOGUS", id="TC18"),
])
def test_value_error(pairs, coupon):
    with pytest.raises(ValueError):
        cart_total(items(*pairs), coupon=coupon)


def test_float_boundaries():
    assert cart_total(items((30.90, 1), (33.30, 1), (35.80, 1))) == 90.00
    assert cart_total(items((0.05, 1), (33.30, 1), (16.65, 1))) == 50.00
    assert cart_total(items((28.74, 1), (33.30, 1), (7.96, 1)), "SAVE20") == 50.00