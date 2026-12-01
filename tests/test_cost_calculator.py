
from src.cost_calculator import (
    calculate_shutdown_savings,
    calculate_rightsizing_savings,
    calculate_annual_savings,
    calculate_savings_percentage
)


def test_shutdown_savings_when_approved():

    assert calculate_shutdown_savings(100, approved=True) == 100


def test_shutdown_savings_when_not_approved():

    assert calculate_shutdown_savings(100, approved=False) == 0


def test_rightsizing_savings():

    assert calculate_rightsizing_savings(180, 110) == 70


def test_annual_savings():

    assert calculate_annual_savings(70) == 840


def test_savings_percentage():

    assert calculate_savings_percentage(1000, 200) == 20
