mig:
	python3 manage.py makemigrations
	python3 manage.py migrate

app:
	python manage.py startapp apps

dj:
	python manage.py runserver

db:
	python manage.py shell

google:
	pip install django-allauth

parler:
	pip install django-parler

l_comp:
	django-admin makemessages -l en
	django-admin makemessages -l uz
	#django-admin makemessages -l ru

r_comp:
	django-admin compilemessages

locale:
	 mkdir locale

pillow:
	pip install Pillow
