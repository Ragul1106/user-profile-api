from flask import Flask, request
from flask_restful import Resource, Api

app = Flask(__name__)
api = Api(app)

users = {}
user_id_counter = 1


class UserListAPI(Resource):
    def get(self):
        return {"users": users}, 200

    def post(self):
        global user_id_counter
        data = request.get_json()

        if not data or "name" not in data or "email" not in data:
            return {"message": "Name and Email are required"}, 400

        user = {
            "id": user_id_counter,
            "name": data["name"],
            "email": data["email"]
        }
        users[user_id_counter] = user
        user_id_counter += 1

        return {"message": "User created successfully", "user": user}, 201


class UserAPI(Resource):
    def get(self, id):
        user = users.get(id)
        if not user:
            return {"message": "User not found"}, 404
        return user, 200

    def put(self, id):
        data = request.get_json()
        user = users.get(id)
        if not user:
            return {"message": "User not found"}, 404

        user["name"] = data.get("name", user["name"])
        user["email"] = data.get("email", user["email"])
        users[id] = user

        return {"message": "User updated", "user": user}, 200

    def delete(self, id):
        if id not in users:
            return {"message": "User not found"}, 404

        del users[id]
        return {"message": "User deleted"}, 200


api.add_resource(UserListAPI, "/users")
api.add_resource(UserAPI, "/users/<int:id>")


if __name__ == "__main__":
    app.run(debug=True)
