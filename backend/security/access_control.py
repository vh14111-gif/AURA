from analytics.consent import has_consent

def doctor_can_view(user_id: str, doctor_id: str):
    if not has_consent(user_id, doctor_id):
        raise PermissionError("User has not granted consent")
