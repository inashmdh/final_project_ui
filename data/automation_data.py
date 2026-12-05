LOGIN_DATA = {
    "valid_user": {
        "name": "inas",
        "email": "inastasks@gmail.com",
        "password": "inas123",
    },
    "valid_email_invalid_password": {
        "email": "inastasks@gmail.com",
        "password": "inasabc",
        "error_message": "Your email or password is incorrect!",
    },
    "invalid_email_valid_password": {
        "email": "inasabc@gmail.com",
        "password": "inas123",
        "error_message": "Your email or password is incorrect!",
    },
    "invalid_email_invalid_password": {
        "email": "inasabc@gmail.com",
        "password": "inasabc",
        "error_message": "Your email or password is incorrect!",
    },
}

SEARCH_DATA = {
    "valid_keyword": "Frozen Tops For Kids",
    "invalid_keyword": "xyzabc123",
}