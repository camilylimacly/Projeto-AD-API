from flask import Blueprint, request
from controllers.filme_controllers import get_filmes, create_filme, get_filme_by_id

filme_routes = Blueprint('filme_routes', __name__)

@filme_routes.route('/filmes', methods=['GET'])
def filmes_get():
    return get_filmes()

@filme_routes.route('/filmes/<int:filme_id>', methods=['GET'])
def filme_get_by_id(filme_id):
    return get_filme_by_id(filme_id)

@filme_routes.route('/filmes', methods=['POST'])
def filmes_post():
    return create_filme(request.json)