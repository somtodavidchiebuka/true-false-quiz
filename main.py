class User:
    def __init__(self, user_id, username):
        self.user_id = user_id
        self.username = "Ebuka"
        self.followers = 0
        self.following = 0

    def follow(self, user):
        user.followers += 1
        self.following += 1


user_1 = User()

print(user_1.username)