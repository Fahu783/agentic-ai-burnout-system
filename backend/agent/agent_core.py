from backend.tools.burnout_detector import detect_burnout
from backend.tools.journal_analyzer import analyze_journal
from backend.tools.wellness_recommender import recommend_routine

class BurnoutAgent:
    """Lightweight, request-scoped wellness check-in orchestrator."""

    def handle_message(self, user_id: str, text: str):
        journal = analyze_journal(text)
        detection = detect_burnout(text)
        routine = recommend_routine(
            {"id": user_id, "sleep_hours": 6},
            detection["stress_score"],
        )
        first_routine = routine.get("short_routines", [{"name": "Take a short walk"}])[0]
        reply = (
            f"Thank you for checking in. Your current stress indicator is "
            f"{detection['stress_score']:.0f}/100. This is only a simple reflection, "
            f"not a diagnosis. One gentle next step: {first_routine['name']}. "
            "Take a short pause, drink some water, and consider talking with "
            "someone you trust if things feel difficult."
        )
        metrics = {
            "stress_score": detection["stress_score"],
            "probable_burnout": detection["probable_burnout"],
            "journal_flags": journal,
        }
        return reply, metrics
