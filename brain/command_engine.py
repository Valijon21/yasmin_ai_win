from rapidfuzz import fuzz
from actions.action_base import ActionBase
from core.logger import logger

class CommandEngine:
    def __init__(self, threshold=75.0):
        self.threshold = threshold

    def process(self, text: str) -> ActionBase:
        from brain.intent_registry import intent_registry
        text = text.lower().strip()
        best_match_intent = "default"
        highest_score = 0.0

        for phrase, intent in intent_registry.phrases.items():
            score = fuzz.token_set_ratio(text, phrase)
            if score > highest_score:
                highest_score = score
                best_match_intent = intent

        if highest_score >= self.threshold:
            logger.info(f"CommandEngine match: {best_match_intent} (score: {highest_score})")
            return intent_registry.get_action(best_match_intent)
        
        return intent_registry.get_action("default")
