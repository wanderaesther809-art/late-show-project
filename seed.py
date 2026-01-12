from app import app
from models import db, Episode, Guest

with app.app_context():
    print("Clearing database...")
    Episode.query.delete()
    Guest.query.delete()

    print("Seeding episodes...")
    # You can manually add a few for testing or 
    # use a loop to read from the provided CSV
    ep1 = Episode(date="1/11/99", number=1)
    ep2 = Episode(date="1/12/99", number=2)
    
    print("Seeding guests...")
    g1 = Guest(name="Michael J. Fox", occupation="actor")
    g2 = Guest(name="Sandra Bernhard", occupation="Comedian")

    db.session.add_all([ep1, ep2, g1, g2])
    db.session.commit()
    print("Seeding complete!")