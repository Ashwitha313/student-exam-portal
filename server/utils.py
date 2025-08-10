from flask_jwt_extended import create_access_token

def generate_token(identity):
    return create_access_token(identity=identity)

def verify_password(password, hashed):
    import bcrypt
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
