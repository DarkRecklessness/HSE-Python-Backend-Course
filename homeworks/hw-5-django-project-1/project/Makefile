up:
	docker compose up --build -d

down:
	docker compose down

restart:
	docker compose down
	docker compose up -d

clean:
	-docker compose down -v --rmi all --remove-orphans
	-docker rm -f django-backend my-postgres-db
	-docker rmi -f project-server project-db
	-docker volume rm project_db_data
	-docker system prune -f --volumes

migrate:
	docker compose exec server python manage.py migrate

migrations:
	docker compose exec server python manage.py makemigrations

superuser:
	docker compose exec server python manage.py createsuperuser
