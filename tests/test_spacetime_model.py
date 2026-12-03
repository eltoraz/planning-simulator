import json

from simulator.spacetime_model import Location, _default_name, _default_coordinates, _default_description

_name = 'New York, New York'
_lat = 40.7126
_lon = -74.0131
_alt = 0.0
coords = f'({_lat},{_lon},{_alt})'

def get_location() -> Location:
    return Location(_name, coords)

def test_coords():
    location = get_location()
    assert (_lat, _lon) == location.coords()

def test_str_tuple():
    location = get_location()
    assert coords == location.str_tuple()

def test_move_lat():
    location = get_location()
    new_lat = 50.7126
    new_location = location.move_to(lat=new_lat)
    assert f'({new_lat},{_lon},{_alt})' == new_location.str_tuple()

def test_move_lon():
    location = get_location()
    new_lon = -84.0131
    new_location = location.move_to(lon=new_lon)
    assert f'({_lat},{new_lon},{_alt})' == new_location.str_tuple()

def test_move_alt():
    location = get_location()
    new_alt = 10.0
    new_location = location.move_to(alt=new_alt)
    assert f'({_lat},{_lon},{new_alt})' == new_location.str_tuple()

def test_move_all():
    location = get_location()
    new_name = 'Moved'
    new_lat = 50.7126
    new_lon = -84.0131
    new_alt = 10.0
    new_location = location.move_to(name=new_name, lat=new_lat,lon=new_lon,alt=new_alt)

    # assert old location hasn't changed
    assert coords == location.str_tuple()
    assert _name == location.name

    assert f'({new_lat},{new_lon},{new_alt})' == new_location.str_tuple()
    assert new_name == new_location.name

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

    assert _default_name == parsed_location.name
    assert _default_coordinates == parsed_location.str_tuple()
    assert _default_description == parsed_location.description
