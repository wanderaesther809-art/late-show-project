from flask import Flask, request, make_response
from flask_migrate import Migrate
from models import db, Episode, Guest, Appearance

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

migrate = Migrate(app, db)
db.init_app(app)

@app.route('/episodes', methods=['GET'])
def get_episodes():
    episodes = [ep.to_dict(only=('id', 'date', 'number')) for ep in Episode.query.all()]
    return make_response(episodes, 200)

@app.route('/episodes/<int:id>', methods=['GET'])
def get_episode_by_id(id):
    episode = Episode.query.filter_by(id=id).first()
    if not episode:
        return make_response({"error": "Episode not found"}, 404)
    return make_response(episode.to_dict(), 200)

@app.route('/guests', methods=['GET'])
def get_guests():
    guests = [g.to_dict(only=('id', 'name', 'occupation')) for g in Guest.query.all()]
    return make_response(guests, 200)

@app.route('/appearances', methods=['POST'])
def post_appearance():
    data = request.get_json()
    try:
        new_appearance = Appearance(
            rating=data.get('rating'),
            episode_id=data.get('episode_id'),
            guest_id=data.get('guest_id')
        )
        db.session.add(new_appearance)
        db.session.commit()
        return make_response(new_appearance.to_dict(), 201)
    except Exception as e:
        return make_response({"errors": ["validation errors"]}, 400)

if __name__ == '__main__':
    app.run(port=5555, debug=True)