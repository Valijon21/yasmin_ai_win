class ActionBase:
    """Base class for all system actions"""
    def execute(self, text: str = "") -> str:
        """
        Executes the action based on the input text.
        Returns a string containing the result message for TTS/GUI.
        """
        raise NotImplementedError("Actions must implement execute()")
