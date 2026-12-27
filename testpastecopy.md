for name in development testing production; do
  python3 -c "from backend_app import create_app; a = create_app('$name'); print(a.config['SQLALCHEMY_DATABASE_URI'], a.config['DEBUG'], a.config['TESTING'])"
done