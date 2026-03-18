from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field, model_validator


class ContactType(str, Enum):
    """Enum for alien contact types."""
    radio = "radio"
    visual = "visual"
    physical = "physical"
    telepathic = "telepathic"


class AlienContact(BaseModel):
    """Pydantic model for alien contact report validation."""

    contact_id: str = Field(
        ...,
        min_length=5,
        max_length=15,
        description="Contact identifier, "
                    "5-15 characters, must start with 'AC'",
    )
    timestamp: datetime = Field(
        ...,
        description="DateTime of the alien contact",
    )
    location: str = Field(
        ...,
        min_length=3,
        max_length=100,
        description="Location of contact, 3-100 characters",
    )
    contact_type: ContactType = Field(
        ...,
        description="Type of alien contact",
    )
    signal_strength: float = Field(
        ...,
        ge=0.0,
        le=10.0,
        description="Signal strength on 0.0-10.0 scale",
    )
    duration_minutes: int = Field(
        ...,
        ge=1,
        le=1440,
        description="Contact duration in minutes, 1-1440 (max 24 hours)",
    )
    witness_count: int = Field(
        ...,
        ge=1,
        le=100,
        description="Number of witnesses, 1-100",
    )
    message_received: Optional[str] = Field(
        default=None,
        max_length=500,
        description="Optional message received, max 500 characters",
    )
    is_verified: bool = Field(
        default=False,
        description="Whether the contact has been verified",
    )

    @model_validator(mode="after")
    def validate_contact_rules(self) -> "AlienContact":
        """
        Apply business rules after field-level validation:
        - contact_id must start with 'AC'
        - Physical contacts must be verified
        - Telepathic contacts require at least 3 witnesses
        - Strong signals (> 7.0) should include a received message
        """
        if not self.contact_id.startswith("AC"):
            raise ValueError(
                "Contact ID must start with 'AC' (Alien Contact)"
            )

        if self.contact_type == ContactType.physical and not self.is_verified:
            raise ValueError(
                "Physical contact reports must be verified"
            )

        if self.contact_type == ContactType.telepathic and \
           self.witness_count < 3:
            raise ValueError(
                "Telepathic contact requires at least 3 witnesses"
            )

        if self.signal_strength > 7.0 and self.message_received is None:
            raise ValueError(
                "Strong signals (> 7.0) should include received messages"
            )

        return self


def main() -> None:
    print("Alien Contact Log Validation")
    print("=" * 38)

    contact = AlienContact(
        contact_id="AC_2024_001",
        timestamp="2024-01-15T14:30:00",
        location="Area 51, Nevada",
        contact_type=ContactType.radio,
        signal_strength=8.5,
        duration_minutes=45,
        witness_count=5,
        message_received="Greetings from Zeta Reticuli",
        is_verified=False,
    )

    print("Valid contact report:")
    print(f"ID: {contact.contact_id}")
    print(f"Type: {contact.contact_type.value}")
    print(f"Location: {contact.location}")
    print(f"Signal: {contact.signal_strength}/10")
    print(f"Duration: {contact.duration_minutes} minutes")
    print(f"Witnesses: {contact.witness_count}")
    print(f"Message: '{contact.message_received}'")

    print("=" * 38)

    print("Expected validation error:")
    try:
        AlienContact(
            contact_id="AC_2024_002",
            timestamp="2024-01-16T09:15:00",
            location="Roswell, New Mexico",
            contact_type=ContactType.telepathic,
            signal_strength=4.0,
            duration_minutes=30,
            witness_count=1,
            message_received=None,
            is_verified=False,
        )
    except Exception as e:
        for error in e.errors():
            print(error["msg"].replace("Value error, ", ""))


if __name__ == "__main__":
    main()
