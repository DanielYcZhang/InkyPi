# Spotify & Quotes

This integration has two parts:

1. InkyPi plugin: `Spotify & Quotes`
2. macOS watcher: `extras/spotify_mac_watcher/spotify_mac_watcher.py`

## Pi setup

1. Add `SPOTIFY_PUSH_TOKEN` to your `.env`.
2. Restart InkyPi so the new plugin and webhook are loaded.
3. Add the `Spotify & Quotes` plugin to a playlist.

The webhook endpoint is:

`POST /spotify_now_playing/update`

Send the shared secret in:

`X-InkyPi-Spotify-Token`

## Mac setup

1. Copy `extras/spotify_mac_watcher/.env.example` to `.env`.
2. Set `PI_BASE_URL` to your Pi's base URL.
3. Set `SPOTIFY_PUSH_TOKEN` to the same value as the Pi.
4. Run `bash install_launch_agent.sh` to install, start, or repair the login service.
5. Follow live watcher activity in `~/Library/Logs/InkyPi/spotify-mac-watcher.log`.
6. In **System Settings > General > Login Items & Extensions**, allow the InkyPi watcher under **Allow in Background**.

Use `bash extras/spotify_mac_watcher/check_status.sh` to verify login permission, watcher health, the last successful push, and Pi connectivity. Re-run `bash extras/spotify_mac_watcher/install_launch_agent.sh` to repair the service.

## Behavior

- The Mac watcher polls Spotify every second.
- It waits 3 seconds for the selected track to settle before pushing.
- The watcher sends a lightweight heartbeat every 60 seconds. Heartbeats update connection freshness without refreshing the e-ink panel.
- Failed track deliveries retry every 5 seconds and are not marked as sent until the Pi accepts them.
- AppleScript probes have a hard timeout so a stuck Spotify automation request cannot freeze the watcher.
- If the Mac sleeps or disappears while Spotify still says it is playing, the Pi treats the last heartbeat time as the start of the idle period.
- The Pi only refreshes when visible playback state changes or an idle quote becomes due. Webhook responses do not wait for the slower e-ink transfer; display work is queued safely in the refresh worker.
- When Spotify is paused or idle, the plugin can keep the last track, show its paused/nothing-playing screen, or immediately show a motivational quote.
- The collection contains 100 short quotations credited to 26 requested writers, public figures, and the fictional Sensei Wu. There are no InkyPi-authored quotes. Each entry is 1-15 words; source notes distinguish excerpts, translations, and fictional dialogue. See [quote sources](spotify_quote_sources.md).
- Every quote is used before the collection is shuffled again, and the same quote index is not shown twice in a row. Updating a collection of the same size preserves the existing deck positions; those positions then refer to the new entries.
- Quote cards show their author and honor the existing `Show last updated time` setting.
- Waveshare updates preserve the last successful frame if a later hardware transfer fails instead of clearing the panel first.
