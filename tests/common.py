"""Home Assistant test helpers from whichever test package is installed."""

try:
    from pytest_homeassistant.common import MockConfigEntry
except ImportError:  # Python 3.13 runs keep the older pytest-homeassistant-custom-component.
    from pytest_homeassistant_custom_component.common import MockConfigEntry

__all__ = ["MockConfigEntry"]
