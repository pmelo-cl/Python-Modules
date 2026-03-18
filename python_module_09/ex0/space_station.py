from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class SpaceStation(BaseModel):
    """Pydantic model for space station data validation."""

    station_id: str = Field(
        ...,
        min_length=3,
        max_length=10,
        description="Unique station identifier, 3-10 characters",
    )
    name: str = Field(
        ...,
        min_length=1,
        max_length=50,
        description="Station name, 1-50 characters",
    )
    crew_size: int = Field(
        ...,
        ge=1,
        le=20,
        description="Number of crew members, 1-20",
    )
    power_level: float = Field(
        ...,
        ge=0.0,
        le=100.0,
        description="Power level percentage, 0.0-100.0",
    )
    oxygen_level: float = Field(
        ...,
        ge=0.0,
        le=100.0,
        description="Oxygen level percentage, 0.0-100.0",
    )
    last_maintenance: datetime = Field(
        ...,
        description="DateTime of last maintenance",
    )
    is_operational: bool = Field(
        default=True,
        description="Whether the station is currently operational",
    )
    notes: Optional[str] = Field(
        default=None,
        max_length=200,
        description="Optional maintenance notes, max 200 characters",
    )


def main() -> None:
    print("Space Station Data Validation")
    print("=" * 40)

    station = SpaceStation(
        station_id="ISS001",
        name="International Space Station",
        crew_size=6,
        power_level=85.5,
        oxygen_level=92.3,
        last_maintenance="2024-01-15T10:30:00",
        is_operational=True,
        notes="All systems nominal",
    )

    print("Valid station created:")
    print(f"ID: {station.station_id}")
    print(f"Name: {station.name}")
    print(f"Crew: {station.crew_size} people")
    print(f"Power: {station.power_level}%")
    print(f"Oxygen: {station.oxygen_level}%")
    print("Status:"
          f" {'Operational' if station.is_operational else 'Non-operational'}")

    print("=" * 40)

    print("Expected validation error:")
    try:
        SpaceStation(
            station_id="BAD001",
            name="Overcrowded Station",
            crew_size=25,
            power_level=85.0,
            oxygen_level=92.0,
            last_maintenance="2024-01-15T10:30:00",
        )
    except Exception as e:
        for error in e.errors():
            print(error["msg"])


if __name__ == "__main__":
    main()
