from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, ServiceRequest
from forms import RequestForm, LoginForm
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///requests.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Create tables
with app.app_context():
    db.create_all()

# Routes
@app.route('/', methods=['GET', 'POST'])
def submit_request():
    form = RequestForm()
    if form.validate_on_submit():
        new_request = ServiceRequest(
            requester_name=form.name.data,
            department=form.department.data,
            category=form.category.data,
            description=form.description.data,
            status='Pending',
            created_at=datetime.utcnow()
        )
        db.session.add(new_request)
        db.session.commit()
        flash('Request submitted successfully!', 'success')
        return redirect(url_for('thankyou'))
    return render_template('submit.html', form=form)

@app.route('/thankyou')
def thankyou():
    return render_template('thankyou.html')

@app.route('/admin', methods=['GET', 'POST'])
def admin_list():
    requests = ServiceRequest.query.order_by(ServiceRequest.created_at.desc()).all()
    return render_template('admin_list.html', requests=requests)

@app.route('/resolve/<int:request_id>')
def resolve_request(request_id):
    req = ServiceRequest.query.get_or_404(request_id)
    req.status = 'Resolved'
    db.session.commit()
    flash('Request marked as resolved.', 'info')
    return redirect(url_for('admin_list'))

if __name__ == '__main__':
    app.run(debug=True)
