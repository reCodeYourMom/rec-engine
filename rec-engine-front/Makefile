```makefile
.PHONY: install dev build

install:
	npm install

dev:
	docker build -t recai-front .
	docker run --rm -it -v $$PWD:/app -p 3000:3000 recai-front

build:
	npm run build
