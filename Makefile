IMAGE_NAME=sentiment-app
CONTAINER_NAME=sentiment-app-container

build:
	docker build -t $(IMAGE_NAME) .

run:
	docker run --rm -p 8501:8501 --name $(CONTAINER_NAME) $(IMAGE_NAME)

clean:
	docker rmi $(IMAGE_NAME)