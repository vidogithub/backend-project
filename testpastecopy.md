for name in development testing production; do
  python3 -c "from backend_app import create_app; a = create_app('$name'); print(a.config['SQLALCHEMY_DATABASE_URI'], a.config['DEBUG'], a.config['TESTING'])"
done

#.gitignore
cat > .gitignore << 'EOF'
.env
venv/
__pycache__/
*.pyc
instance/
testpastecopy.md
*.db
EOF


63660604+vidogithub@users.noreply.github.com

git config user.email "63660604+vidogithub@users.noreply.github.com"
git config user.email