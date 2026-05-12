import pytest
import re
import numpy as np

# Extracted from the notebook logic for testing
def calculate_duration_months(duration_str):
    if not isinstance(duration_str, str):
        return np.nan

    years = 0
    months = 0

    # Find years
    year_match = re.search(r'(\d+)\s+yrs?', duration_str, re.IGNORECASE)
    if year_match:
        years = int(year_match.group(1))

    # Find months
    month_match = re.search(r'(\d+)\s+mos?', duration_str, re.IGNORECASE)
    if month_match:
        months = int(month_match.group(1))

    return (years * 12) + months

def parse_string_to_object(text):
    import ast
    if not isinstance(text, str): 
        return None
    try: 
        return ast.literal_eval(text)
    except (ValueError, SyntaxError): 
        return None

def test_calculate_duration_months_years_and_months():
    assert calculate_duration_months("2 yrs 3 mos") == 27
    assert calculate_duration_months("1 yr 1 mo") == 13
    assert calculate_duration_months("5 yrs") == 60
    assert calculate_duration_months("10 mos") == 10

def test_calculate_duration_months_invalid():
    assert np.isnan(calculate_duration_months(None))
    assert np.isnan(calculate_duration_months(123))

def test_parse_string_to_object():
    assert parse_string_to_object("{'Python': 'Expert', 'Java': 'Beginner'}") == {'Python': 'Expert', 'Java': 'Beginner'}
    assert parse_string_to_object("['Skill1', 'Skill2']") == ['Skill1', 'Skill2']
    assert parse_string_to_object("invalid string") is None
    assert parse_string_to_object(None) is None
