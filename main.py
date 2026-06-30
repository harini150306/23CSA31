from fastapi import FastAPI
app = FastAPI()
notifications = []
@app.get("/")
def home():
    return {"message": "Campus Notification Service"}

@app.get("/notifications")
def get_notifications():
    return notifications

@app.post("/notifications")
def create_notification(data: dict):
    notifications.append(data)
    return {"message": "Notification Added"}

@app.patch("/notifications/{id}/read")
def mark_read(id: int):
    for n in notifications:
        if n["id"] == id:
            n["isRead"] = True
            return {"message": "Marked Read"}

@app.delete("/notifications/{id}")
def delete_notification(id: int):
    global notifications
    notifications = [n for n in notifications if n["id"] != id]
    return {"message": "Deleted"}
