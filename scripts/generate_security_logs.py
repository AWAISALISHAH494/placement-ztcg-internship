
#!/usr/bin/env python3
"""
Deterministic synthetic security telemetry generator.

Generates authentication, API, brute-force, IDOR and
normal baseline events in JSON Lines format.

All data is synthetic. No real systems are contacted.
"""

import argparse
import json
import random
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path


DEFAULT_OUTPUT = "logs/security_events.jsonl"
DEFAULT_SEED = 42

SYNTHETIC_IPS = [
    "192.0.2.10",
    "192.0.2.20",
    "198.51.100.15",
    "198.51.100.25",
    "203.0.113.10",
    "203.0.113.20",
]

USERS = ["alice", "bob", "charlie", "david", "eve"]

NORMAL_ENDPOINTS = [
    "/api/v1/profile",
    "/api/v1/dashboard",
    "/api/v1/orders",
    "/api/v1/notifications",
]

EVENT_TYPES = [
    "auth_success",
    "auth_failure",
    "idor_probe",
    "api_request",
    "rate_limit_exceeded",
    "unauthorized_access",
]


class SecurityLogGenerator:

    def __init__(self, seed=DEFAULT_SEED):
        self.rng = random.Random(seed)
        self.start_time = datetime(
            2026, 12, 26, 12, 0, 0, tzinfo=timezone.utc
        )
        self.events = []

    def timestamp(self, offset_seconds):
        value = self.start_time + timedelta(seconds=offset_seconds)
        return value.isoformat().replace("+00:00", "Z")

    def create_event(
        self,
        event_type,
        severity,
        username,
        source_ip,
        endpoint,
        status_code,
        message,
        offset,
        extra=None,
    ):
        event = {
            "timestamp": self.timestamp(offset),
            "event_id": str(uuid.UUID(
                int=self.rng.getrandbits(128)
            )),
            "request_id": str(uuid.UUID(
                int=self.rng.getrandbits(128)
            )),
            "source_ip": source_ip,
            "username": username,
            "event_type": event_type,
            "severity": severity,
            "service": "synthetic-api",
            "endpoint": endpoint,
            "http_method": "GET",
            "status_code": status_code,
            "message": message,
            "environment": "synthetic-lab",
        }

        if extra:
            event.update(extra)

        self.events.append(event)

    def generate_baseline(self, count=50):
        """Generate normal authentication and API activity."""

        for i in range(count):
            user = self.rng.choice(USERS)
            ip = self.rng.choice(SYNTHETIC_IPS)

            if self.rng.random() < 0.25:
                self.create_event(
                    "auth_success",
                    "INFO",
                    user,
                    ip,
                    "/api/v1/auth/login",
                    200,
                    "Successful authentication",
                    i * 10,
                )

            self.create_event(
                "api_request",
                "INFO",
                user,
                ip,
                self.rng.choice(NORMAL_ENDPOINTS),
                200,
                "Normal API request",
                i * 10 + 1,
            )

    def generate_bruteforce(self):
        """Simulate repeated failed login attempts."""

        attacker_ip = "203.0.113.250"

        for i in range(12):
            self.create_event(
                "auth_failure",
                "WARNING",
                "alice",
                attacker_ip,
                "/api/v1/auth/login",
                401,
                "Authentication failed",
                1000 + i * 3,
                {
                    "failure_reason": "invalid_credentials",
                    "attack_category": "brute_force",
                    "attempt_number": i + 1,
                },
            )

    def generate_idor_probes(self):
        """Simulate unauthorized cross-user resource access."""

        for i in range(8):
            self.create_event(
                "idor_probe",
                "HIGH",
                "bob",
                "198.51.100.200",
                f"/api/v1/users/{1000 + i}/records",
                403,
                "Cross-user resource access denied",
                1100 + i * 5,
                {
                    "attack_category": "idor",
                    "authenticated_user_id": 42,
                    "target_user_id": 1000 + i,
                    "authorization_result": "denied",
                },
            )

    def generate_api_abuse(self):
        """Simulate excessive API requests."""

        attacker_ip = "203.0.113.200"

        for i in range(15):
            self.create_event(
                "rate_limit_exceeded",
                "WARNING",
                "eve",
                attacker_ip,
                "/api/v1/search",
                429,
                "API rate limit exceeded",
                1200 + i,
                {
                    "attack_category": "api_abuse",
                    "request_count": i + 101,
                    "rate_limit": 100,
                },
            )

    def generate_unauthorized_access(self):
        """Simulate unauthenticated access to protected resources."""

        for i in range(5):
            self.create_event(
                "unauthorized_access",
                "MEDIUM",
                "anonymous",
                self.rng.choice(SYNTHETIC_IPS),
                "/api/v1/admin/users",
                401,
                "Authentication required",
                1300 + i * 7,
                {
                    "attack_category": "unauthorized_access",
                },
            )

    def generate(self, baseline_count=50):
        self.generate_baseline(baseline_count)
        self.generate_bruteforce()
        self.generate_idor_probes()
        self.generate_api_abuse()
        self.generate_unauthorized_access()

        self.events.sort(key=lambda event: event["timestamp"])

        return self.events

    def write(self, output, baseline_count=50):
        events = self.generate(baseline_count)

        output_path = Path(output)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with output_path.open("w", encoding="utf-8") as file:
            for event in events:
                file.write(json.dumps(event, sort_keys=True) + "\n")

        return len(events)


def main():
    parser = argparse.ArgumentParser(
        description="Generate deterministic synthetic SIEM logs."
    )

    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help="Output JSONL file path.",
    )

    parser.add_argument(
        "--seed",
        type=int,
        default=DEFAULT_SEED,
        help="Random seed for reproducibility.",
    )

    parser.add_argument(
        "--baseline",
        type=int,
        default=50,
        help="Number of normal baseline iterations.",
    )

    args = parser.parse_args()

    if args.baseline < 0:
        parser.error("--baseline must be zero or greater")

    generator = SecurityLogGenerator(seed=args.seed)

    total = generator.write(
        args.output,
        baseline_count=args.baseline,
    )

    print(f"[+] Generated {total} synthetic security events")
    print(f"[+] Output: {args.output}")
    print(f"[+] Seed: {args.seed}")


if __name__ == "__main__":
    main()
