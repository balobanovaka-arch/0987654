from flask import Flask
from flask_restful import Api
from data import db_session
from resources.users_resource import UsersListResource, UsersResource

app = Flask(__name__)
api = Api(app)

def main():
    db_session.global_init("users.db")
    api.add_resource(UsersListResource, '/api/v2/users')
    api.add_resource(UsersResource, '/api/v2/users/<int:user_id>')
    app.run(debug=True)

if __name__ == '__main__':
    main()