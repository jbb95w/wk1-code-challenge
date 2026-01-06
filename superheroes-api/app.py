from flask import Flask, request, jsonify
from flask_migrate import Migrate
from config import db, Config
from models import Hero, Power, HeroPower

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
migrate = Migrate(app, db)


@app.get("/heroes")
def get_heroes():
    heroes = Hero.query.all()
    return jsonify(
        [hero.to_dict(only=("id", "name", "super_name")) for hero in heroes]
    ), 200


@app.get("/heroes/<int:id>")
def get_hero(id):
    hero = Hero.query.get(id)
    if not hero:
        return {"error": "Hero not found"}, 404
    return hero.to_dict(), 200


@app.get("/powers")
def get_powers():
    powers = Power.query.all()
    return jsonify([power.to_dict() for power in powers]), 200


@app.get("/powers/<int:id>")
def get_power(id):
    power = Power.query.get(id)
    if not power:
        return {"error": "Power not found"}, 404
    return power.to_dict(), 200


@app.patch("/powers/<int:id>")
def update_power(id):
    power = Power.query.get(id)
    if not power:
        return {"error": "Power not found"}, 404

    try:
        data = request.get_json()
        power.description = data["description"]
        db.session.commit()
        return power.to_dict(), 200
    except Exception as e:
        return {"errors": [str(e)]}, 422


@app.post("/hero_powers")
def create_hero_power():
    try:
        data = request.get_json()
        hero_power = HeroPower(
            strength=data["strength"],
            hero_id=data["hero_id"],
            power_id=data["power_id"]
        )
        db.session.add(hero_power)
        db.session.commit()
        return hero_power.to_dict(), 201
    except Exception as e:
        return {"errors": [str(e)]}, 422
