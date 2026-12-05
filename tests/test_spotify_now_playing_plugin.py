from PIL import Image

from src.plugins.spotify_now_playing.quotes import MOTIVATIONAL_QUOTES
from src.plugins.spotify_now_playing.spotify_now_playing import SpotifyNowPlaying


class StubDeviceConfig:
    def get_resolution(self):
        return (800, 480)

    def get_config(self, key, default=None):
        if key == "orientation":
            return "horizontal"
        return default


def plugin_config():
    return {"id": "spotify_now_playing"}


def test_quote_collection_is_curated_and_complete():
    requested_authors = {
        "Sensei Wu", "Sun Tzu", "Aristotle", "William Shakespeare",
        "Martin Luther King Jr.", "Barack Obama", "Michelle Obama",
        "Leonardo da Vinci", "Walt Disney", "J.K. Rowling",
        "Arnold Schwarzenegger", "Bill Gates", "Elon Musk", "Warren Buffett",
        "Benjamin Franklin", "Abraham Lincoln", "Anne Frank", "Stephen Hawking",
        "Dr. Seuss", "Steve Jobs", "Magnus Carlsen", "Albert Einstein",
        "Isaac Newton", "Charles Darwin", "Nikola Tesla", "Garry Kasparov",
    }
    assert len(MOTIVATIONAL_QUOTES) == 100
    assert {quote.author for quote in MOTIVATIONAL_QUOTES} == requested_authors
    assert len({quote.text.casefold() for quote in MOTIVATIONAL_QUOTES}) == 100
    assert all(quote.text and quote.author and quote.source for quote in MOTIVATIONAL_QUOTES)
    assert all(1 <= len(quote.text.split()) <= 15 for quote in MOTIVATIONAL_QUOTES)
    assert all("InkyPi" not in quote.author for quote in MOTIVATIONAL_QUOTES)
    assert all("Ninjago" in quote.source for quote in MOTIVATIONAL_QUOTES if quote.author == "Sensei Wu")


def test_plugin_builds_playing_params(monkeypatch):
    plugin = SpotifyNowPlaying(plugin_config())

    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.read_state",
        lambda: {
            "title": "A Very Long Song Title",
            "artist": "Artist Name, Collaborator",
            "album": "Album Name",
            "player_state": "playing",
            "device_name": "MacBook Pro",
            "artwork_path": None,
        },
    )
    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.get_artwork_data_uri",
        lambda path: None,
    )

    params = plugin._build_template_params(
        {
            "showAlbumName": "true",
            "showStatusLabel": "true",
            "showDeviceName": "false",
            "showLastUpdatedTime": "false",
            "inactiveScreenMode": "show_state_screens",
            "artworkStyle": "square_left",
            "fallbackArtworkStyle": "text_only",
            "textAlignment": "left",
            "titleLines": "2",
            "artistLines": "2",
            "artworkCornerStyle": "rounded",
        }
    )
    assert params["show_empty_state"] is False
    assert params["show_album_name"] is True
    assert params["title"] == "A Very Long Song Title"
    assert params["artist"] == "Artist Name, Collaborator"
    assert params["show_device_name"] is False
    assert params["artwork_style"] == "square_left"


def test_plugin_builds_empty_state(monkeypatch):
    plugin = SpotifyNowPlaying(plugin_config())

    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.read_state",
        lambda: {"player_state": "not_running", "artwork_path": None},
    )
    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.get_artwork_data_uri",
        lambda path: None,
    )

    params = plugin._build_template_params(
        {
            "showAlbumName": "false",
            "showStatusLabel": "true",
            "showDeviceName": "false",
            "showLastUpdatedTime": "false",
            "inactiveScreenMode": "show_state_screens",
            "artworkStyle": "square_left",
            "fallbackArtworkStyle": "text_only",
            "textAlignment": "left",
            "titleLines": "2",
            "artistLines": "2",
            "artworkCornerStyle": "rounded",
        }
    )
    assert params["show_empty_state"] is True
    assert params["title"] == "Nothing Playing"


def test_plugin_preserves_non_english_metadata(monkeypatch):
    plugin = SpotifyNowPlaying(plugin_config())

    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.read_state",
        lambda: {
            "title": "Привет",
            "artist": "Мияги & Эндшпиль",
            "album": "Hajime",
            "player_state": "playing",
            "device_name": "MacBook Pro",
            "artwork_path": None,
        },
    )
    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.get_artwork_data_uri",
        lambda path: None,
    )

    params = plugin._build_template_params(
        {
            "showAlbumName": "true",
            "showStatusLabel": "true",
            "showDeviceName": "false",
            "showLastUpdatedTime": "false",
            "inactiveScreenMode": "show_state_screens",
            "artworkStyle": "square_left",
            "fallbackArtworkStyle": "text_only",
            "textAlignment": "left",
            "titleLines": "2",
            "artistLines": "2",
            "artworkCornerStyle": "rounded",
        }
    )
    assert params["title"] == "Привет"
    assert params["artist"] == "Мияги & Эндшпиль"


def test_plugin_preserves_long_single_word_title(monkeypatch):
    plugin = SpotifyNowPlaying(plugin_config())

    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.read_state",
        lambda: {
            "title": "GOOSEBUMPS",
            "artist": "Travis Scott",
            "album": "Birds in the Trap Sing McKnight",
            "player_state": "playing",
            "device_name": "MacBook Pro",
            "artwork_path": None,
        },
    )
    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.get_artwork_data_uri",
        lambda path: None,
    )

    params = plugin._build_template_params(
        {
            "showAlbumName": "true",
            "showStatusLabel": "true",
            "showDeviceName": "false",
            "showLastUpdatedTime": "false",
            "inactiveScreenMode": "show_state_screens",
            "artworkStyle": "square_left",
            "fallbackArtworkStyle": "text_only",
            "textAlignment": "left",
            "titleLines": "2",
            "artistLines": "2",
            "artworkCornerStyle": "rounded",
        }
    )
    assert params["title"] == "GOOSEBUMPS"


def test_plugin_hides_status_label_when_disabled(monkeypatch):
    plugin = SpotifyNowPlaying(plugin_config())

    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.read_state",
        lambda: {
            "title": "Track",
            "artist": "Artist",
            "album": "Album",
            "player_state": "paused",
            "device_name": "MacBook Pro",
            "artwork_path": None,
        },
    )
    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.get_artwork_data_uri",
        lambda path: None,
    )

    params = plugin._build_template_params(
        {
            "showAlbumName": "false",
            "showStatusLabel": "false",
            "showDeviceName": "false",
            "showLastUpdatedTime": "false",
            "inactiveScreenMode": "keep_last_track",
            "artworkStyle": "square_left",
            "fallbackArtworkStyle": "text_only",
            "textAlignment": "left",
            "titleLines": "2",
            "artistLines": "2",
            "artworkCornerStyle": "rounded",
        }
    )
    assert params["status_label"] == ""


def test_plugin_can_show_paused_screen(monkeypatch):
    plugin = SpotifyNowPlaying(plugin_config())

    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.read_state",
        lambda: {
            "title": "Track",
            "artist": "Artist",
            "album": "Album",
            "player_state": "paused",
            "device_name": "MacBook Pro",
            "artwork_path": None,
        },
    )
    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.get_artwork_data_uri",
        lambda path: None,
    )

    params = plugin._build_template_params(
        {
            "showAlbumName": "false",
            "showStatusLabel": "true",
            "showDeviceName": "false",
            "showLastUpdatedTime": "false",
            "inactiveScreenMode": "show_state_screens",
            "artworkStyle": "square_left",
            "fallbackArtworkStyle": "text_only",
            "textAlignment": "left",
            "titleLines": "2",
            "artistLines": "2",
            "artworkCornerStyle": "rounded",
        }
    )
    assert params["show_empty_state"] is True
    assert params["title"] == "Paused"
    assert params["artist"] == "Spotify playback is paused"
    assert params["status_label"] == ""
    assert params["state_message"] is not None


def test_plugin_maps_removed_nothing_playing_option_to_paused_screen(monkeypatch):
    plugin = SpotifyNowPlaying(plugin_config())

    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.read_state",
        lambda: {
            "title": "Track",
            "artist": "Artist",
            "album": "Album",
            "player_state": "paused",
            "device_name": "MacBook Pro",
            "artwork_path": None,
        },
    )
    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.get_artwork_data_uri",
        lambda path: None,
    )

    params = plugin._build_template_params(
        {
            "showAlbumName": "false",
            "showStatusLabel": "true",
            "showDeviceName": "false",
            "showLastUpdatedTime": "false",
            "inactiveScreenMode": "show_nothing_playing_for_all",
            "artworkStyle": "square_left",
            "fallbackArtworkStyle": "text_only",
            "textAlignment": "left",
            "titleLines": "2",
            "artistLines": "2",
            "artworkCornerStyle": "rounded",
        }
    )
    assert params["show_empty_state"] is True
    assert params["title"] == "Paused"
    assert params["artist"] == "Spotify playback is paused"


def test_plugin_can_show_artwork_placeholder(monkeypatch):
    plugin = SpotifyNowPlaying(plugin_config())

    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.read_state",
        lambda: {
            "title": "Track",
            "artist": "Artist",
            "album": "Album",
            "player_state": "playing",
            "device_name": "MacBook Pro",
            "artwork_path": None,
        },
    )
    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.get_artwork_data_uri",
        lambda path: None,
    )

    params = plugin._build_template_params(
        {
            "showAlbumName": "false",
            "showStatusLabel": "true",
            "showDeviceName": "true",
            "showLastUpdatedTime": "false",
            "inactiveScreenMode": "show_state_screens",
            "artworkStyle": "square_left",
            "fallbackArtworkStyle": "placeholder_block",
            "textAlignment": "left",
            "titleLines": "2",
            "artistLines": "2",
            "artworkCornerStyle": "rounded",
        }
    )
    assert params["show_artwork"] is False
    assert params["show_artwork_placeholder"] is True
    assert params["reserve_artwork_space"] is True


def test_plugin_can_show_last_updated_time(monkeypatch):
    plugin = SpotifyNowPlaying(plugin_config())

    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.read_state",
        lambda: {
            "title": "Track",
            "artist": "Artist",
            "album": "Album",
            "player_state": "playing",
            "device_name": "MacBook Pro",
            "artwork_path": None,
            "received_at": "2026-05-30T00:15:00+00:00",
        },
    )
    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.get_artwork_data_uri",
        lambda path: None,
    )

    params = plugin._build_template_params(
        {
            "showAlbumName": "false",
            "showStatusLabel": "true",
            "showDeviceName": "false",
            "showLastUpdatedTime": "true",
            "inactiveScreenMode": "show_state_screens",
            "artworkStyle": "square_right",
            "fallbackArtworkStyle": "text_only",
            "textAlignment": "right",
            "titleLines": "3",
            "artistLines": "1",
            "artworkCornerStyle": "square",
        },
        timezone_str="Pacific/Auckland",
    )
    assert params["show_last_updated_time"] is True
    assert params["last_updated_text"] is not None
    assert params["text_alignment"] == "right"
    assert params["title_lines"] == 3
    assert params["artist_lines"] == 1
    assert params["artwork_corner_style"] == "square"
    assert params["artwork_style"] == "square_right"


def test_plugin_accepts_checkbox_on_values(monkeypatch):
    plugin = SpotifyNowPlaying(plugin_config())

    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.read_state",
        lambda: {
            "title": "Track",
            "artist": "Artist",
            "player_state": "playing",
            "artwork_path": None,
            "received_at": "2026-05-30T00:15:00+00:00",
        },
    )
    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.get_artwork_data_uri",
        lambda path: None,
    )

    params = plugin._build_template_params(
        {
            "showLastUpdatedTime": "on",
            "inactiveScreenMode": "show_state_screens",
        }
    )
    assert params["show_last_updated_time"] is True


def test_plugin_maps_legacy_settings_to_combined_idle_mode(monkeypatch):
    plugin = SpotifyNowPlaying(plugin_config())

    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.read_state",
        lambda: {
            "title": "Track",
            "artist": "Artist",
            "album": "Album",
            "player_state": "paused",
            "device_name": "MacBook Pro",
            "artwork_path": None,
        },
    )
    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.get_artwork_data_uri",
        lambda path: None,
    )

    params = plugin._build_template_params(
        {
            "emptyStateMode": "show_last_track",
            "pausedBehavior": "show_as_normal",
            "artworkStyle": "square_left",
        }
    )
    assert params["status_label"] == "Paused"
    assert params["show_empty_state"] is False


def test_plugin_builds_quote_screen(monkeypatch):
    plugin = SpotifyNowPlaying(plugin_config())

    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.read_state",
        lambda: {
            "title": "Track",
            "artist": "Artist",
            "player_state": "paused",
            "quote_active": True,
            "quote_index": 3,
            "artwork_path": None,
        },
    )
    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.get_artwork_data_uri",
        lambda path: None,
    )

    params = plugin._build_template_params(
        {
            "inactiveScreenMode": "show_quote_after_idle",
        }
    )

    assert params["show_quote"] is True
    assert params["show_empty_state"] is True
    assert params["quote_text"]
    assert params["quote_author"]


def test_quote_template_shows_last_updated_time_below_card(monkeypatch):
    plugin = SpotifyNowPlaying(plugin_config())
    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.read_state",
        lambda: {
            "player_state": "paused",
            "quote_active": True,
            "quote_index": 0,
            "received_at": "2026-09-25T03:55:00+00:00",
            "artwork_path": None,
        },
    )
    monkeypatch.setattr(
        "src.plugins.spotify_now_playing.spotify_now_playing.get_artwork_data_uri",
        lambda path: None,
    )

    params = plugin._build_template_params(
        {
            "inactiveScreenMode": "show_quote_after_idle",
            "showLastUpdatedTime": "true",
        },
        timezone_str="Pacific/Auckland",
    )
    params.update(
        {
            "width": 800,
            "height": 480,
            "style_sheets": [],
            "font_faces": [
                {
                    "font_family": "Arial Unicode",
                    "font_weight": "normal",
                    "font_style": "normal",
                    "url": "/tmp/ArialUnicode.ttf",
                }
            ],
        }
    )
    rendered = plugin.env.get_template("spotify_now_playing.html").render(params)

    assert 'class="quote-updated"' in rendered
    assert "Updated 3:55 PM" in rendered
    assert MOTIVATIONAL_QUOTES[0].text in rendered
    assert MOTIVATIONAL_QUOTES[0].author in rendered
    assert "font-display: swap" in rendered


def test_plugin_generate_image_uses_render_image(monkeypatch):
    plugin = SpotifyNowPlaying(plugin_config())

    monkeypatch.setattr(plugin, "_build_template_params", lambda settings, timezone_str=None: {"plugin_settings": settings})
    monkeypatch.setattr(
        plugin,
        "render_image",
        lambda dimensions, html_file, css_file, template_params: Image.new("RGB", dimensions, "white"),
    )

    image = plugin.generate_image({"showAlbumName": "false"}, StubDeviceConfig())
    assert image.size == (800, 480)
