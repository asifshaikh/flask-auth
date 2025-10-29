from flask_jwt_extended import create_access_token, decode_token
from datetime import timedelta

def generate_jwt(identity, expires_delta=timedelta(hours=1)):
    """
    Generate a JWT token for the given identity with an optional expiration time.
    
    :param identity: The identity to include in the token (e.g., user ID).
    :param expires_delta: A timedelta object representing the token's expiration time.
    :return: A JWT token as a string.
    """
    return create_access_token(identity=identity, expires_delta=expires_delta)