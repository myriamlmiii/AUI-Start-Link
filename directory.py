"""Session and directory boundaries. Never cache authenticated clients globally."""
import os
import re


def make_client():
    from supabase import create_client
    url = os.environ["SUPABASE_URL"].rstrip("/")
    key = os.environ["SUPABASE_PUBLISHABLE_KEY"]
    if not re.fullmatch(r"https://[a-z0-9-]+\.supabase\.co", url):
        raise ValueError("Expected a hosted Supabase project")
    if not key.startswith("sb_publishable_"):
        raise ValueError("Expected a publishable key")
    return create_client(url, key)


def get_user(client):
    try:
        if not client.auth.get_session():
            return None
        return client.auth.get_user().user
    except Exception:
        return None


def get_projects(client):
    if not get_user(client):
        raise PermissionError("Sign in first")
    return client.table("projects").select("Name,Field,Status,Funding").limit(200).execute().data


def demo_projects():
    return [
        dict(Name="Solar Lens", Field="Tech", Status="Active", Funding=12000),
        dict(Name="Reading Room", Field="Education", Status="Pending", Funding=8500),
        dict(Name="Green Block", Field="Environment", Status="Completed", Funding=4000),
    ]


def filter_projects(rows, field, status, minimum, maximum):
    return [row for row in rows
            if (field == "All" or row.get("Field") == field)
            and (status == "All" or row.get("Status") == status)
            and isinstance(row.get("Funding"), (int, float))
            and minimum <= row["Funding"] <= maximum]
