import json

games = [
    {
        "date":"2026-12-04",
        "time":"6:30 PM",
        "team":"Maine Mariners",
        "opponent":"vs Worcester Railers",
        "watch":"FloSports"
    },
    {
        "date":"2026-12-04",
        "time":"7:00 PM",
        "team":"UMaine Men",
        "opponent":"at New Hampshire",
        "watch":"ESPN+"
    },
    {
        "date":"2026-12-04",
        "time":"6:30 PM",
        "team":"UMaine Women",
        "opponent":"vs New Hampshire",
        "watch":"ESPN+"
    },
    {
        "date":"2026-12-06",
        "time":"3:00 PM",
        "team":"UNE Women",
        "opponent":"at Plattsburgh State",
        "watch":"Live Stats"
    }
]

standings = [
    {"team":"Boston Bruins","record":"NHL"},
    {"team":"Boston Fleet","record":"PWHL"},
    {"team":"Maine Mariners","record":"ECHL"},
    {"team":"UMaine Men","record":"Hockey East"},
    {"team":"UMaine Women","record":"Hockey East"},
    {"team":"UNE Men","record":"CNE"},
    {"team":"UNE Women","record":"CNE"}
]

live_scores = [
    {
        "team":"Boston Bruins",
        "status":"No Game",
        "score":"-",
        "opponent":"-"
    },
    {
        "team":"Boston Fleet",
        "status":"No Game",
        "score":"-",
        "opponent":"-"
    },
    {
        "team":"Maine Mariners",
        "status":"No Game",
        "score":"-",
        "opponent":"-"
    },
    {
        "team":"UMaine Men",
        "status":"No Game",
        "score":"-",
        "opponent":"-"
    },
    {
        "team":"UMaine Women",
        "status":"No Game",
        "score":"-",
        "opponent":"-"
    },
    {
        "team":"UNE Men",
        "status":"No Game",
        "score":"-",
        "opponent":"-"
    },
    {
        "team":"UNE Women",
        "status":"No Game",
        "score":"-",
        "opponent":"-"
    }
]

with open("games.json","w") as f:
    json.dump(games,f,indent=2)

with open("standings.json","w") as f:
    json.dump(standings,f,indent=2)

with open("live_scores.json","w") as f:
    json.dump(live_scores,f,indent=2)

print("Updated games.json")
print("Updated standings.json")
print("Updated live_scores.json")
