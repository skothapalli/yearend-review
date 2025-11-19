setup:
	docker-compose up --build

run:
	docker-compose up

test:
	docker exec -it backend_container_name pytest

deploy:
	docker-compose down && docker-compose up --build