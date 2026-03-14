up:
	docker compose up --build -d

down:
	docker compose down

restart:
	docker compose down
	docker compose up -d

clean:
	docker compose down -v --rmi local --remove-orphans
	
migrate:
	docker compose exec server python manage.py migrate

migrations:
	docker compose exec server python manage.py makemigrations

superuser:
	docker compose exec server python manage.py createsuperuser

test:
	docker compose exec server python manage.py test	
