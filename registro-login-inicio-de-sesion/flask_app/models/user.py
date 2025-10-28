from flask_app.config.mysqlconnection import connectToMySQL
from flask import flash
import re

EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+$')

class User:

    db_name = "usuarios_schema" 

    def __init__(self, data):
        self.id = data['id']
        self.nombre = data['nombre']
        self.apellido = data['apellido']
        self.email = data['email']
        self.password = data['password']
        self.created_at = data['created_at']
        self.updated_at = data['updated_at']

    @staticmethod
    def validate_user(user):
        is_valid = True
        if len(user['nombre']) < 2:
            flash("El nombre debe tener al menos 2 caracteres", "register")
            is_valid = False
        if len(user['apellido']) < 2:
            flash("El apellido debe tener al menos 2 caracteres", "register")
            is_valid = False
        if not EMAIL_REGEX.match(user['email']):
            flash("Email inválido", "register")
            is_valid = False
        if len(user['password']) < 8:
            flash("La contraseña debe tener al menos 8 caracteres", "register")
            is_valid = False
        if user['password'] != user['confirm_password']:
            flash("Las contraseñas no coinciden", "register")
            is_valid = False
        return is_valid

    @classmethod
    def save(cls, data):
        query = """
        INSERT INTO users (nombre, apellido, email, password)
        VALUES (%(nombre)s, %(apellido)s, %(email)s, %(password)s);
        """
        return connectToMySQL(cls.db_name).query_db(query, data)

    @classmethod
    def get_by_email(cls, data):
        query = "SELECT * FROM users WHERE email = %(email)s;"
        result = connectToMySQL(cls.db_name).query_db(query, data)

        if not result or len(result) < 1:
            return None

        return cls(result[0])
    
    @classmethod
    def get_by_id(cls, data):
        query = "SELECT * FROM users WHERE id = %(id)s;"
        result = connectToMySQL(cls.db_name).query_db(query, data)
        if not result:
            return None
        return cls(result[0])