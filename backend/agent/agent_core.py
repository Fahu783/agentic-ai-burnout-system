# Simple agent orchestrator: calls detector, recommender, planner, coach tools.
import json
from ..tools.burnout_detector import detect_burnout
from ..tools.journal_analyzer import analyze_journal
from ..tools.wellness_recommender import recommend_routine
from ..tools.calendar_tool import schedule_break

class BurnoutAgent:
    def __init__(self):
        pass

    def handle_message(self, user_id, text):
        # analyze journal and detect burnout
        ja = analyze_journal(text)
        bd = detect_burnout(text)
        # get routine
        routine = recommend_routine({"id": user_id, "sleep_hours": ja.get('sleep_hours',6)}, bd['stress_score'])
        # schedule a short break if stress high
        if bd['stress_score'] > 65:
            schedule_break(user_id, minutes_from_now=5, duration_minutes=15)
        # Prepare reply
        reply = f"""Thanks for sharing. I detected a stress score of {bd['stress_score']:.1f}. \
Suggested: {routine.get('short_routines', [{'name':'Take a short walk'}])[0]['name']}"""
        metrics = {
            'stress_score': bd['stress_score'],
            'probable_burnout': bd['probable_burnout'],
            'journal_flags': ja
        }
        return reply, metrics
