from flask import Flask, render_template, request, redirect, url_for, session, flash
from datetime import datetime, timedelta
import os
import json
from utils import generate_itinerary, calculate_budget, load_destinations
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Load destination data
destinations = load_destinations()

# User data storage
USER_DATA_DIR = os.path.join(os.path.dirname(__file__), 'data', 'users')
if not os.path.exists(USER_DATA_DIR):
    os.makedirs(USER_DATA_DIR)

def get_user_file_path(username):
    return os.path.join(USER_DATA_DIR, f"{username}.json")

def save_user(username, password, email):
    user_data = {
        "username": username,
        "password_hash": generate_password_hash(password),
        "email": email,
        "created_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        "trips": []
    }
    with open(get_user_file_path(username), 'w') as f:
        json.dump(user_data, f, default=str)
    return user_data

def get_user(username):
    user_file = get_user_file_path(username)
    if os.path.exists(user_file):
        with open(user_file, 'r') as f:
            return json.load(f)
    return None

def save_trip_for_user(username, trip_data):
    user_data = get_user(username)
    if user_data:
        # Add trip ID and timestamp
        trip_data["id"] = len(user_data["trips"]) + 1
        trip_data["created_at"] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        user_data["trips"].append(trip_data)
        with open(get_user_file_path(username), 'w') as f:
            json.dump(user_data, f, default=str)
        return trip_data["id"]
    return None

def update_user_password(username, new_password):
    """Update user's password"""
    user_data = get_user(username)
    if user_data:
        user_data["password_hash"] = generate_password_hash(new_password)
        user_data["password_updated_at"] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        with open(get_user_file_path(username), 'w') as f:
            json.dump(user_data, f, default=str)
        return True
    return False

def delete_trip_for_user(username, trip_id):
    """Delete a specific trip for a user"""
    user_data = get_user(username)
    if user_data:
        # Find and remove the trip with the specified ID
        original_length = len(user_data["trips"])
        user_data["trips"] = [trip for trip in user_data["trips"] if trip.get("id") != trip_id]

        # Check if a trip was actually removed
        if len(user_data["trips"]) < original_length:
            # Reassign IDs to maintain sequential order
            for i, trip in enumerate(user_data["trips"], 1):
                trip["id"] = i

            # Save updated data
            with open(get_user_file_path(username), 'w') as f:
                json.dump(user_data, f, default=str)
            return True
    return False

# Make destinations available to all templates
@app.context_processor
def inject_destinations():
    return dict(destinations=destinations)

# Check if user is logged in
@app.context_processor
def inject_user():
    if 'username' in session:
        return dict(is_logged_in=True, username=session['username'])
    return dict(is_logged_in=False, username=None)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user_data = get_user(username)
        
        if user_data and check_password_hash(user_data['password_hash'], password):
            session['username'] = username
            flash('Login successful!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        email = request.form.get('email')
        
        # Validation
        if get_user(username):
            flash('Username already exists', 'error')
        elif password != confirm_password:
            flash('Passwords do not match', 'error')
        elif len(password) < 6:
            flash('Password must be at least 6 characters', 'error')
        else:
            save_user(username, password, email)
            flash('Registration successful! Please log in.', 'success')
            return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    session.pop('trip', None)
    flash('You have been logged out', 'success')
    return redirect(url_for('index'))

@app.route('/save_trip')
def save_trip():
    if 'username' not in session:
        flash('Please log in to save your trip', 'error')
        return redirect(url_for('login'))
    
    if 'trip' not in session:
        flash('No trip data found. Please plan a trip first.', 'error')
        return redirect(url_for('plan_trip'))
    
    trip_data = json.loads(session['trip'])
    trip_id = save_trip_for_user(session['username'], trip_data)
    
    if trip_id:
        flash('Trip saved successfully!', 'success')
    else:
        flash('Failed to save trip', 'error')
    
    return redirect(url_for('user_trips'))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/plan_trip', methods=['GET', 'POST'])
def plan_trip():
    if request.method == 'POST':
        # Get form data
        destination_id = int(request.form.get('destination'))
        start_date = datetime.strptime(request.form.get('start_date'), '%Y-%m-%d')
        end_date = datetime.strptime(request.form.get('end_date'), '%Y-%m-%d')
        travelers = int(request.form.get('travelers'))
        budget_preference = request.form.get('budget_preference')
        interests = request.form.getlist('interests')
        
        # Calculate duration
        duration = (end_date - start_date).days
        
        if duration < 1:
            flash('End date must be after start date', 'error')
            return redirect(url_for('plan_trip'))
        
        # Get destination details
        destination = next((d for d in destinations if d["id"] == destination_id), None)
        
        if not destination:
            flash('Invalid destination selected', 'error')
            return redirect(url_for('plan_trip'))
        
        # Generate trip plan
        trip = {
            "destination": destination,
            "start_date": start_date,
            "end_date": end_date,
            "duration": duration,
            "travelers": travelers,
            "budget_preference": budget_preference,
            "interests": interests,
            "itinerary": generate_itinerary(destination, duration, interests),
            "budget": calculate_budget(destination, duration, travelers, budget_preference)
        }
        
        # Store trip in session
        session['trip'] = json.dumps(trip, default=str)
        
        return redirect(url_for('trip_summary'))
    
    # Check if destination is specified in query parameters
    selected_destination_id = request.args.get('destination')
    selected_destination = None
    
    if selected_destination_id:
        try:
            selected_destination_id = int(selected_destination_id)
            selected_destination = next((d for d in destinations if d["id"] == selected_destination_id), None)
        except ValueError:
            pass
    
    return render_template('plan_trip.html', selected_destination=selected_destination)

@app.route('/trip_summary')
def trip_summary():
    # Check if viewing a saved trip
    trip_id = request.args.get('trip_id')
    
    if trip_id and 'username' in session:
        # Load trip from user data
        user_data = get_user(session['username'])
        if user_data:
            try:
                trip_id = int(trip_id)
                trip_data = next((t for t in user_data['trips'] if t.get('id') == trip_id), None)
                if trip_data:
                    return render_template('trip_summary.html', 
                                          trip=trip_data,
                                          destination=trip_data['destination'],
                                          start_date=datetime.strptime(trip_data['start_date'], '%Y-%m-%d %H:%M:%S'),
                                          end_date=datetime.strptime(trip_data['end_date'], '%Y-%m-%d %H:%M:%S'),
                                          duration=trip_data['duration'],
                                          travelers=trip_data['travelers'])
            except (ValueError, TypeError):
                pass
    
    # Default: load from session
    if 'trip' not in session:
        flash('No trip data found. Please plan a trip first.', 'error')
        return redirect(url_for('plan_trip'))
    
    # Load trip from session
    trip_data = json.loads(session['trip'])
    
    # Convert string dates back to datetime objects
    trip_data['start_date'] = datetime.strptime(trip_data['start_date'], '%Y-%m-%d %H:%M:%S')
    trip_data['end_date'] = datetime.strptime(trip_data['end_date'], '%Y-%m-%d %H:%M:%S')
    
    return render_template('trip_summary.html', 
                          trip=trip_data,
                          destination=trip_data['destination'],
                          start_date=trip_data['start_date'],
                          end_date=trip_data['end_date'],
                          duration=trip_data['duration'],
                          travelers=trip_data['travelers'])

@app.route('/user_trips')
def user_trips():
    if 'username' not in session:
        flash('Please log in to view your trips', 'error')
        return redirect(url_for('login'))
    
    user_data = get_user(session['username'])
    trips = user_data.get('trips', []) if user_data else []
    
    return render_template('user_trips.html', trips=trips)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/destinations')
def all_destinations():
    return render_template('destinations.html')

@app.route('/destination/<int:destination_id>')
def destination_detail(destination_id):
    """Show detailed information about a specific destination"""
    destination = next((d for d in destinations if d["id"] == destination_id), None)

    if not destination:
        flash('Destination not found', 'error')
        return redirect(url_for('all_destinations'))

    return render_template('destination_detail.html', destination=destination)

@app.route('/account')
def account():
    """Show user account settings"""
    if 'username' not in session:
        flash('Please log in to access your account', 'error')
        return redirect(url_for('login'))

    user_data = get_user(session['username'])
    if not user_data:
        flash('User data not found', 'error')
        return redirect(url_for('logout'))

    return render_template('account.html', user=user_data)

@app.route('/change_password', methods=['GET', 'POST'])
def change_password():
    """Change user password"""
    if 'username' not in session:
        flash('Please log in to change your password', 'error')
        return redirect(url_for('login'))

    if request.method == 'POST':
        current_password = request.form.get('current_password')
        new_password = request.form.get('new_password')
        confirm_password = request.form.get('confirm_password')

        # Get user data
        user_data = get_user(session['username'])
        if not user_data:
            flash('User data not found', 'error')
            return redirect(url_for('logout'))

        # Validate current password
        if not check_password_hash(user_data['password_hash'], current_password):
            flash('Current password is incorrect', 'error')
            return render_template('change_password.html')

        # Validate new password
        if len(new_password) < 6:
            flash('New password must be at least 6 characters long', 'error')
            return render_template('change_password.html')

        if new_password != confirm_password:
            flash('New passwords do not match', 'error')
            return render_template('change_password.html')

        # Update password
        if update_user_password(session['username'], new_password):
            flash('Password changed successfully!', 'success')
            return redirect(url_for('account'))
        else:
            flash('Failed to update password', 'error')

    return render_template('change_password.html')

@app.route('/delete_trip/<int:trip_id>', methods=['POST'])
def delete_trip(trip_id):
    """Delete a saved trip"""
    if 'username' not in session:
        flash('Please log in to delete trips', 'error')
        return redirect(url_for('login'))

    # Attempt to delete the trip
    if delete_trip_for_user(session['username'], trip_id):
        flash('Trip deleted successfully!', 'success')
    else:
        flash('Failed to delete trip. Trip not found.', 'error')

    return redirect(url_for('user_trips'))

@app.route('/test_gallery')
def test_gallery():
    """Test page for gallery functionality"""
    return render_template('test_gallery.html')

@app.route('/simple_test')
def simple_test():
    """Simple test page for basic functionality"""
    return render_template('simple_test.html')

@app.route('/minimal_gallery/<int:destination_id>')
def minimal_gallery(destination_id):
    """Minimal gallery test for specific destination"""
    destination = next((d for d in destinations if d["id"] == destination_id), None)

    if not destination:
        flash('Destination not found', 'error')
        return redirect(url_for('all_destinations'))

    return render_template('minimal_gallery.html', destination=destination)

@app.route('/debug_paths/<int:destination_id>')
def debug_paths(destination_id):
    """Debug page to check image paths"""
    destination = next((d for d in destinations if d["id"] == destination_id), None)

    if not destination:
        flash('Destination not found', 'error')
        return redirect(url_for('all_destinations'))

    return render_template('debug_paths.html', destination=destination)

@app.route('/gallery_status')
def gallery_status():
    """Show status of all gallery images"""
    import os

    status_info = {
        'destinations': [],
        'missing_images': [],
        'total_images': 0,
        'working_images': 0
    }

    for destination in destinations:
        dest_info = {
            'name': destination['name'],
            'id': destination['id'],
            'gallery_images': destination.get('gallery_images', []),
            'image_status': []
        }

        for img_path in destination.get('gallery_images', []):
            # Convert to actual file path
            file_path = os.path.join('static', img_path.replace('static/', ''))
            full_path = os.path.join(os.getcwd(), file_path)

            exists = os.path.exists(full_path)
            if exists:
                file_size = os.path.getsize(full_path)
                status_info['working_images'] += 1
            else:
                file_size = 0
                status_info['missing_images'].append(img_path)

            dest_info['image_status'].append({
                'path': img_path,
                'exists': exists,
                'size': file_size
            })

            status_info['total_images'] += 1

        status_info['destinations'].append(dest_info)

    return f"""
    <html>
    <head><title>Gallery Status</title></head>
    <body style="font-family: Arial; margin: 20px;">
        <h1>Gallery Status Report</h1>
        <p><strong>Total Images:</strong> {status_info['total_images']}</p>
        <p><strong>Working Images:</strong> {status_info['working_images']}</p>
        <p><strong>Missing Images:</strong> {len(status_info['missing_images'])}</p>

        <h2>Destination Details:</h2>
        {''.join([f'''
        <div style="border: 1px solid #ccc; margin: 10px 0; padding: 10px;">
            <h3>{dest['name']} (ID: {dest['id']})</h3>
            <ul>
                {''.join([f'<li style="color: {"green" if img["exists"] else "red"};">{img["path"]} - {"✓" if img["exists"] else "✗"} ({img["size"]} bytes)</li>' for img in dest['image_status']])}
            </ul>
        </div>
        ''' for dest in status_info['destinations']])}

        <p><a href="/">Back to Home</a> | <a href="/test_gallery">Test Gallery</a></p>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(debug=True)






