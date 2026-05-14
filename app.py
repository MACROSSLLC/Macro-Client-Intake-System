from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'macro-intake-secret-key-2024'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///clients.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# ─────────────────────────────────────────────
# Model
# ─────────────────────────────────────────────
class Client(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Personal Info
    first_name = db.Column(db.String(100), nullable=False)
    last_name  = db.Column(db.String(100), nullable=False)
    email      = db.Column(db.String(200), nullable=False, unique=True)
    phone      = db.Column(db.String(30))
    dob        = db.Column(db.String(20))
    gender     = db.Column(db.String(30))
    occupation = db.Column(db.String(150))

    # Physical Stats
    height_cm  = db.Column(db.Float)
    weight_kg  = db.Column(db.Float)
    body_fat   = db.Column(db.Float)

    # Goals
    primary_goal    = db.Column(db.String(200))
    secondary_goal  = db.Column(db.String(200))
    target_weight   = db.Column(db.Float)
    goal_deadline   = db.Column(db.String(20))
    motivation      = db.Column(db.Text)

    # Activity
    activity_level     = db.Column(db.String(50))
    exercise_frequency = db.Column(db.String(50))
    exercise_types     = db.Column(db.String(300))
    sleep_hours        = db.Column(db.Float)

    # Diet & Nutrition
    diet_type          = db.Column(db.String(100))
    allergies          = db.Column(db.String(300))
    intolerances       = db.Column(db.String(300))
    disliked_foods     = db.Column(db.String(300))
    favourite_foods    = db.Column(db.String(300))
    meals_per_day      = db.Column(db.Integer)
    meal_prep_time     = db.Column(db.String(50))
    budget_per_week    = db.Column(db.Float)
    cooking_skill      = db.Column(db.String(50))
    supplements        = db.Column(db.String(300))
    water_intake_l     = db.Column(db.Float)

    # Health
    medical_conditions = db.Column(db.Text)
    medications        = db.Column(db.String(300))
    stress_level       = db.Column(db.String(30))
    digestive_issues   = db.Column(db.String(200))

    # Additional
    how_heard          = db.Column(db.String(100))
    extra_notes        = db.Column(db.Text)
    status             = db.Column(db.String(30), default='New')

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def bmi(self):
        if self.height_cm and self.weight_kg and self.height_cm > 0:
            h = self.height_cm / 100
            return round(self.weight_kg / (h * h), 1)
        return None

    @property
    def bmi_category(self):
        b = self.bmi
        if b is None:
            return '—'
        if b < 18.5:
            return 'Underweight'
        if b < 25:
            return 'Normal'
        if b < 30:
            return 'Overweight'
        return 'Obese'


# ─────────────────────────────────────────────
# Routes
# ─────────────────────────────────────────────
@app.route('/')
def index():
    total    = Client.query.count()
    new      = Client.query.filter_by(status='New').count()
    active   = Client.query.filter_by(status='Active').count()
    archived = Client.query.filter_by(status='Archived').count()
    recent   = Client.query.order_by(Client.created_at.desc()).limit(5).all()
    return render_template('index.html', total=total, new=new,
                           active=active, archived=archived, recent=recent)


@app.route('/clients')
def clients():
    q      = request.args.get('q', '').strip()
    status = request.args.get('status', '')
    query  = Client.query
    if q:
        like = f'%{q}%'
        query = query.filter(
            db.or_(
                Client.first_name.ilike(like),
                Client.last_name.ilike(like),
                Client.email.ilike(like),
            )
        )
    if status:
        query = query.filter_by(status=status)
    clients = query.order_by(Client.created_at.desc()).all()
    return render_template('clients.html', clients=clients, q=q, status=status)


@app.route('/clients/new', methods=['GET', 'POST'])
def new_client():
    if request.method == 'POST':
        f = request.form
        # Email uniqueness check
        if Client.query.filter_by(email=f['email']).first():
            flash('A client with that email already exists.', 'danger')
            return render_template('form.html', client=None, form=f)

        client = Client(
            first_name=f['first_name'],
            last_name=f['last_name'],
            email=f['email'],
            phone=f.get('phone'),
            dob=f.get('dob'),
            gender=f.get('gender'),
            occupation=f.get('occupation'),
            height_cm=_float(f.get('height_cm')),
            weight_kg=_float(f.get('weight_kg')),
            body_fat=_float(f.get('body_fat')),
            primary_goal=f.get('primary_goal'),
            secondary_goal=f.get('secondary_goal'),
            target_weight=_float(f.get('target_weight')),
            goal_deadline=f.get('goal_deadline'),
            motivation=f.get('motivation'),
            activity_level=f.get('activity_level'),
            exercise_frequency=f.get('exercise_frequency'),
            exercise_types=', '.join(f.getlist('exercise_types')),
            sleep_hours=_float(f.get('sleep_hours')),
            diet_type=f.get('diet_type'),
            allergies=f.get('allergies'),
            intolerances=f.get('intolerances'),
            disliked_foods=f.get('disliked_foods'),
            favourite_foods=f.get('favourite_foods'),
            meals_per_day=_int(f.get('meals_per_day')),
            meal_prep_time=f.get('meal_prep_time'),
            budget_per_week=_float(f.get('budget_per_week')),
            cooking_skill=f.get('cooking_skill'),
            supplements=f.get('supplements'),
            water_intake_l=_float(f.get('water_intake_l')),
            medical_conditions=f.get('medical_conditions'),
            medications=f.get('medications'),
            stress_level=f.get('stress_level'),
            digestive_issues=f.get('digestive_issues'),
            how_heard=f.get('how_heard'),
            extra_notes=f.get('extra_notes'),
            status=f.get('status', 'New'),
        )
        db.session.add(client)
        db.session.commit()
        flash(f'Client {client.full_name} added successfully!', 'success')
        return redirect(url_for('view_client', client_id=client.id))

    return render_template('form.html', client=None, form={})


@app.route('/clients/<int:client_id>')
def view_client(client_id):
    client = Client.query.get_or_404(client_id)
    return render_template('view.html', client=client)


@app.route('/clients/<int:client_id>/edit', methods=['GET', 'POST'])
def edit_client(client_id):
    client = Client.query.get_or_404(client_id)
    if request.method == 'POST':
        f = request.form
        # Email uniqueness check (exclude self)
        existing = Client.query.filter_by(email=f['email']).first()
        if existing and existing.id != client.id:
            flash('That email is used by another client.', 'danger')
            return render_template('form.html', client=client, form=f)

        client.first_name       = f['first_name']
        client.last_name        = f['last_name']
        client.email            = f['email']
        client.phone            = f.get('phone')
        client.dob              = f.get('dob')
        client.gender           = f.get('gender')
        client.occupation       = f.get('occupation')
        client.height_cm        = _float(f.get('height_cm'))
        client.weight_kg        = _float(f.get('weight_kg'))
        client.body_fat         = _float(f.get('body_fat'))
        client.primary_goal     = f.get('primary_goal')
        client.secondary_goal   = f.get('secondary_goal')
        client.target_weight    = _float(f.get('target_weight'))
        client.goal_deadline    = f.get('goal_deadline')
        client.motivation       = f.get('motivation')
        client.activity_level   = f.get('activity_level')
        client.exercise_frequency = f.get('exercise_frequency')
        client.exercise_types   = ', '.join(f.getlist('exercise_types'))
        client.sleep_hours      = _float(f.get('sleep_hours'))
        client.diet_type        = f.get('diet_type')
        client.allergies        = f.get('allergies')
        client.intolerances     = f.get('intolerances')
        client.disliked_foods   = f.get('disliked_foods')
        client.favourite_foods  = f.get('favourite_foods')
        client.meals_per_day    = _int(f.get('meals_per_day'))
        client.meal_prep_time   = f.get('meal_prep_time')
        client.budget_per_week  = _float(f.get('budget_per_week'))
        client.cooking_skill    = f.get('cooking_skill')
        client.supplements      = f.get('supplements')
        client.water_intake_l   = _float(f.get('water_intake_l'))
        client.medical_conditions = f.get('medical_conditions')
        client.medications      = f.get('medications')
        client.stress_level     = f.get('stress_level')
        client.digestive_issues = f.get('digestive_issues')
        client.how_heard        = f.get('how_heard')
        client.extra_notes      = f.get('extra_notes')
        client.status           = f.get('status', client.status)
        client.updated_at       = datetime.utcnow()
        db.session.commit()
        flash('Client updated successfully!', 'success')
        return redirect(url_for('view_client', client_id=client.id))

    return render_template('form.html', client=client, form=client)


@app.route('/clients/<int:client_id>/delete', methods=['POST'])
def delete_client(client_id):
    client = Client.query.get_or_404(client_id)
    name = client.full_name
    db.session.delete(client)
    db.session.commit()
    flash(f'Client {name} deleted.', 'warning')
    return redirect(url_for('clients'))


@app.route('/clients/<int:client_id>/status', methods=['POST'])
def update_status(client_id):
    client = Client.query.get_or_404(client_id)
    client.status = request.form.get('status', client.status)
    client.updated_at = datetime.utcnow()
    db.session.commit()
    flash('Status updated.', 'success')
    return redirect(url_for('view_client', client_id=client.id))


# ─────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────
def _float(v):
    try:
        return float(v) if v else None
    except (ValueError, TypeError):
        return None

def _int(v):
    try:
        return int(v) if v else None
    except (ValueError, TypeError):
        return None


# ─────────────────────────────────────────────
# Init
# ─────────────────────────────────────────────
@app.context_processor
def inject_now():
    return {'now': datetime.utcnow()}


with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True, port=5000)
