import requests
from logger import Log
from app.scheduler import knapsack
BASE_URL = "http://4.224.186.213/evaluation-service"
ACCESS_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJNYXBDbGFpbXMiOnsiYXVkIjoiaHR0cDovLzIwLjI0NC41Ni4xNDQvZXZhbHVhdGlvbi1zZXJ2aWNlIiwiZW1haWwiOiJrcmFudGhpbmF2ZXRpQGdtYWlsLmNvbSIsImV4cCI6MTc4MjM4MzI5NiwiaWF0IjoxNzgyMzgyMzk2LCJpc3MiOiJBZmZvcmQgTWVkaWNhbCBUZWNobm9sb2dpZXMgUHJpdmF0ZSBMaW1pdGVkIiwianRpIjoiOGE1N2M4NjQtZDc4MC00ZjZiLTk0ZDYtMDIzZGVmNjBmNjEwIiwibG9jYWxlIjoiZW4tSU4iLCJuYW1lIjoia3JhbnRoaSBuYXZldGkiLCJzdWIiOiJhMmUwYzRkNi00MjczLTRkNjUtODhhYi0zYTVkMTIyNDk3YjIifSwiZW1haWwiOiJrcmFudGhpbmF2ZXRpQGdtYWlsLmNvbSIsIm5hbWUiOiJrcmFudGhpIG5hdmV0aSIsInJvbGxObyI6IjIzYjAxYTQyODYiLCJhY2Nlc3NDb2RlIjoiYWhYanZwIiwiY2xpZW50SUQiOiJhMmUwYzRkNi00MjczLTRkNjUtODhhYi0zYTVkMTIyNDk3YjIiLCJjbGllbnRTZWNyZXQiOiJxeFZqenNndGZndldia1dHIn0.aTsC0HwjSGI1a2JDNCxuUlQhKx7NdxugiGwWzTxKilc"
#ACCESS_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJNYXBDbGFpbXMiOnsiYXVkIjoiaHR0cDovLzIwLjI0NC41Ni4xNDQvZXZhbHVhdGlvbi1zZXJ2aWNlIiwiZW1haWwiOiJrcmFudGhpbmF2ZXRpQGdtYWlsLmNvbSIsImV4cCI6MTc4MjM3NzgxNSwiaWF0IjoxNzgyMzc2OTE1LCJpc3MiOiJBZmZvcmQgTWVkaWNhbCBUZWNobm9sb2dpZXMgUHJpdmF0ZSBMaW1pdGVkIiwianRpIjoiN2VlNTk3NDctZGQ0Zi00OGFjLTg3MGYtYjk4ZjExNGNkNjhlIiwibG9jYWxlIjoiZW4tSU4iLCJuYW1lIjoia3JhbnRoaSBuYXZldGkiLCJzdWIiOiJhMmUwYzRkNi00MjczLTRkNjUtODhhYi0zYTVkMTIyNDk3YjIifSwiZW1haWwiOiJrcmFudGhpbmF2ZXRpQGdtYWlsLmNvbSIsIm5hbWUiOiJrcmFudGhpIG5hdmV0aSIsInJvbGxObyI6IjIzYjAxYTQyODYiLCJhY2Nlc3NDb2RlIjoiYWhYanZwIiwiY2xpZW50SUQiOiJhMmUwYzRkNi00MjczLTRkNjUtODhhYi0zYTVkMTIyNDk3YjIiLCJjbGllbnRTZWNyZXQiOiJxeFZqenNndGZndldia1dHIn0.xcAd9vuinYhs3xN9BwzDfc81Om0qmpRuU_TZWwgkwfQ"
#ACCESS_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJNYXBDbGFpbXMiOnsiYXVkIjoiaHR0cDovLzIwLjI0NC41Ni4xNDQvZXZhbHVhdGlvbi1zZXJ2aWNlIiwiZW1haWwiOiJrcmFudGhpbmF2ZXRpQGdtYWlsLmNvbSIsImV4cCI6MTc4MjM4MjExMSwiaWF0IjoxNzgyMzgxMjExLCJpc3MiOiJBZmZvcmQgTWVkaWNhbCBUZWNobm9sb2dpZXMgUHJpdmF0ZSBMaW1pdGVkIiwianRpIjoiOTBiZTA4NTEtN2Y3OC00ODg4LWE0OWYtMTc4NTY2ZmEzNTlmIiwibG9jYWxlIjoiZW4tSU4iLCJuYW1lIjoia3JhbnRoaSBuYXZldGkiLCJzdWIiOiJhMmUwYzRkNi00MjczLTRkNjUtODhhYi0zYTVkMTIyNDk3YjIifSwiZW1haWwiOiJrcmFudGhpbmF2ZXRpQGdtYWlsLmNvbSIsIm5hbWUiOiJrcmFudGhpIG5hdmV0aSIsInJvbGxObyI6IjIzYjAxYTQyODYiLCJhY2Nlc3NDb2RlIjoiYWhYanZwIiwiY2xpZW50SUQiOiJhMmUwYzRkNi00MjczLTRkNjUtODhhYi0zYTVkMTIyNDk3YjIiLCJjbGllbnRTZWNyZXQiOiJxeFZqenNndGZndldia1dHIn0.lmYaYEgBCjatNuMa_cJuBVK1Po_SOjHYLWhpxnr3Igo"
HEADERS = {
    "Authorization": f"Bearer {ACCESS_TOKEN}"
}
def get_depots():

    Log(
        "backend",
        "info",
        "service",
        "Fetching depots"
    )

    response = requests.get(
        f"{BASE_URL}/depots",
        headers=HEADERS
    )

    return response.json()
def get_vehicles():

    Log(
        "backend",
        "info",
        "service",
        "Fetching vehicles"
    )

    response = requests.get(
        f"{BASE_URL}/vehicles",
        headers=HEADERS
    )

    return response.json()
def generate_schedule():

    depots = get_depots()["depots"]

    vehicles = get_vehicles()["vehicles"]

    result = []

    for depot in depots:

        mechanic_hours = depot["MechanicHours"]

        best_tasks = knapsack(
            vehicles,
            mechanic_hours
        )

        result.append({
            "DepotID": depot["ID"],
            "MechanicHours": mechanic_hours,
            "SelectedTasks": best_tasks,
            "TotalDuration": sum(task["Duration"] for task in best_tasks),
            "TotalImpact": sum(task["Impact"] for task in best_tasks)
        })

    return result