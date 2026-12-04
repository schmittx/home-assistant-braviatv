"""Sony Bravia Client."""

from .const import VALID_TV_SCHEMES


class SonyBraviaDevice:
    """Sony Bravia Device."""

    def __init__(self, client, data) -> None:
        """Initialize."""
        self.client = client
        self.data = data

    @property
    def power_status(self):
        """Power status."""
        return self.data.get("power_status")

    @power_status.setter
    def power_status(self, status):
        self.client.send_json(
            endpoint="system",
            method="setPowerStatus",
            id=55,
            params=[{"status": bool(status)}],
            version="1.0",
        )

    @property
    def is_on(self):
        """Return true if device is on."""
        return bool(self.power_status == "active")

    @property
    def available(self):
        """Return true if device is available."""
        return bool(self.power_status is not None)

    @property
    def product_category(self):
        """Return the product category."""
        return self.data.get("interface_info", {}).get("productCategory")

    @property
    def product_name(self):
        """Return the product name."""
        return self.data.get("interface_info", {}).get("productName")

    @property
    def model_name(self):
        """Return the model name."""
        return self.data.get("interface_info", {}).get("modelName")

    @property
    def interface_version(self):
        """Return the interface version."""
        return self.data.get("interface_info", {}).get("interfaceVersion")

    @property
    def model(self):
        """Return the model."""
        return self.data.get("system_info", {}).get("model")

    @property
    def name(self):
        """Return the name."""
        return self.data.get("system_info", {}).get("name")

    @property
    def serial(self):
        """Return the serial number."""
        return self.data.get("system_info", {}).get("serial")

    @property
    def mac_address(self):
        """Return the MAC address."""
        return self.data.get("system_info", {}).get("macAddr")

    @property
    def generation(self):
        """Return the generation."""
        return self.data.get("system_info", {}).get("generation")

    @property
    def cid(self):
        """Return the CID."""
        return self.data.get("system_info", {}).get("cid")

    @property
    def apps(self):
        """Return the apps."""
        return self.data.get("apps", {})

    @property
    def commands(self):
        """Return the commands."""
        return self.data.get("commands", {})

    @property
    def sources(self):
        """Return the sources."""
        return self.data.get("sources", {})

    @property
    def volume(self):
        """Return the volume."""
        return self.data.get("volume_info", {}).get("volume")

    @volume.setter
    def volume(self, volume):
        self.client.send_json(
            endpoint="audio",
            method="setAudioVolume",
            id=98,
            params=[{"target": "speaker", "volume": volume, "ui": "on"}],
            version="1.2",
        )

    @property
    def mute(self):
        """Return the mute status."""
        return bool(self.data.get("volume_info", {}).get("mute"))

    @mute.setter
    def mute(self, mute):
        self.client.send_json(
            endpoint="audio",
            method="setAudioMute",
            id=601,
            params=[{"status": bool(mute)}],
            version="1.0",
        )

    @property
    def source(self):
        """Return the source."""
        return self.data.get("playing_info", {}).get("source")

    @property
    def tv_input_active(self):
        """Return true if the source is a TV input."""
        return bool(self.source in VALID_TV_SCHEMES)

    @property
    def title(self):
        """Return the title."""
        return self.data.get("playing_info", {}).get("title")

    @property
    def display_number(self):
        """Return the display number."""
        return self.data.get("playing_info", {}).get("dispNum")

    @property
    def program_title(self):
        """Return the program title."""
        return self.data.get("playing_info", {}).get("programTitle")

    @property
    def start_time(self):
        """Return the start time."""
        return self.data.get("playing_time", {}).get("start_time")

    @property
    def end_time(self):
        """Return the end time."""
        return self.data.get("playing_time", {}).get("end_time")

    def set_active_app(self, uri):
        """Set the active app."""
        self.client.send_json(
            endpoint="appControl",
            method="setActiveApp",
            id=601,
            params=[{"uri": uri}],
            version="1.0",
        )

    def set_play_content(self, uri):
        """Set the play content."""
        self.client.send_json(
            endpoint="avContent",
            method="setPlayContent",
            id=101,
            params=[{"uri": uri}],
            version="1.0",
        )

    def send_command(self, command):
        """Send a command."""
        self.client.send_ircc(command)

    def wake_on_lan(self):
        """Wake on LAN."""
        self.client.wake_on_lan(self.mac_address)
