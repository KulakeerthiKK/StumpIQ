from .connection import get_database

def get_collection(collection_name: str):
    """
    Get a specific collection from the database.
    Will return the collection object or None if db is not connected.
    """
    db = get_database()
    if db is not None:
        return db[collection_name]
    return None

def get_users_collection():
    return get_collection("users")

def get_players_collection():
    return get_collection("players")

def get_teams_collection():
    return get_collection("teams")

def get_matches_collection():
    return get_collection("matches")

def seed_database():
    """
    Seed the database with initial data if collections are empty.
    """
    db = get_database()
    if db is None:
        return
        
    users = get_users_collection()
    players = get_players_collection()
    teams = get_teams_collection()
    matches = get_matches_collection()
    
    # Seed Demo User
    if users.count_documents({}) == 0:
        users.insert_one({
            "username": "admin",
            "email": "admin@stumpiq.com",
            "password": "admin123" # Plain text as requested
        })
        print("Seeded demo user.")

    # Seed Teams
    if teams.count_documents({}) == 0:
        demo_teams = [
            {"name": "India", "country": "India", "format": "Test, ODI, T20"},
            {"name": "Australia", "country": "Australia", "format": "Test, ODI, T20"},
            {"name": "England", "country": "England", "format": "Test, ODI, T20"},
            {"name": "New Zealand", "country": "New Zealand", "format": "Test, ODI, T20"},
            {"name": "South Africa", "country": "South Africa", "format": "Test, ODI, T20"},
            {"name": "Pakistan", "country": "Pakistan", "format": "Test, ODI, T20"},
            {"name": "Sri Lanka", "country": "Sri Lanka", "format": "Test, ODI, T20"},
            {"name": "West Indies", "country": "West Indies", "format": "Test, ODI, T20"}
        ]
        teams.insert_many(demo_teams)
        print("Seeded 8 teams.")

    # Seed Players
    if players.count_documents({}) == 0:
        demo_players = [
            {"name": "Virat Kohli", "country": "India", "team": "India", "role": "Batsman", "age": 35, "matches": 290, "runs": 13800, "wickets": 4, "strike_rate": 93.5, "batting_average": 58.2, "bowling_average": 50.0},
            {"name": "Rohit Sharma", "country": "India", "team": "India", "role": "Batsman", "age": 36, "matches": 260, "runs": 10700, "wickets": 8, "strike_rate": 91.0, "batting_average": 49.1, "bowling_average": 40.0},
            {"name": "Jasprit Bumrah", "country": "India", "team": "India", "role": "Bowler", "age": 30, "matches": 89, "runs": 80, "wickets": 149, "strike_rate": 60.0, "batting_average": 8.0, "bowling_average": 23.5},
            {"name": "Pat Cummins", "country": "Australia", "team": "Australia", "role": "Bowler", "age": 30, "matches": 82, "runs": 450, "wickets": 141, "strike_rate": 75.0, "batting_average": 12.5, "bowling_average": 28.6},
            {"name": "Steve Smith", "country": "Australia", "team": "Australia", "role": "Batsman", "age": 34, "matches": 158, "runs": 5400, "wickets": 28, "strike_rate": 87.0, "batting_average": 43.5, "bowling_average": 34.0},
            {"name": "Ben Stokes", "country": "England", "team": "England", "role": "All-rounder", "age": 32, "matches": 114, "runs": 3400, "wickets": 74, "strike_rate": 95.0, "batting_average": 40.5, "bowling_average": 42.1},
            {"name": "Kane Williamson", "country": "New Zealand", "team": "New Zealand", "role": "Batsman", "age": 33, "matches": 165, "runs": 6800, "wickets": 39, "strike_rate": 81.0, "batting_average": 48.0, "bowling_average": 35.0},
            {"name": "Trent Boult", "country": "New Zealand", "team": "New Zealand", "role": "Bowler", "age": 34, "matches": 114, "runs": 150, "wickets": 211, "strike_rate": 65.0, "batting_average": 10.0, "bowling_average": 25.4},
            {"name": "Babar Azam", "country": "Pakistan", "team": "Pakistan", "role": "Batsman", "age": 29, "matches": 117, "runs": 5700, "wickets": 0, "strike_rate": 88.0, "batting_average": 56.7, "bowling_average": 0.0},
            {"name": "Shaheen Afridi", "country": "Pakistan", "team": "Pakistan", "role": "Bowler", "age": 23, "matches": 53, "runs": 120, "wickets": 104, "strike_rate": 90.0, "batting_average": 11.5, "bowling_average": 23.9}
        ]
        players.insert_many(demo_players)
        print("Seeded 10 players.")

    # Seed Matches
    if matches.count_documents({}) == 0:
        demo_matches = [
            {"team1": "India", "team2": "Australia", "venue": "Wankhede Stadium", "match_date": "2026-08-10", "format": "ODI", "status": "Completed", "score": "287/8", "winner": "India"},
            {"team1": "England", "team2": "New Zealand", "venue": "Lord's", "match_date": "2026-08-12", "format": "ODI", "status": "Completed", "score": "250/10", "winner": "England"},
            {"team1": "Pakistan", "team2": "Sri Lanka", "venue": "Gaddafi Stadium", "match_date": "2026-08-15", "format": "T20", "status": "Completed", "score": "180/5", "winner": "Pakistan"},
            {"team1": "South Africa", "team2": "West Indies", "venue": "Wanderers", "match_date": "2026-08-18", "format": "ODI", "status": "Completed", "score": "300/4", "winner": "South Africa"},
            {"team1": "India", "team2": "Pakistan", "venue": "MCG", "match_date": "2026-08-20", "format": "T20", "status": "Completed", "score": "160/6", "winner": "India"}
        ]
        matches.insert_many(demo_matches)
        print("Seeded 5 matches.")
