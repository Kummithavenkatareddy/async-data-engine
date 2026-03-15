class AggregatedResponse:
    def __init__(self, weather, crypto, news):
        self.crypto= crypto
        self.news=news
        self.weather=weather