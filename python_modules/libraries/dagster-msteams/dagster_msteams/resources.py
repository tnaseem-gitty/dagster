"""Microsoft Teams resource for Dagster."""

import requests
from dagster import Field, StringSource, resource


class MSTeamsResource:
    """Resource for posting messages to Microsoft Teams via webhook."""

    def __init__(self, hook_url):
        """Initialize the Microsoft Teams resource.

        Args:
            hook_url (str): The incoming webhook URL for the Teams channel.
        """
        self._hook_url = hook_url

    def post_message(self, title, text, **kwargs):
        """Post a message to Microsoft Teams.

        Args:
            title (str): The title of the message card.
            text (str): The text content of the message.
            **kwargs: Additional fields to include in the message card.

        Returns:
            requests.Response: The response from the Teams webhook.
        """
        payload = {
            "@type": "MessageCard",
            "@context": "https://schema.org/extensions",
            "title": title,
            "text": text,
            **kwargs,
        }
        response = requests.post(self._hook_url, json=payload)
        response.raise_for_status()
        return response


@resource(
    config_schema={"hook_url": Field(StringSource, description="MS Teams incoming webhook URL")}
)
def msteams_resource(context):
    """Resource for posting messages to Microsoft Teams."""
    return MSTeamsResource(hook_url=context.resource_config["hook_url"])
