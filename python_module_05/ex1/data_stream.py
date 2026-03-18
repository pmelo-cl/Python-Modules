from typing import Any, List, Dict
from abc import ABC, abstractmethod


class DataStream(ABC):
    """Base class for all data streams."""

    def __init__(self, stream_id: str) -> None:
        """Initialize stream with a unique identifier."""
        self.stream_id: str = stream_id
        self.processed_count: int = 0

    @abstractmethod
    def process_batch(self, batch: List[Any]) -> str:
        """Process a batch of data items."""
        pass

    @abstractmethod
    def get_stream_type(self) -> str:
        """Return the stream's data type label."""
        pass

    @abstractmethod
    def filter_high_priority(self, batch: List[Any]) -> List[Any]:
        """Return only high-priority items from the batch."""
        pass

    def get_info(self) -> str:
        """Return stream identification info."""
        return (
            f"Stream ID: {self.stream_id}, "
            f"Type: {self.get_stream_type()}"
        )


class SensorStream(DataStream):
    """Stream specialized for environmental sensor readings."""

    alert_treshold: float = 30.0

    def get_stream_type(self) -> str:
        """Return sensor stream type."""
        return "Environmental Data"

    def process_batch(self, batch: List[Any]) -> str:
        """Process sensor readings and compute average temperature."""
        self.processed_count += len(batch)
        temps = [
            item.get("temp", 0)
            for item in batch
            if isinstance(item, dict) and "temp" in item
        ]
        avg_temp = sum(temps) / len(temps) if temps else 0.0
        return (
            f"Sensor analysis: {len(batch)} readings processed, "
            f"avg temp: {avg_temp}°C"
        )

    def filter_high_priority(self, batch: List[Any]) -> List[Any]:
        """Return readings with temperature above alert threshold."""
        return [
            item for item in batch
            if isinstance(item, dict)
            and item.get("temp", 0) > self.alert_treshold
        ]


class TransactionStream(DataStream):
    """Stream specialized for financial transaction data."""

    large_treshold: int = 100

    def get_stream_type(self) -> str:
        """Return transaction stream type."""
        return "Financial Data"

    def process_batch(self, batch: List[Any]) -> str:
        """Process transactions and compute net flow."""
        self.processed_count += len(batch)
        net = sum(
            item.get("amount", 0) * (1 if item.get("type") == "buy" else -1)
            for item in batch
            if isinstance(item, dict)
        )
        sign = "+" if net >= 0 else ""
        return (
            f"Transaction analysis: {len(batch)} operations, "
            f"net flow: {sign}{net} units"
        )

    def filter_high_priority(self, batch: List[Any]) -> List[Any]:
        """Return transactions above the large threshold."""
        return [
            item for item in batch
            if isinstance(item, dict)
            and item.get("amount", 0) >= self.large_treshold
        ]


class EventStream(DataStream):
    """Stream specialized for system event data."""

    def get_stream_type(self) -> str:
        """Return event stream type."""
        return "System Events"

    def process_batch(self, batch: List[Any]) -> str:
        """Process events and count errors."""
        self.processed_count += len(batch)
        errors = [
            item for item in batch
            if isinstance(item, dict) and item.get("type") == "error"
        ]
        return (
            f"Event analysis: {len(batch)} events, "
            f"{len(errors)} error detected"
        )

    def filter_high_priority(self, batch: List[Any]) -> List[Any]:
        """Return only error events."""
        return [
            item for item in batch
            if isinstance(item, dict) and item.get("type") == "error"
        ]


class StreamProcessor:
    """Manages and processes multiple streams polymorphically."""

    def __init__(self) -> None:
        """Initialize the stream processor."""
        self.streams: List[DataStream] = []

    def add_stream(self, stream: DataStream) -> None:
        """Register a new stream."""
        self.streams.append(stream)

    def process_all(self, batches: Dict[str, List[Any]]) -> List[str]:
        """Process each stream's batch and return results."""
        results: List[str] = []
        for stream in self.streams:
            batch = batches.get(stream.stream_id, [])
            try:
                result = stream.process_batch(batch)
                results.append(result)
            except Exception as e:
                results.append(
                    f"Error in {stream.stream_id}: {e}"
                )
        return results

    def filter_all_high_priority(
        self, batches: Dict[str, List[Any]]
    ) -> Dict[str, List[Any]]:
        """Filter high-priority items across all streams."""
        return {
            stream.stream_id: stream.filter_high_priority(
                batches.get(stream.stream_id, [])
            )
            for stream in self.streams
        }


def main() -> None:
    """Demonstrate polymorphic stream processing."""
    print("=== CODE NEXUS - POLYMORPHIC STREAM SYSTEM ===")
    print()

    sensor = SensorStream("SENSOR_001")
    print("Initializing Sensor Stream...")
    print(sensor.get_info())
    sensor_batch: List[Any] = [
        {"temp": 22.5}, {"humidity": 65}, {"pressure": 1013}
    ]
    print(
        "Processing sensor batch: "
        "[temp:22.5, humidity:65, pressure:1013]"
    )
    print(sensor.process_batch(sensor_batch))
    print()

    transaction = TransactionStream("TRANS_001")
    print("Initializing Transaction Stream...")
    print(transaction.get_info())
    tx_batch: List[Any] = [
        {"type": "buy", "amount": 100},
        {"type": "sell", "amount": 150},
        {"type": "buy", "amount": 75},
    ]
    print("Processing transaction batch: [buy:100, sell:150, buy:75]")
    print(transaction.process_batch(tx_batch))
    print()

    event = EventStream("EVENT_001")
    print("Initializing Event Stream...")
    print(event.get_info())
    ev_batch: List[Any] = [
        {"type": "login"},
        {"type": "error"},
        {"type": "logout"},
    ]
    print("Processing event batch: [login, error, logout]")
    print(event.process_batch(ev_batch))
    print()

    print("=== Polymorphic Stream Processing ===")
    print("Processing mixed stream types through unified interface...")

    processor = StreamProcessor()
    s2 = SensorStream("SENSOR_002")
    t2 = TransactionStream("TRANS_002")
    e2 = EventStream("EVENT_002")
    processor.add_stream(s2)
    processor.add_stream(t2)
    processor.add_stream(e2)

    mixed_batches: Dict[str, List[Any]] = {
        "SENSOR_002": [{"temp": 35.0}, {"temp": 28.0}],
        "TRANS_002": [
            {"type": "buy", "amount": 200},
            {"type": "sell", "amount": 50},
            {"type": "buy", "amount": 150},
            {"type": "sell", "amount": 75},
        ],
        "EVENT_002": [
            {"type": "login"},
            {"type": "error"},
            {"type": "logout"},
        ],
    }

    results = processor.process_all(mixed_batches)
    print("Batch 1 Results:")
    labels = ["Sensor data", "Transaction data", "Event data"]
    for label, res in zip(labels, results):
        count = res.split(":")[1].split()[0]
        print(f"- {label}: {count} readings processed")

    print()
    print("Stream filtering active: High-priority data only")
    filtered = processor.filter_all_high_priority(mixed_batches)
    critical_sensors = len(filtered.get("SENSOR_002", []))
    large_tx = len(filtered.get("TRANS_002", []))
    print(
        f"Filtered results: {critical_sensors} critical sensor alerts, "
        f"{large_tx} large transaction"
    )
    print()
    print("All streams processed successfully. Nexus throughput optimal.")


if __name__ == "__main__":
    main()
