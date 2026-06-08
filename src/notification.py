"""Slack notification service."""

import httpx


class SlackNotifier:
    """Notifier for sending alerts to Slack."""

    def __init__(self, webhook_url: str):
        """Initialize SlackNotifier.

        Args:
            webhook_url: Slack webhook URL for sending messages.
        """
        self.webhook_url = webhook_url

    def send_alert(self, message: str, level: str = 'info'):
        """Send an alert message to Slack.

        Args:
            message: The message to send.
            level: Alert level (info, warning, error).
        """
        payload = {
            'text': f"[{level.upper()}] {message}"
        }
        httpx.post(self.webhook_url, json=payload, timeout=10.0)