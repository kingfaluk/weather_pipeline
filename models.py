class InvalidTemperatureError(ValueError):
    """Raised when a temperature reading is not numeric."""


class Sensor:
    """Base model for a sensor installed at a specific location."""

    def __init__(self, sensor_id, location):
        self._sensor_id = sensor_id
        self._location = location

    @property
    def sensor_id(self):
        return self._sensor_id

    @property
    def location(self):
        return self._location


class TemperatureSensor(Sensor):
    """Sensor that records numeric temperature readings."""

    def __init__(self, sensor_id, location):
        super().__init__(sensor_id, location)
        self._last_temperature = None

    @property
    def last_temperature(self):
        return self._last_temperature

    def record_temperature(self, value):
        """Validate and record a temperature reading."""
        try:
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise TypeError("temperature must be an integer or float")
        except TypeError as exc:
            raise InvalidTemperatureError(
                f"Invalid temperature value: {value!r}"
            ) from exc

        self._last_temperature = value
        return value
