user1 = {'id' : 1, 'username': "John Doe", 'settings':{'notifications': True} }
user2 = {'id' : 2, 'username': "Jane Doe"}
user3 = {'id' : 3, 'username': "Alice Smith", 'settings':{} }





def is_notified(user):
    settings = user.get("settings", {})
    notifications = settings.get("notifications", False)
    return notifications


print(f"{user1['username']} is notified: {is_notified(user1)}")
print(f"{user2['username']} is notified: {is_notified(user2)}")
print(f"{user3['username']} is notified: {is_notified(user3)}")
