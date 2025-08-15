# TravelPlanner
A Flask-based web application for planning and managing travel itineraries with user authentication, destination browsing, and trip management features.

## Features
- User Authentication : Register, login, and manage your account
- Destination Browsing : Explore various travel destinations with details
- Trip Planning : Create customized travel itineraries
- Budget Management : Calculate and track your travel expenses
- Itinerary Generation : Get AI-assisted travel recommendations
- Trip Management : Save, view, edit, and delete your planned trips
## Project Structure
```
TravelPlanner/
├── app.py                 # Main Flask 
application
├── travel_planner.py      # Core travel 
planning functionality
├── utils.py              # Helper functions 
and utilities
├── data/                 # Data storage
│   ├── destinations.json # Destination 
information
│   └── users/            # User data and 
saved trips
├── static/               # Static assets
│   ├── css/              # Stylesheets
│   └── images/           # Image assets
└── templates/            # HTML templates
    ├── about.html        # About page
    ├── account.html      # User account 
    management
    ├── base.html         # Base template 
    with layout
    ├── destinations.html # Destination 
    browsing
    ├── index.html        # Homepage
    ├── login.html        # Login page
    ├── plan_trip.html    # Trip planning 
    interface
    ├── register.html     # Registration page
    └── trip_summary.html # Trip details view
```
## Usage
1. 1.
   Start the application:
   
   ```
   python app.py
   ```
2. 2.
   Open your web browser and navigate to:
   
   ```
   http://localhost:5000
   ```
3. 3.
   Register a new account or log in with existing credentials
4. 4.
   Browse destinations, plan trips, and manage your itineraries
## Development
- The application uses Flask as the web framework
- User data and destinations are stored in JSON files
- Frontend is built with HTML, CSS, and JavaScript with Bootstrap for styling
## Contributing
1. 1.
   Fork the repository
2. 2.
   Create your feature branch ( git checkout -b feature/amazing-feature )
3. 3.
   Commit your changes ( git commit -m 'Add some amazing feature' )
4. 4.
   Push to the branch ( git push origin feature/amazing-feature )
5. 5.
   Open a Pull Request
## License
This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments
- Flask web framework
- Bootstrap for responsive design
- Font Awesome for icons
