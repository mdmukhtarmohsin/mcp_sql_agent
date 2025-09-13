from fastmcp import FastMCP
import sqlite3

mcp = FastMCP("IPL 🚀")

db = sqlite3.connect("database.db")
cursor = db.cursor()

@mcp.tool
def query_player_stats(player_name: str):
    """Query the player stats"""
    return cursor.execute("SELECT * FROM player_stats WHERE player_name = ?", (player_name,)).fetchall()

@mcp.tool
def match_analysis(match_id: int):
    """Analyze the match"""
    return cursor.execute("SELECT * FROM match_analysis WHERE match_id = ?", (match_id,)).fetchall()

@mcp.tool
def team_performance(team_name: str):
    """Analyze the team performance"""
    return cursor.execute("SELECT * FROM team_performance WHERE team_name = ?", (team_name,)).fetchall()

@mcp.tool
def season_comparisons(season_1: int, season_2: int):
    """Compare the performance of the two seasons"""
    return cursor.execute("SELECT * FROM season_comparisons WHERE season_1 = ? AND season_2 = ?", (season_1, season_2)).fetchall()

@mcp.tool
def head_to_head_comparisons(team_1: str, team_2: str):
    """Compare the performance of the two teams"""
    return cursor.execute("SELECT * FROM head_to_head_comparisons WHERE team_1 = ? AND team_2 = ?", (team_1, team_2)).fetchall()

if __name__ == "__main__":
    mcp.run(transport="http")