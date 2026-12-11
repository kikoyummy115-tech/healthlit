import uuid
from extension import db
from  datetime import datetime, timezone



class HealthContent(db.Model):
    __tablename__ = "health_contents"
    id = db.Column(
        db.String(36), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    title = db.Column(db.String(100), nullable=False, index=True)
    image_url = db.Column(db.Text, nullable=True)
    public_id = db.Column(db.Text, nullable=True)
    
    description = db.Column(db.Text, nullable=False)
    
    zones = db.relationship("Zone", back_populates="health_content", cascade="all, delete-orphan")
    
    created_at = db.Column(
        db.DateTime(timezone=True), 
        default=lambda: datetime.now(timezone.utc), 
        nullable=False
    )
    
    updated_at = db.Column(
        db.DateTime(timezone=True), 
        default=lambda: datetime.now(timezone.utc), 
        onupdate=lambda: datetime.now(timezone.utc), 
        nullable=False
    )
    

class Zone(db.Model):
    __tablename__ = "zones"
    id = db.Column(
        db.String(36), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    title = db.Column(db.String(100), nullable=False, index=True)
    vehicle = db.Column(db.String(100), nullable=False)
    
    
    location = db.Column(db.String(100), nullable=False)
    location_link = db.Column(db.Text, nullable=False)

    health_content_id = db.Column(db.String(36), db.ForeignKey('health_contents.id', ondelete="CASCADE"), nullable=False, index=True)
    health_content = db.relationship("HealthContent", back_populates="zones")
    
    
    
    
#### === Assumption for booking ==####

class Book(db.Model):
    __tablename__ = "books"
    id = db.Column(
        db.String(36), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    number_of_clicked = db.Column(db.Integer, nullable=True)
    
    