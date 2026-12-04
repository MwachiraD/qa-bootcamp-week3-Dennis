user1 = {'id' : 1, 'username': "John Doe", 'settings':{'notifications': True} }
user2 = {'id' : 2, 'username': "Jane Doe"}
user3 = {'id' : 3, 'username': "Alice Smith", 'settings':{} }
user4 = {
    "id": 4,
    "username": "Invalid User",
    "settings": "notifications enabled"
}
user5 = {
    "id": 5,
    "username": "Null Settings",
    "settings": None
}




def is_notified(user):
    settings = user.get("settings", {})
    if not isinstance(settings, dict):
        return False
    notifications = settings.get("notifications", False)
    return notifications        


if __name__ == "__main__":
    print(f"{user1['username']} is notified: {is_notified(user1)}")
    print(f"{user2['username']} is notified: {is_notified(user2)}")
    print(f"{user3['username']} is notified: {is_notified(user3)}")
    print(f"{user4['username']} is notified: {is_notified(user4)}")
    print(f"{user5['username']} is notified: {is_notified(user5)}")