import json
import pytest

from simulator.spacetime_model import Location, DEFAULT_NAME, DEFAULT_COORDINATES, DEFAULT_DESCRIPTION

_name = 'New York, New York'
_lat = 40.7126
_lon = -74.0131
_alt = 0.0
coords = f'({_lat},{_lon},{_alt})'

@pytest.fixture
def base_location() -> Location:
    return Location(_name, coords)

def test_coords(base_location):
    assert (_lat, _lon) == base_location.coords()

def test_str_tuple(base_location):
    assert coords == base_location.str_tuple()

def test_move_lat(base_location):
    new_lat = 50.7126
    new_location = base_location.move_to(lat=new_lat)
    assert new_lat == pytest.approx(new_location.lat)
    assert _lon == pytest.approx(new_location.lon)
    assert _alt == pytest.approx(new_location.alt)

def test_move_lon(base_location):
    new_lon = -84.0131
    new_location = base_location.move_to(lon=new_lon)
    assert _lat == pytest.approx(new_location.lat)
    assert new_lon == pytest.approx(new_location.lon)
    assert _alt == pytest.approx(new_location.alt)

def test_move_alt(base_location):
    new_alt = 10.0
    new_location = base_location.move_to(alt=new_alt)
    assert _lat == pytest.approx(new_location.lat)
    assert _lon == pytest.approx(new_location.lon)
    assert new_alt == pytest.approx(new_location.alt)

def test_move_all(base_location):
    new_name = 'Moved'
    new_lat = 50.7126
    new_lon = -84.0131
    new_alt = 10.0
    new_location = base_location.move_to(name=new_name, lat=new_lat,lon=new_lon,alt=new_alt)

    # assert old location hasn't changed
    assert _name == base_location.name
    assert _lat == pytest.approx(base_location.lat)
    assert _lon == pytest.approx(base_location.lon)
    assert _alt == pytest.approx(base_location.alt)

    assert new_name == new_location.name
    assert new_lat == pytest.approx(new_location.lat)
    assert new_lon == pytest.approx(new_location.lon)
    assert new_alt == pytest.approx(new_location.alt)

def test_from_json_all_fields():
    description = "New York City"
    json_str = f'''{{
        "name": "{_name}",
        "coordinates": "{coords}",
        "description": "{description}"
    }}'''
    parsed_json = json.loads(json_str)
    parsed_location = Location.from_json(parsed_json)

    assert _name == parsed_location.name
    assert coords == parsed_location.str_tuple()
    assert description == parsed_location.description

def test_from_json_no_fields():
    json_str = '{}'
    parsed_json = json.loads(json_str)
    parsed_location = Location.from_json(parsed_json)

    assert DEFAULT_NAME == parsed_location.name
    assert DEFAULT_COORDINATES == parsed_location.str_tuple()
    assert DEFAULT_DESCRIPTION == parsed_location.description

