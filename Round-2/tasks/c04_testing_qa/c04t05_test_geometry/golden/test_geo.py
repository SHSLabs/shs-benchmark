import geo
def test_circle(): assert abs(geo.circle_area(1)-3.14159)<0.001
def test_rect(): assert geo.rect_area(3,4)==12
def test_perim(): assert geo.square_perimeter(5)==20
