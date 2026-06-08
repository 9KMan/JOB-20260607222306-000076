"""Scheduled runner for periodic background tasks."""

import time
import threading


class ScheduledRunner:
    """Runner for executing tasks on a schedule."""

    def __init__(self, interval_hours: int = 12):
        """Initialize ScheduledRunner.

        Args:
            interval_hours: Interval between task executions in hours.
        """
        self.interval_hours = interval_hours
        self.interval_seconds = interval_hours * 3600
        self.running = False
        self._thread = None

    def start(self):
        """Start the scheduled runner in a background thread."""
        self.running = True
        self._thread = threading.Thread(target=self._run_loop, daemon=True)
        self._thread.start()

    def _run_loop(self):
        """Internal loop that executes tasks at intervals."""
        while self.running:
            time.sleep(self.interval_seconds)

    def stop(self):
        """Stop the scheduled runner."""
        self.running = False