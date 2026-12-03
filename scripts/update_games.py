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
        "time":"6:30 PM",
        "team":"UMaine Women",
        "opponent":"vs New Hampshire",
        "watch":"ESPN+"
    },

    {
        "date":"2026-12-04",
        "time":"7:00 PM",
        "team":"UMaine Men",
        "opponent":"at New Hampshire",
        "watch":"ESPN+"
    },

    {
        "date":"2026-12-05",
        "time":"3:00 PM",
        "team":"Boston Fleet",
        "opponent":"at New York Sirens",
        "watch":"PWHL"
    },

    {
        "date":"2026-12-05",
        "time":"5:00 PM",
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

games = sorted(games, key=lambda x: x["date"])

with open("games.json","w") as f:
    json.dump(games,f,indent=2)

print("games.json updated")
