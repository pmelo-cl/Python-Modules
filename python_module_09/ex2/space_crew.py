from datetime import datetime
from enum import Enum
from typing import List

from pydantic import BaseModel, Field, model_validator


class Rank(str, Enum):
    """Enum for crew member ranks."""
    cadet = "cadet"
    officer = "officer"
    lieutenant = "lieutenant"
    captain = "captain"
    commander = "commander"


class CrewMember(BaseModel):
    """Pydantic model for individual crew member validation."""

    member_id: str = Field(
        ...,
        min_length=3,
        max_length=10,
        description="Member identifier, 3-10 characters",
    )
    name: str = Field(
        ...,
        min_length=2,
        max_length=50,
        description="Full name, 2-50 characters",
    )
    rank: Rank = Field(
        ...,
        description="Crew rank",
    )
    age: int = Field(
        ...,
        ge=18,
        le=80,
        description="Age in years, 18-80",
    )
    specialization: str = Field(
        ...,
        min_length=3,
        max_length=30,
        description="Area of expertise, 3-30 characters",
    )
    years_experience: int = Field(
        ...,
        ge=0,
        le=50,
        description="Years of experience, 0-50",
    )
    is_active: bool = Field(
        default=True,
        description="Whether the crew member is active",
    )


class SpaceMission(BaseModel):
    """Pydantic model for space mission with nested crew validation."""

    mission_id: str = Field(
        ...,
        min_length=5,
        max_length=15,
        description="Mission identifier, 5-15 characters, must start with 'M'",
    )
    mission_name: str = Field(
        ...,
        min_length=3,
        max_length=100,
        description="Mission name, 3-100 characters",
    )
    destination: str = Field(
        ...,
        min_length=3,
        max_length=50,
        description="Destination, 3-50 characters",
    )
    launch_date: datetime = Field(
        ...,
        description="Planned launch datetime",
    )
    duration_days: int = Field(
        ...,
        ge=1,
        le=3650,
        description="Mission duration in days, 1-3650 (max 10 years)",
    )
    crew: List[CrewMember] = Field(
        ...,
        min_length=1,
        max_length=12,
        description="List of crew members, 1-12",
    )
    mission_status: str = Field(
        default="planned",
        description="Current mission status",
    )
    budget_millions: float = Field(
        ...,
        ge=1.0,
        le=10000.0,
        description="Mission budget in millions of dollars, 1.0-10000.0",
    )

    @model_validator(mode="after")
    def validate_mission_rules(self) -> "SpaceMission":
        """
        Apply mission safety requirements after field-level validation:
        - mission_id must start with 'M'
        - Must have at least one Commander or Captain
        - Long missions (> 365 days) need 50% experienced crew (5+ years)
        - All crew members must be active
        """
        if not self.mission_id.startswith("M"):
            raise ValueError(
                "Mission ID must start with 'M'"
            )

        high_rank = {Rank.captain, Rank.commander}
        has_leader = any(member.rank in high_rank for member in self.crew)
        if not has_leader:
            raise ValueError(
                "Mission must have at least one Commander or Captain"
            )

        if self.duration_days > 365:
            experienced = sum(
                1 for m in self.crew if m.years_experience >= 5
            )
            required = len(self.crew) / 2
            if experienced < required:
                raise ValueError(
                    f"Long missions need at least 50% experienced crew "
                    "(5+ years). Have "
                    f"{experienced}/{len(self.crew)} experienced."
                )

        inactive = [m.name for m in self.crew if not m.is_active]
        if inactive:
            raise ValueError(
                f"All crew members must be active. "
                f"Inactive: {', '.join(inactive)}"
            )

        return self


def main() -> None:
    print("Space Mission Crew Validation")
    print("=" * 41)

    mission = SpaceMission(
        mission_id="M2024_MARS",
        mission_name="Mars Colony Establishment",
        destination="Mars",
        launch_date="2024-06-01T08:00:00",
        duration_days=900,
        budget_millions=2500.0,
        crew=[
            CrewMember(
                member_id="CM001",
                name="Sarah Connor",
                rank=Rank.commander,
                age=42,
                specialization="Mission Command",
                years_experience=18,
                is_active=True,
            ),
            CrewMember(
                member_id="CM002",
                name="John Smith",
                rank=Rank.lieutenant,
                age=35,
                specialization="Navigation",
                years_experience=10,
                is_active=True,
            ),
            CrewMember(
                member_id="CM003",
                name="Alice Johnson",
                rank=Rank.officer,
                age=30,
                specialization="Engineering",
                years_experience=6,
                is_active=True,
            ),
        ],
    )

    print("Valid mission created:")
    print(f"Mission: {mission.mission_name}")
    print(f"ID: {mission.mission_id}")
    print(f"Destination: {mission.destination}")
    print(f"Duration: {mission.duration_days} days")
    print(f"Budget: ${mission.budget_millions}M")
    print(f"Crew size: {len(mission.crew)}")
    print("Crew members:")
    for member in mission.crew:
        print(f"  - {member.name} ({member.rank.value}) "
              f"- {member.specialization}")

    print("=" * 41)

    print("Expected validation error:")
    try:
        SpaceMission(
            mission_id="M2024_FAIL",
            mission_name="Leaderless Mission",
            destination="Moon",
            launch_date="2024-07-01T08:00:00",
            duration_days=90,
            budget_millions=500.0,
            crew=[
                CrewMember(
                    member_id="CM010",
                    name="Bob Jones",
                    rank=Rank.officer,
                    age=28,
                    specialization="Pilot",
                    years_experience=3,
                    is_active=True,
                ),
                CrewMember(
                    member_id="CM011",
                    name="Jane Doe",
                    rank=Rank.lieutenant,
                    age=32,
                    specialization="Science Officer",
                    years_experience=7,
                    is_active=True,
                ),
            ],
        )
    except Exception as e:
        for error in e.errors():
            print(error["msg"].replace("Value error, ", ""))


if __name__ == "__main__":
    main()
