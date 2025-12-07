class SpeechService:
    def __init__(self, provider: str = "mock", api_key: str = None):
        self.provider = provider
        self.api_key = api_key

    async def transcribe(self, audio_file) -> str:
        """
        Transcribe audio to text.
        """
        if self.provider == "mock":
            return "[MOCK] Transcribed text from audio."
        
        # TODO: Implement actual provider logic (e.g., OpenAI Whisper, Google STT)
        # if self.provider == "openai":
        #     return await openai_transcribe(audio_file, self.api_key)
            
        return "[ERROR] Provider not implemented"
