class LiveAdapterNotConfigured:
    # Safe placeholder: no guessed WebSocket event or response parsing.
    # Implement only after verifying the API's actual current response schema.
    def __init__(self, access_token):
        if not access_token:
            raise ValueError("Access token is required")
        self.access_token = access_token

    def fetch_all_assets(self):
        raise NotImplementedError(
            "Implement using verified asset-list response and exact symbol IDs."
        )

    def fetch_closed_candle_closes(self, asset, count=100):
        raise NotImplementedError(
            "Implement verified candle parsing. Return chronological numeric closes "
            "for closed candles only; exclude the currently forming candle."
        )
