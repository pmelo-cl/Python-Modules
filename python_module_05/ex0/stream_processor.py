from typing import Any, List, Union
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    """Base class defining the common processing interface."""

    @abstractmethod
    def process(self, data: Any) -> str:
        """Process data and return a formatted result."""
        pass

    @abstractmethod
    def validate(self, data: Any) -> bool:
        """Validate the data before processing."""
        pass

    @abstractmethod
    def format_output(self, data: Any) -> str:
        """Format the processed data for output."""
        pass


class NumericProcessor(DataProcessor):
    """Processor specialized for numeric data."""

    def validate(self, data: Any) -> bool:
        """Validate that all elements are numeric."""
        if not isinstance(data, list) or len(data) == 0:
            return False
        return all(isinstance(x, (int, float)) for x in data)

    def process(self, data: Any) -> str:
        """Process a list of numbers: sum and average."""
        if not self.validate(data):
            raise ValueError("Invalid numeric data")
        return self.format_output(data)

    def format_output(self, data: Any) -> str:
        """Format numeric statistics as a string."""
        nums: List[Union[int, float]] = data
        total = sum(nums)
        avg = total / len(nums)
        return (
            f"Processed {len(nums)} numeric values, "
            f"sum={total}, avg={avg}"
        )


class TextProcessor(DataProcessor):
    """Processor specialized for text data."""

    def validate(self, data: Any) -> bool:
        """Validate that data is a non-empty string."""
        return isinstance(data, str) and len(data.strip()) > 0

    def process(self, data: Any) -> str:
        """Process a text string: character and word count."""
        if not self.validate(data):
            raise ValueError("Invalid text data")
        return self.format_output(data)

    def format_output(self, data: Any) -> str:
        """Format text statistics as a string."""
        text: str = data
        chars = len(text)
        words = len(text.split())
        return f"Processed text: {chars} characters, {words} words"


class LogProcessor(DataProcessor):
    """Processor specialized for log entry data."""

    LOG_LEVELS: List[str] = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]

    def validate(self, data: Any) -> bool:
        """Validate that data is a non-empty string log entry."""
        return isinstance(data, str) and len(data.strip()) > 0

    def process(self, data: Any) -> str:
        """Process a log entry: detect level and message."""
        if not self.validate(data):
            raise ValueError("Invalid log entry")
        return self.format_output(data)

    def format_output(self, data: Any) -> str:
        """Format log entry with level detection."""
        entry: str = data
        detected_level = "INFO"
        message = entry

        for level in self.LOG_LEVELS:
            if entry.upper().startswith(level + ":"):
                detected_level = level
                message = entry[len(level) + 1:].strip()
                break

        if detected_level in ("ERROR", "CRITICAL", "WARNING"):
            tag = "ALERT"
        else:
            tag = detected_level

        return f"[{tag}] {detected_level} level detected: {message}"


def demo_polymorphic(processors: List[DataProcessor],
                     datasets: List[Any]) -> None:
    """Process multiple datasets through the same interface."""
    print("=== Polymorphic Processing Demo ===")
    print("Processing multiple data types through same interface...")
    for i, (proc, data) in enumerate(zip(processors, datasets), 1):
        try:
            result = proc.process(data)
            print(f"Result {i}: {result}")
        except ValueError as e:
            print(f"Result {i}: Error - {e}")


def main() -> None:
    """Demonstrate polymorphic data processing."""
    print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===")
    print()

    numeric = NumericProcessor()
    num_data: List[int] = [1, 2, 3, 4, 5]
    print("Initializing Numeric Processor...")
    print(f"Processing data: {num_data}")
    print("Validation: Numeric data verified")
    print(f"Output: {numeric.process(num_data)}")
    print()

    text = TextProcessor()
    text_data = "Hello Nexus World"
    print("Initializing Text Processor...")
    print(f'Processing data: "{text_data}"')
    print("Validation: Text data verified")
    print(f"Output: {text.process(text_data)}")
    print()

    log = LogProcessor()
    log_data = "ERROR: Connection timeout"
    print("Initializing Log Processor...")
    print(f'Processing data: "{log_data}"')
    print("Validation: Log entry verified")
    print(f"Output: {log.process(log_data)}")
    print()

    procs: List[DataProcessor] = [
        NumericProcessor(),
        TextProcessor(),
        LogProcessor(),
    ]
    mixed_data: List[Any] = [
        [1, 2, 3],
        "Hello Nexus",
        "INFO: System ready",
    ]
    demo_polymorphic(procs, mixed_data)
    print()
    print("Foundation systems online. Nexus ready for advanced streams.")


if __name__ == "__main__":
    main()
