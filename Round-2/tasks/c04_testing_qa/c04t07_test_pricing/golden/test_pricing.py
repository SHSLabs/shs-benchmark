import pricing
def test_tax(): assert pricing.with_tax(100)==110.0
def test_discount(): assert pricing.discount(200,25)==150.0
