# Simple rule-based recommender; placeholder for LLM-based generation.
def recommend_routine(profile, stress_score):
    # profile: dict with user info
    routines = [
        { 'name':'Short Walk', 'duration_mins':10, 'when':'anytime', 'steps':['Stand up','Walk outside for 10 minutes','Deep breaths'] },
        { 'name':'Mini Meditation', 'duration_mins':8, 'when':'break', 'steps':['Find a quiet spot','Focus on breath for 8 minutes'] },
        { 'name':'Power Nap', 'duration_mins':20, 'when':'afternoon', 'steps':['Set alarm for 20 minutes','Lie down in a dark room'] }
    ]
    tips = ['Hydrate', 'Stretch every hour', 'Limit caffeine after 4pm']
    sleep = { 'bed_time':'23:30', 'wake_time':'07:00' }
    return { 'short_routines': routines, 'tips': tips, 'sleep_schedule': sleep }
