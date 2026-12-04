import math
import pytest
from datetime import datetime, timedelta, timezone

from simulator.config import PlanSettings, DEFAULT_OUTPUT_FILE, DEFAULT_OPERATION_NAME, DEFAULT_START_OFFSET, DEFAULT_ENVIRONMENT_FACTORS

@pytest.fixture
def first_id() -> int:
    return 10

@pytest.fixture
def start_time() -> datetime:
    return datetime(2026, 10, 2)

def test_defaults():
    settings = PlanSettings()

    today = datetime.today()
    expected_start = datetime(today.year, today.month, today.day, tzinfo=timezone.utc) + DEFAULT_START_OFFSET

    assert DEFAULT_OUTPUT_FILE == settings.output_file
    assert DEFAULT_OPERATION_NAME == settings.operation_name
    assert 1 == settings.operation_id
    assert not settings.auto_number_id
    assert DEFAULT_OPERATION_NAME == settings.operation_description
    assert expected_start == settings.start_datetime
    assert 1.0 == settings.scoot_distance
    assert 0.0 == settings.scoot_heading
    assert DEFAULT_ENVIRONMENT_FACTORS == settings.get_environment_factors(expected_start)

def test_invalid_options():
    settings = PlanSettings(output_file='')
    assert DEFAULT_OUTPUT_FILE == settings.output_file

def test_custom(first_id, start_time: datetime):
    output_file = 'output/test_plan_{}.json'
    operation_name = 'Test Operation'
    description = 'Test Operation Description'
    scoot_distance = 2.0
    scoot_heading = 90.0
    environment_factors = {
        'terrain': 'SWAMP',
        'weather': 'RAIN'
    }
    settings = PlanSettings(
        output_file=output_file,
        operation_name=operation_name,
        operation_id=first_id,
        auto_number_id=True,
        operation_description=description,
        start_datetime=start_time.isoformat(),
        scoot_distance=scoot_distance,
        scoot_heading=scoot_heading,
        environment_factors=environment_factors
    )

    assert output_file == settings.output_file
    assert operation_name == settings.operation_name
    assert first_id == settings.operation_id
    assert settings.auto_number_id
    assert description == settings.operation_description
    assert start_time == settings.start_datetime
    assert scoot_distance == settings.scoot_distance
    assert math.radians(scoot_heading) == settings.scoot_heading
    assert environment_factors == settings.get_environment_factors(start_time)

def test_auto_number(first_id):
    settings = PlanSettings(operation_id=first_id, auto_number_id=True)
    # first id is reserved for top-level plan element
    assert settings.next_id() == first_id + 1
    assert settings.next_id() == first_id + 2

def test_auto_number_disabled(first_id):
    settings = PlanSettings(operation_id=first_id, auto_number_id=False)
    with pytest.raises(RuntimeError) as excinfo:
        settings.next_id()
    assert 'not enabled' in str(excinfo.value)

def test_time_series_environment_factors(start_time: datetime):
    next_time = start_time + timedelta(hours=6)
    plains = {
        'terrain': 'PLAINS',
        'weather': 'SNOW'
    }
    mountain = {
        'terrain': 'MOUNTAIN',
        'weather': 'WIND'
    }
    environment_factors = {
        start_time.isoformat(): plains,
        next_time.isoformat(): mountain
    }
    settings = PlanSettings(
        start_datetime=start_time.isoformat(),
        time_series_environment_factors=environment_factors
    )

    # cases:
    # - before start should return empty dict
    # - defined entries should return their assigned dict
    # - timestamps between entries should return the dict immediately prior
    # - timestamps after the end should return the last dict
    assert {} == settings.get_environment_factors(start_time - timedelta(hours=6))
    assert plains == settings.get_environment_factors(start_time)
    assert plains == settings.get_environment_factors(start_time + timedelta(hours=3))
    assert mountain == settings.get_environment_factors(next_time)
    assert mountain == settings.get_environment_factors(next_time + timedelta(hours=6))
