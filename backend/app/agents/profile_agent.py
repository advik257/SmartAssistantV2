from app.services.auth_service import get_profile

def profile_agent(username: str) -> tuple[str, str]:
    ans = get_profile(username)
    return ans, "Profile Agent (SQL)"